---
kind: issue
number: 1215
title: "When a job resets reclaimable pods when evicted, it gets stuck due to Workload validation"
url: "https://github.com/kubernetes-sigs/kueue/issues/1215"
state: closed
state_reason: completed
author: "GhangZh"
author_association: CONTRIBUTOR
created: 2023-10-17T08:14:48Z
updated: 2023-10-28T07:59:38Z
closed: 2023-10-28T07:59:38Z
labels: ["kind/feature"]
milestone: null
assignees: ["yaroslava-serdiuk"]
participants: ["alculquicondor", "GhangZh", "mimowo", "trasc", "yaroslava-serdiuk"]
mentioned: ["ghangzh", "mimowo", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1277]
reactions: 0
comments: 18
---

# Issue #1215: When a job resets reclaimable pods when evicted, it gets stuck due to Workload validation

## Description

If the workload is preempted, will ReclaimablePod be set to nil?
![image](https://github.com/kubernetes-sigs/kueue/assets/92301646/56036425-2fc6-410d-844e-02b864c4c218)
```bash
{"level":"error","ts":"2023-10-16T12:47:55.770288657Z","caller":"controller/controller.go:324","msg":"Reconciler error","controller":"job","controllerGroup":"batch.volcano.sh","controllerKind":"Job","Job":{"name":"hobot-job-xxx","namespace":"cpu-preempt"},"namespace":"cpu-preempt","name":"hobot-job-xxx","reconcileID":"f4abf36a-f5f2-4ec0-bbae-31b49cfef394","error":"admission webhook \"[vworkload.kb.io](http://vworkload.kb.io/)\" denied the request: status.reclaimablePods[main]: Required value: cannot be removed","stacktrace":"[sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).reconcileHandler\n\t/gopath/pkg/mod/sigs.k8s.io/controller-runtime@v0.15.0/pkg/internal/controller/controller.go:324\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).processNextWorkItem\n\t/gopath/pkg/mod/sigs.k8s.io/controller-runtime@v0.15.0/pkg/internal/controller/controller.go:265\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).Start.func2.2\n\t/gopath/pkg/mod/sigs.k8s.io/controller-runtime@v0.15.0/pkg/internal/controller/controller.go:226](http://sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).reconcileHandler/n/t/gopath/pkg/mod/sigs.k8s.io/controller-runtime@v0.15.0/pkg/internal/controller/controller.go:324/nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).processNextWorkItem/n/t/gopath/pkg/mod/sigs.k8s.io/controller-runtime@v0.15.0/pkg/internal/controller/controller.go:265/nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).Start.func2.2/n/t/gopath/pkg/mod/sigs.k8s.io/controller-runtime@v0.15.0/pkg/internal/controller/controller.go:226)"}
```
Is this our normal logic, or am I using it incorrectly, which would cause the webhook checksum to fail for the departure workload.

## Timeline

- 2023-10-17T08:14:48Z · @GhangZh labels: added `kind/support`

### 2023-10-17T13:13:36Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1215#issuecomment-1766394486)

cc @trasc 

Yes, the reclaimable pods should stay, because those reclaimable pods shouldn't be recreated when the job is resumed.

Can you elaborate about the webhook failure?

- 2023-10-17T13:24:16Z · @alculquicondor referenced in issue [#1216](https://github.com/kubernetes-sigs/kueue/issues/1216)

### 2023-10-17T13:27:25Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1215#issuecomment-1766419047)

I opened a couple of follow ups based on your question

- 2023-10-17T13:27:57Z · @alculquicondor referenced in issue [#1217](https://github.com/kubernetes-sigs/kueue/issues/1217)

### 2023-10-17T13:29:50Z · @GhangZh commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1215#issuecomment-1766423705)

> cc @trasc
> 
> Yes, the reclaimable pods should stay, because those reclaimable pods shouldn't be recreated when the job is resumed.
> 
> Can you elaborate about the webhook failure?

1. Queue A resources to meet the minCount, task jobA normal operation, such as some of the pod has been completed, ReclaimPod will record the number of completed, but there are still part of the pod in the running
2. At this time, queue A is preempted by the task of queue B will happen this webhook failure

### 2023-10-17T13:33:43Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1215#issuecomment-1766430894)

I see
/kind bug

- 2023-10-17T13:33:45Z · @k8s-ci-robot labels: added `kind/bug`

### 2023-10-17T13:33:49Z · @GhangZh commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1215#issuecomment-1766431085)

> I opened a couple of follow ups based on your question

That's great. I really need this.

### 2023-10-17T13:34:23Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1215#issuecomment-1766432082)

/remove-kind support

- 2023-10-17T13:34:24Z · @k8s-ci-robot labels: removed `kind/support`

### 2023-10-17T13:35:28Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1215#issuecomment-1766433971)

/retitle When a job with reclaimable pods is evicted, a webhook failure prevents it from preemption.

- 2023-10-17T13:35:29Z · @k8s-ci-robot changed the title from "If the workload is preempted,What will ReclaimablePod be changed to?"

### 2023-10-17T14:06:16Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1215#issuecomment-1766493614)

/assign @mimowo

- 2023-10-17T14:06:18Z · @k8s-ci-robot assigned @mimowo

### 2023-10-18T05:25:08Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1215#issuecomment-1767665772)

skipping https://github.com/kubernetes-sigs/kueue/blob/525098b838eb28ee241cf1aaee5e53f161d30a0c/pkg/controller/jobframework/reconciler.go#L268-L278

while the workload has the evicted condition set, should do the trick.

### 2023-10-18T14:20:05Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1215#issuecomment-1768570453)

why? Are you suggesting that, during suspend, the calculation for number of reclaimable pods is somehow decreasing?

### 2023-10-19T13:31:06Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1215#issuecomment-1770996387)

/assign

- 2023-10-19T13:31:08Z · @k8s-ci-robot assigned @yaroslava-serdiuk

### 2023-10-19T13:35:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1215#issuecomment-1771003510)

/unassign

- 2023-10-19T13:35:02Z · @k8s-ci-robot unassigned @mimowo

### 2023-10-20T08:00:43Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1215#issuecomment-1772266054)

> why? Are you suggesting that, during suspend, the calculation for number of reclaimable pods is somehow decreasing?

Yes it could be,  it's not the case for `batch/job` but for other kind of jobs, as long as workload is not attempting to increase it's usage while holding a quota-reservation it should be fine.

### 2023-10-20T14:01:10Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1215#issuecomment-1772796312)

@GhangZh in which job API were you observing this?

### 2023-10-20T14:18:22Z · @GhangZh commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1215#issuecomment-1772826898)

> @GhangZh in which job API were you observing this?

volcano job
Is kueue designed to complete a portion of the pod and then be suspended, and then when it is re-run it will only start the remaining pods?

### 2023-10-20T15:14:46Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1215#issuecomment-1772929537)

I see.
Yes, that's correct.
If vcjob can't support this, you can choose not to implement `ReclaimablePods` and it will be assumed zero.

Otherwise, have a look at Job's implementation https://github.com/kubernetes-sigs/kueue/blob/6c812be6d9bbe2214cae5cfcaa33953f7a14fdba/pkg/controller/jobs/job/job_controller.go#L190

We rely on the succeeded count

### 2023-10-20T15:17:47Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1215#issuecomment-1772934165)

I guess we could do something along the lines of https://github.com/kubernetes-sigs/kueue/issues/1215#issuecomment-1767665772

Or change the webhook to allow reclaimable pods to go to zero when the job is suspended. This way, we don't make assumptions about whether the job needs to restart from scratch or not.

/remove-kind bug
/kind feature

- 2023-10-20T15:17:49Z · @k8s-ci-robot labels: added `kind/feature`; removed `kind/bug`

### 2023-10-20T15:19:07Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1215#issuecomment-1772936158)

/retitle When a job resets reclaimable pods when evicted, it gets stuck due to Workload validation

- 2023-10-20T15:19:09Z · @k8s-ci-robot changed the title from "When a job with reclaimable pods is evicted, a webhook failure prevents it from preemption."
- 2023-10-27T11:14:20Z · @yaroslava-serdiuk referenced in PR [#1277](https://github.com/kubernetes-sigs/kueue/pull/1277)
- 2023-10-28T07:59:38Z · @k8s-ci-robot closed this (completed)
