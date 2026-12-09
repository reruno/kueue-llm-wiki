---
kind: issue
number: 911
title: "Flaky E2E test: when Creating a Job With Queueing Should unsuspend a job and set nodeSelectors"
url: "https://github.com/kubernetes-sigs/kueue/issues/911"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-06-27T20:05:18Z
updated: 2023-06-27T21:26:19Z
closed: 2023-06-27T21:26:19Z
labels: ["kind/bug"]
milestone: null
assignees: ["tenzen-y"]
participants: ["alculquicondor", "tenzen-y", "trasc"]
mentioned: ["tenzen-y", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 11
---

# Issue #911: Flaky E2E test: when Creating a Job With Queueing Should unsuspend a job and set nodeSelectors

## Description

**What happened**:

Flaky test https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/903/pull-kueue-test-e2e-main-1-24/1673404497516302336

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`): 1.24
- Kueue version (use `git describe --tags --dirty --always`): main
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2023-06-27T20:05:18Z · @alculquicondor labels: added `kind/bug`
- 2023-06-27T20:05:58Z · @alculquicondor referenced in PR [#903](https://github.com/kubernetes-sigs/kueue/pull/903)

### 2023-06-27T20:06:06Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/911#issuecomment-1610142297)

/assign @trasc

- 2023-06-27T20:06:08Z · @k8s-ci-robot assigned @trasc

### 2023-06-27T20:21:57Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/911#issuecomment-1610161490)

cc @tenzen-y

### 2023-06-27T20:31:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/911#issuecomment-1610172282)

We need to check which verification failed. `workload.IsAdmitted(createdWorkload)` vs `apimeta.IsStatusConditionTrue(createdWorkload.Status.Conditions, kueue.WorkloadFinished)`.

### 2023-06-27T20:36:09Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/911#issuecomment-1610176842)

kueue logs:
```
{"level":"Level(-2)","ts":"2023-06-26T19:00:31.304074482Z","logger":"scheduler","caller":"scheduler/scheduler.go:400","msg":"Workload successfully admitted and assigned flavors","workload":{"name":"job-test-job-11501","namespace":"e2e-rh7w4"},"clusterQueue":{"name":"cluster-queue"},"assignments":[{"name":"main","flavors":{"cpu":"on-demand","memory":"on-demand"},"resourceUsage":{"cpu":"1","memory":"20Mi"},"count":1}]}
```

k8s job controller logs:

```
I0626 19:01:13.242968       1 event.go:294] "Event occurred" object="e2e-rh7w4/test-job" fieldPath="" kind="Job" apiVersion="batch/v1" type="Normal" reason="Completed" message="Job completed"
```

That's more than 30s later. I think the test just timed out.

### 2023-06-27T20:39:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/911#issuecomment-1610180483)

> kueue logs:
> 
> ```
> {"level":"Level(-2)","ts":"2023-06-26T19:00:31.304074482Z","logger":"scheduler","caller":"scheduler/scheduler.go:400","msg":"Workload successfully admitted and assigned flavors","workload":{"name":"job-test-job-11501","namespace":"e2e-rh7w4"},"clusterQueue":{"name":"cluster-queue"},"assignments":[{"name":"main","flavors":{"cpu":"on-demand","memory":"on-demand"},"resourceUsage":{"cpu":"1","memory":"20Mi"},"count":1}]}
> ```
> 
> k8s job controller logs:
> 
> ```
> I0626 19:01:13.242968       1 event.go:294] "Event occurred" object="e2e-rh7w4/test-job" fieldPath="" kind="Job" apiVersion="batch/v1" type="Normal" reason="Completed" message="Job completed"
> ```
> 
> That's more than 30s later. I think the test just timed out.

I see. Maybe the kube-apiserver's load is heavy.

### 2023-06-27T20:42:39Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/911#issuecomment-1610183718)

Ah, we didn't increase resource requests in https://github.com/kubernetes/test-infra/blob/1c382cce4cc1d6970d19294d13d9294cb999c9d6/config/jobs/kubernetes-sigs/kueue/kueue-presubmits-main.yaml#L162-L168 although we increase kind nodes from 1 to 3.

### 2023-06-27T20:43:40Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/911#issuecomment-1610184742)

Previously, we had only a control-plan. But currently we have 3 nodes, a control-plan, and two workers.

### 2023-06-27T20:43:41Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/911#issuecomment-1610184751)

Yes, I was going to say the same thing :)
Let's increase that
/assign @tenzen-y 
/unassign @trasc

- 2023-06-27T20:43:42Z · @k8s-ci-robot unassigned @trasc
- 2023-06-27T20:43:42Z · @k8s-ci-robot assigned @tenzen-y
- 2023-06-27T20:56:06Z · @tenzen-y referenced in kubernetes/test-infra PR [#29948](https://github.com/kubernetes/test-infra/pull/29948)

### 2023-06-27T20:57:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/911#issuecomment-1610202562)

I created: https://github.com/kubernetes/test-infra/pull/29948

### 2023-06-27T21:26:15Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/911#issuecomment-1610242062)

/close

- 2023-06-27T21:26:19Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/911#issuecomment-1610242128)
- 2023-06-27T21:26:19Z · @k8s-ci-robot closed this (completed)
