---
kind: issue
number: 8443
title: "Kueue does not remove the scheduling gate from Ray’s redis-cleanup jobs"
url: "https://github.com/kubernetes-sigs/kueue/issues/8443"
state: closed
state_reason: completed
author: "ns-sundar"
author_association: NONE
created: 2026-01-05T23:11:46Z
updated: 2026-07-14T21:17:49Z
closed: 2026-07-14T21:17:49Z
labels: ["kind/bug", "priority/important-soon"]
milestone: null
assignees: ["ns-sundar"]
participants: ["hiboyang", "mimowo", "ns-sundar", "yaroslava-serdiuk"]
mentioned: ["andrewsykim", "hiboyang", "ns-sundar", "yaroslava-serdiuk"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #8443: Kueue does not remove the scheduling gate from Ray’s redis-cleanup jobs

## Description

**What happened**:
In a K8s cluster with Kueue and KubeRay 1.4.0, I deployed a Ray Serve workload via Kueue-managed queue, with the `kueue.x-k8s.io/elastic-job: "true"` annotation and `spec.enableInTreeAutoscaling: true`. When the Ray Serve is being terminated, KubeRay launches a redis-cleanup batch job, which runs a pod to clean up the redis-cleanup config used by the Ray Cluster (RC), which was launched by Ray Serve.
With Kueue, the redis-cleanup pod remains schedule-gated and in Pending state. Some logic in KubeRay eventually kills it but the cleanup never happens.
This is because Kueue does not remove the pod scheduling gate in the redis-cleanup pod. Analysis below.

**What you expected to happen**:
I expected the redis-cleanup pod to run to completion and the RC to exit gracefully. 

**How to reproduce it (as minimally and precisely as possible)**:
- Deploy a Ray Serve CR via a Kueue-managed queue, with the annotation `kueue.x-k8s.io/elastic-job: "true"` and `spec.enableInTreeAutoscaling: true`. 
- Terminate the RayServe deployment.

**Anything else we need to know?**:
Here's my analysis so far:
  - User submits Ray Service CR with above specs.
  - KubeRay's Ray Service Controller creates a Ray Cluster (RC) from the above.
  - Kueue's Ray Cluster webhook intercepts it and sets the pod scheduler gate in the RC's pod spec. 
             schedulingGates:
                 - name: kueue.x-k8s.io/elastic-job
  - When the RC is terminated, KubeRay creates a batch/v1/Job named redis-cleanup, apparently from the head group spec of the RC. This job inherits the scheduling gate.
  - The batch/v1/Job creates a redis-cleanup pod, which also inherits the scheduling gate. This pod's owner reference is the batch/v1/Job, not the Ray Cluster.
  - Kueue reacts but does not remove the scheduling gate from the pod because it is owned by the Job. not the RC. Kueue only looks for pods owned by the RC.

*Candidate solution*: Modify the batch job webhook in Kueue to remove the scheduling gate from the job if (a) it is owned by a ray.io/v1/RayCluster, AND (b) has the label "ray.io/node-type = redis-cleanup" . 

*Rationale for the solution*: Kueue does not to handle autoscaling for the redis-cleanup pod; so, it need not be treated as an elastic job. 

**Environment**:
- Kubernetes version (use `kubectl version`): 
   - Client Version: v1.32.2
   - Kustomize Version: v5.5.0
   - Server Version: v1.32.9-eks-3025e55
- Kueue version (use `git describe --tags --dirty --always`): 0.14.3 
- Cloud provider or hardware configuration: AWS EKS v1.32.9 
- OS (e.g: `cat /etc/os-release`): 
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2026-01-05T23:11:47Z · @ns-sundar labels: added `kind/bug`

### 2026-01-07T10:33:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8443#issuecomment-3718252249)

/priority important-soon
@yaroslava-serdiuk @hiboyang ptal

- 2026-01-07T10:33:21Z · @k8s-ci-robot labels: added `priority/important-soon`

### 2026-01-07T17:42:42Z · @hiboyang commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8443#issuecomment-3720008302)

@ns-sundar is testing a fix internally and will create a PR after verifying the fix.

- 2026-01-14T00:51:41Z · @ns-sundar referenced in PR [#8579](https://github.com/kubernetes-sigs/kueue/pull/8579)

### 2026-02-06T08:44:36Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8443#issuecomment-3858844376)

Could you provide more info on cluster setup, please? 
Could you provide the outcome for `kubectl describe job redis-cleanup` and `kubectl describe pod redis-cleanup`, please?

### 2026-03-13T11:05:36Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8443#issuecomment-4054318542)

/assign @ns-sundar since he is already working on it

- 2026-03-13T11:05:39Z · @k8s-ci-robot assigned @ns-sundar
- 2026-03-13T11:05:40Z · @k8s-ci-robot (bot): @yaroslava-serdiuk: GitHub didn't allow me to assign the following users: since, he, is, already, working, on, it. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collabo… · [link](https://github.com/kubernetes-sigs/kueue/issues/8443#issuecomment-4054318814)

### 2026-04-23T15:45:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8443#issuecomment-4305810716)

We synced on the issue with  @yaroslava-serdiuk and @andrewsykim and it seems this issue could be workaround by using foreground deletion on the RayService, --cascade=foreground, so that the RayService is kept around before the Redis cleanup is done. Wondering if this is a feasible workaround before fixed, wdyt @ns-sundar ? 

As for the fix, one approach would be to use a dedicated finalizer on the RayService to only delete it once the Redis cleanup job is done.

### 2026-05-12T12:45:50Z · @yaroslava-serdiuk commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8443#issuecomment-4430613847)

I run the test https://github.com/kubernetes-sigs/kueue/pull/11131 using the kind cluster with custom kuberay that includes the https://github.com/kubernetes-sigs/kueue/issues/10795 (using `KIND_CLUSTER_NAME="kind" GINKGO_ARGS="--label-filter=feature:kuberay --focus=redis-cleanup" E2E_MODE=dev make kind-image-build test-e2e-sequential-extended`. 
My observation is that scheduling gates were added to redis cleanup pod, but then scheduling gates were immediately removed and the pod run and cleaned up the RayCluster. 
So seems the original issue is not present in the latest Kueue version.

### 2026-05-12T14:37:56Z · @ns-sundar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8443#issuecomment-4431604884)

Hi @yaroslava-serdiuk , I [responded](https://github.com/kubernetes-sigs/kueue/pull/11131/changes#r3227286883) in #11131 too, but that test case is not quite the same, because we are creating a dummy pod that we call redis-cleanup, rather than KubeRay creating a pod in its own specific way. 

The [conditions when KubeRay creates a redis-cleanuo pod are listed here](https://github.com/kubernetes-sigs/kueue/pull/8579#issuecomment-4264729052).

- 2026-05-19T09:16:06Z · @yaroslava-serdiuk referenced in PR [#11131](https://github.com/kubernetes-sigs/kueue/pull/11131)
- 2026-07-13T11:05:21Z · @yaroslava-serdiuk referenced in PR [#13010](https://github.com/kubernetes-sigs/kueue/pull/13010)

### 2026-07-14T21:17:49Z · @ns-sundar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8443#issuecomment-4974083247)

Could not be reproduced with Kueue 0.17 and KubeRay 1.6.2.

- 2026-07-14T21:17:49Z · @ns-sundar closed this (completed)
