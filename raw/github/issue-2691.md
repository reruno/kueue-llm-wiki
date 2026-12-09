---
kind: issue
number: 2691
title: "JobSet fails to suspend if nodeSelectors are added on admission"
url: "https://github.com/kubernetes-sigs/kueue/issues/2691"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-07-25T08:14:03Z
updated: 2024-10-24T06:52:03Z
closed: 2024-10-24T06:52:01Z
labels: ["kind/bug"]
milestone: null
assignees: ["mimowo"]
participants: ["mimowo", "tenzen-y"]
mentioned: ["tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 12
---

# Issue #2691: JobSet fails to suspend if nodeSelectors are added on admission

## Description

**What happened**:

JobSet fails to suspend if there are nodeSelectors added on admission. It fails because JobSet webhook rejects the update.

**What you expected to happen**:

JobSet can be suspended and the PodTemplate is restored.

**How to reproduce it (as minimally and precisely as possible)**:

0. Create a kind cluster and install Kueue 0.8.0 and JobSet 0.5.2
1. Configure Kueue using the following (node the nodeLabels for the flavor)

```
apiVersion: kueue.x-k8s.io/v1beta1
kind: ResourceFlavor
metadata:
  name: "worker-flavor"
spec:
  nodeLabels:
    "kubernetes.io/hostname": "kind-worker"
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: ClusterQueue
metadata:
  name: "cluster-queue"
spec:
  namespaceSelector: {} # match all.
  resourceGroups:
  - coveredResources: ["cpu", "memory"]
    flavors:
    - name: "worker-flavor"
      resources:
      - name: "cpu"
        nominalQuota: 9
      - name: "memory"
        nominalQuota: 36Gi
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: LocalQueue
metadata:
  namespace: "default"
  name: "user-queue"
spec:
  clusterQueue: "cluster-queue"
```
2. Create a JobSet that will get admitted to the queue:
```
apiVersion: jobset.x-k8s.io/v1alpha2
kind: JobSet
metadata:
  name: sleep
  labels:
    kueue.x-k8s.io/queue-name: user-queue
spec:
  suspend: true
  replicatedJobs:
  - name: workers
    template:
      spec:
        parallelism: 4
        completions: 4
        backoffLimit: 0
        template:
          spec:
            containers:
            - name: sleep
              image: busybox
              command:
                - sleep
              args:
                - 600s
              resources:
                requests:
                  memory: 100Mi
                  cpu: 100m
  - name: driver
    template:
      spec:
        parallelism: 1
        completions: 1
        backoffLimit: 0
        template:
          spec:
            containers:
            - name: sleep
              image: busybox
              command:
                - sleep
              args:
                - 600s
              resources:
                requests:
                  memory: 100Mi
                  cpu: 100m
```
3. Stop the Cluster queue `k edit clusterqueue/cluster-queue` and set the `stopPolicy: HoldAndDrain`

Issue: This should result in stopping the JobSet. However, it continues to run and be admitted. The logs for Kueue show that the mutation request is rejected by JobSet webhook.

The issue is reproduced by the e2e test in the WIP PR: https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2700/pull-kueue-test-e2e-main-1-29/1816503837968568320

**Anything else we need to know?**:

I fill open a dedicated issue in JobSet and see if we can fix it there. We may need a work-around in Kueue to do 2-step stop:
suspend first, then restore the PodTemplate, but I prefer to avoid it. This is something we aim to avoid for Job in the long run too: https://github.com/kubernetes/kubernetes/issues/113221

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-07-25T08:14:03Z · @mimowo labels: added `kind/bug`

### 2024-07-25T08:14:14Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2691#issuecomment-2249731355)

/assign
/cc @tenzen-y

- 2024-07-25T08:14:16Z · @k8s-ci-robot assigned @mimowo
- 2024-07-25T08:14:43Z · @mimowo referenced in kubernetes-sigs/jobset issue [#624](https://github.com/kubernetes-sigs/jobset/issues/624)
- 2024-07-25T08:19:13Z · @mimowo referenced in kubernetes-sigs/jobset PR [#625](https://github.com/kubernetes-sigs/jobset/pull/625)
- 2024-07-25T08:23:33Z · @mimowo referenced in kubernetes-sigs/jobset PR [#623](https://github.com/kubernetes-sigs/jobset/pull/623)

### 2024-07-25T11:05:25Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2691#issuecomment-2250063163)

I think that this is a little big deal for the GPU workload since some users inject the tolerations for the GPU Node via resourceFlavor.

By this limitation, we can not preempt or deactivate the Jobs with tolerations inserted by the ResourceFlavor, right?
If so, https://github.com/kubernetes/kubernetes/issues/113221 is a higher priority for the Kueue.

### 2024-07-25T11:20:48Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2691#issuecomment-2250088650)

> By this limitation, we can not preempt or deactivate the Jobs with tolerations inserted by the ResourceFlavor, right?
If so, https://github.com/kubernetes/kubernetes/issues/113221 is a higher priority for the Kueue.

To workaround this problem we have implemented a custom stop in Kueue, which takes 3 requests to stop:
1. suspend
2. set startTime to nil
3. restore PodTemplate

So, while it is not very performant it works. So it is a high priority, but I would not call it urgent. We could follow a similar pattern for JobSet (one request to suspend, and one to restore PodTemplate), but I hope we can fix it in JobSet itself.

### 2024-07-25T11:22:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2691#issuecomment-2250091813)

I think it didn't surface until now because JobSet is mostly used with DWS ProvisioningRequests, where the quota is set very high, so evictions are rare.

### 2024-07-25T11:31:13Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2691#issuecomment-2250108045)

> > By this limitation, we can not preempt or deactivate the Jobs with tolerations inserted by the ResourceFlavor, right?
> > If so, [kubernetes/kubernetes#113221](https://github.com/kubernetes/kubernetes/issues/113221) is a higher priority for the Kueue.
> 
> To workaround this problem we have implemented a custom stop in Kueue, which takes 3 requests to stop:
> 
> 1. suspend
> 2. set startTime to nil
> 3. restore PodTemplate
> 
> So, while it is not very performant it works. So it is a high priority, but I would not call it urgent. We could follow a similar pattern for JobSet (one request to suspend, and one to restore PodTemplate), but I hope we can fix it in JobSet itself.

Yeah, that is the reason why we introduced the `JobWithCustomStop` interface...

### 2024-07-25T11:35:38Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2691#issuecomment-2250115059)

> So, while it is not very performant it works. So it is a high priority, but I would not call it urgent. We could follow a similar pattern for JobSet (one request to suspend, and one to restore PodTemplate), but I hope we can fix it in JobSet itself.

One thing is preemption or deactivation throughput, this 3 step stop mechanism obviously would bring us lower throughput preemption.
I guess that this may be a little bit of a deal in the big cluster. But, I'm not sure if this could be one of the use cases of https://github.com/kubernetes/kubernetes/issues/113221.

### 2024-07-25T11:41:27Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2691#issuecomment-2250124195)

IIUC https://github.com/kubernetes/kubernetes/issues/113221 is about it - to give us an "official" API to do what we do in Kueue. The fact that Kueue sets `status.startTime=nil` is hacky - external controllers should not mutate Status of objects managed by another controller, in principle. 

I think the idea "We could implement mutable scheduling directives after suspension if we set .status.startTime to nil when when we are confident that there all the running pods are at least terminating. " is that `.status.startTime` is set to nil by the k8s Job controller, not an external controller.

### 2024-07-25T11:50:31Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2691#issuecomment-2250138971)

> IIUC [kubernetes/kubernetes#113221](https://github.com/kubernetes/kubernetes/issues/113221) is about it - to give us an "official" API to do what we do in Kueue. The fact that Kueue sets `status.startTime=nil` is hacky - external controllers should not mutate Status of objects managed by another controller, in principle.
> 
> I think the idea "We could implement mutable scheduling directives after suspension if we set .status.startTime to nil when when we are confident that there all the running pods are at least terminating. " is that `.status.startTime` is set to nil by the k8s Job controller, not an external controller.

I agree with you. Additionally, nice to have verifications if the `.status.active` and `.status.terminating` are 0.
Anyway, if we can discuss this in the sig-apps or wg-batch meeting for the next kubernetes release iteration, it sounds attractive.

- 2024-10-23T16:55:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2691#issuecomment-2432853984)
- 2024-10-23T16:55:49Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-10-23T20:24:23Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2691#issuecomment-2433368342)

/remove-lifecycle stale

- 2024-10-23T20:24:25Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-10-24T06:51:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2691#issuecomment-2434443801)

I think this is already addressed by the fix in JobSet: https://github.com/kubernetes-sigs/jobset/pull/644, followed up by the merge of e2e test in Kueue: https://github.com/kubernetes-sigs/kueue/pull/2700 (the e2e test covers to the scenario in the issue). 
/close

- 2024-10-24T06:52:01Z · @k8s-ci-robot closed this (completed)
- 2024-10-24T06:52:02Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2691#issuecomment-2434443945)
