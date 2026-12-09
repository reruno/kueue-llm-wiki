---
kind: issue
number: 101
title: "Integration test is flaky for status updates"
url: "https://github.com/kubernetes-sigs/kueue/issues/101"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-03-08T18:27:44Z
updated: 2022-03-28T14:39:24Z
closed: 2022-03-28T14:39:24Z
labels: ["help wanted", "priority/important-soon", "kind/flake"]
milestone: null
assignees: ["ArangoGutierrez"]
participants: ["ahg-g", "alculquicondor", "ArangoGutierrez", "denkensk"]
mentioned: ["alculquicondor", "arangogutierrez"]
issue_type: null
parent: null
sub_issues: []
closed_by: [120, 154]
reactions: 0
comments: 42
---

# Issue #101: Integration test is flaky for status updates

## Description

see https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/90/pull-kueue-test-integration-main/1501214768197799936

## Timeline

- 2022-03-08T18:27:44Z · @ahg-g labels: added `kind/flake`

### 2022-03-08T18:35:38Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1062084107)

I have been thinking about a possible flake that would affect all our status updates.

1. We get an event for the updated QueuedWorkload.
2. The queue controller picks it up, updates the Queue status.
3. The queuedworkloadcontroller picks it up, updates the queue manager.

Result: the Queue status is outdated and nothing will bring it back :(

The same could happen for ClusterQueue status and the cache.

If that's the case, we should look into a way for the queuedworkload controller to `Add` events to the Queue/ClusterQueue reconcilers' workerqueue.

### 2022-03-08T21:20:22Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1062223252)

/help

- 2022-03-08T21:20:23Z · @k8s-ci-robot (bot): @ahg-g: This request has been marked as needing help from a contributor. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any… · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1062223269)
- 2022-03-08T21:20:23Z · @k8s-ci-robot labels: added `help wanted`

### 2022-03-09T16:06:27Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1063089294)

Another one :(

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/100/pull-kueue-test-integration-main/1501589190414962688

Could it be specific to the queue controller?

- 2022-03-09T16:07:34Z · @alculquicondor referenced in PR [#100](https://github.com/kubernetes-sigs/kueue/pull/100)

### 2022-03-09T16:12:08Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1063095400)

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/104/pull-kueue-test-integration-main/1501588334315573248

### 2022-03-09T20:10:39Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1063321250)

/priority important-soon

- 2022-03-09T20:10:40Z · @k8s-ci-robot labels: added `priority/important-soon`

### 2022-03-09T20:41:56Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1063352268)

Spending today afternoon on this topic
might un-assign if not successful 
/assign

- 2022-03-09T20:41:57Z · @k8s-ci-robot assigned @ArangoGutierrez
- 2022-03-09T21:19:49Z · @ArangoGutierrez referenced in PR [#107](https://github.com/kubernetes-sigs/kueue/pull/107)

### 2022-03-09T21:54:02Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1063410790)

Managed to reproduce locally after several runs 
```bash
    STEP: Creating workloads 03/09/22 16:48:04.446
  << End Captured GinkgoWriter Output

  Timed out after 10.001s.
  Mismatch (-want,+got):
    v1alpha1.QueueStatus{
  -     PendingWorkloads: 3,
  +     PendingWorkloads: 2,
    }
  
  In [It] at: /home/eduardo/sdk/github/kubernetes-sigs/kueue/test/integration/controller/core/queue_controller_test.go:84
------------------------------
•

Ran 2 of 2 Specs in 17.084 seconds
FAIL! -- 1 Passed | 1 Failed | 0 Pending | 0 Skipped
--- FAIL: TestAPIs (17.08s)
```

Seems to alight with Aldo idea of it being around the Queue controller

### 2022-03-09T22:44:48Z · @ArangoGutierrez commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1063454900)

I think #105 can help fix this, one of the issues is that we are not updating the queuedWorkload.Status enough, I could test by changing 
https://github.com/kubernetes-sigs/kueue/blob/611e10ea9eb8092ed55f503f5581058b94996ce9/pkg/controller/core/queue_controller.go#L136-L143

to

```go
func (h *queuedWorkloadHandler) Update(e event.UpdateEvent, q workqueue.RateLimitingInterface) {
	oldQW := e.ObjectOld.(*kueue.QueuedWorkload)
	newQW := e.ObjectOld.(*kueue.QueuedWorkload)
	if workloadStatus(oldQW) != workloadStatus(newQW) {
		q.Add(requestForQueueStatus(newQW))
	}
	if newQW.Spec.QueueName != oldQW.Spec.QueueName {
		q.Add(requestForQueueStatus(oldQW))
	}
}
```

Test now fails every time, meaning the old and new status are almost always the same

### 2022-03-10T13:36:15Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1064072045)

Did you observe any failures for the ClusterQueue controller?

>  one of the issues is that we are not updating the queuedWorkload.Status enough

I don't think we should solve this by "being more noisy". If there is a race condition, we should solve it.

Were you able to confirm if my theory in https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1062084107 is the actual cause?

### 2022-03-10T14:43:08Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1064137145)

After a long `while true` loop, the only test failing is always `queue_controller_test.go` , so it is probably around that place , always around `PendingWorkloads` not being what expected 

It feels like a race condition when calling 
https://github.com/kubernetes-sigs/kueue/blob/b40d12cb980faa3f6d3b308f93502a6acba3b8b9/pkg/queue/manager.go#L108-L115

### 2022-03-10T15:01:08Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1064155541)

🤔 
`go test -race -count=1 ./test/integration/... ` 

`-race` removes the error (while loop not triggered the error yet)

### 2022-03-10T15:05:21Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1064160013)

> thinking `go test -race -count=1 ./test/integration/... `
> 
> `-race` removes the error (while loop not triggered the error yet)

Take it back, the `while true` finally caught it 

```bash
------------------------------
• [FAILED] [10.302 seconds]
Queue controller
/home/eduardo/sdk/github/kubernetes-sigs/kueue/test/integration/controller/core/queue_controller_test.go:33
  [It] Should update status when workloads are created
  /home/eduardo/sdk/github/kubernetes-sigs/kueue/test/integration/controller/core/queue_controller_test.go:63

  Begin Captured GinkgoWriter Output >>
    STEP: Creating workloads 03/10/22 10:04:10.159
    1.6469246501720223e+09      ERROR   controller.queue        Reconciler error        {"reconciler group": "kueue.x-k8s.io", "reconciler kind": "Queue", "name": "queue", "namespace": "core-queue-q4ghk", "error": "Operation cannot be fulfilled on queues.kueue.x-k8s.io \"queue\": the object has been modified; please apply your changes to the latest version and try again"}
    sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).processNextWorkItem
        /home/eduardo/go/pkg/mod/sigs.k8s.io/controller-runtime@v0.11.0/pkg/internal/controller/controller.go:266
    sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).Start.func2.2
        /home/eduardo/go/pkg/mod/sigs.k8s.io/controller-runtime@v0.11.0/pkg/internal/controller/controller.go:227
    STEP: Finishing workloads 03/10/22 10:04:10.427
  << End Captured GinkgoWriter Output

  Timed out after 10.001s.
  Mismatch (-want,+got):
    v1alpha1.QueueStatus{
  -     PendingWorkloads: 0,
  +     PendingWorkloads: 1,
    }
  
  In [It] at: /home/eduardo/sdk/github/kubernetes-sigs/kueue/test/integration/controller/core/queue_controller_test.go:98
------------------------------

Ran 2 of 2 Specs in 17.943 seconds
FAIL! -- 1 Passed | 1 Failed | 0 Pending | 0 Skipped
--- FAIL: TestAPIs (17.94s)
```

### 2022-03-10T15:17:50Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1064172745)

If my theory is correct, we should also observe failures for cluster queues.

**But...**

The reason we don't might be because of the "assume" mechanism: Before we update the QW in the API, we update it in the cache, so the cache is up to date.

Maybe it could still fail for the case when a workload finishes (we do a CQ reconcile, but the cache update happens later).

### 2022-03-10T15:21:45Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1064177094)

I think you should be able to verify my theory if you raise the log level to 2 or 3 (not sure how to do that on tests) to see the order in which we process events. If it's not easy to setup a flag, feel free to hardcode the level somewhere in test/integration/framework.

- 2022-03-10T15:37:30Z · @alculquicondor referenced in PR [#97](https://github.com/kubernetes-sigs/kueue/pull/97)

### 2022-03-10T16:07:34Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1064225688)

> I think you should be able to verify my theory if you raise the log level to 2 or 3 (not sure how to do that on tests) to see the order in which we process events. If it's not easy to setup a flag, feel free to hardcode the level somewhere in test/integration/framework.

`--args --ginkgo.vv -test.v`

### 2022-03-10T16:25:10Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1064251656)

It seems that the different between Queue and ClusterQueue is that in ClusterQueue we always add an event when an admitted QW is updated https://github.com/kubernetes-sigs/kueue/blob/b40d12cb980faa3f6d3b308f93502a6acba3b8b9/pkg/controller/core/clusterqueue_controller.go#L147

While in Queue we do that only if the queue name changed
https://github.com/kubernetes-sigs/kueue/blob/b40d12cb980faa3f6d3b308f93502a6acba3b8b9/pkg/controller/core/queue_controller.go#L140

### 2022-03-10T16:28:43Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1064255898)

> I don't think we should solve this by "being more noisy". If there is a race condition, we should solve it.

@alculquicondor shouldn't we update the Queue status when a Workload finishes? currently this is not guaranteed, right?

### 2022-03-10T16:34:19Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1064262773)

> While in Queue we do that only if the queue name changed

But if the queue name doesn't change, that's covered too:

https://github.com/kubernetes-sigs/kueue/blob/b40d12cb980faa3f6d3b308f93502a6acba3b8b9/pkg/controller/core/queue_controller.go#L139-L142

> shouldn't we update the Queue status when a Workload finishes? currently this is not guaranteed, right?

We do. But I think the queue manager might have old information, because the code to update it is in the queuedworkload_controller.

### 2022-03-10T16:52:58Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1064281509)

ah, I missed the line above!

### 2022-03-10T17:27:39Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1064314596)

with verbosity activated

this can provide clues to this
```bash
    1.6469298507993455e+09      ERROR   controller.queue        Reconciler error        {"reconciler group": "kueue.x-k8s.io", "reconciler kind": "Queue", "name": "queue", "namespace": "core-queue-sx92t", "error": "Operation cannot be ful
filled on queues.kueue.x-k8s.io \"queue\": the object has been modified; please apply your changes to the latest version and try again"}
```
This flake is indeed a race condition around queue controller

### 2022-03-10T17:40:04Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1064325469)

Those kind of errors are expected. We always load the object from the informer cache and then update. It's possible that we are trying to update a queue that just got updated and the informer cache didn't have the time to update. But that's fine, because we will try to reconcile again.

### 2022-03-10T17:49:07Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1064333169)

> The queuedcontroller picks it up, updates the queue manager.

I got confused, I guess you mean queuedworkload_controller; if so, yes, I agree this is clearly the race condition.

### 2022-03-11T02:30:01Z · @ArangoGutierrez commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1064710269)

Agree, after a lot of back and forth , the race condition is on the `queuedworkload_controller` 
https://github.com/kubernetes-sigs/kueue/blob/14cc822119b2b7eb9bc8480e8d2088da263830ca/pkg/controller/core/queuedworkload_controller.go#L65-L170

During the integration tests, the race condition is seen after creating, updating or deleting (finishing) a workload, the queue.status or clusterqueue.status has still 1 or 2 pendingWorkloads.

- 2022-03-14T13:42:01Z · @ArangoGutierrez referenced in PR [#117](https://github.com/kubernetes-sigs/kueue/pull/117)

### 2022-03-15T13:19:08Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1067979221)

I am seeing this flake in ClusterQueue with real deployment.

The race is now clear, two events at the same time: one updating the internal state and one trying to update status. We need to synchronize them or merge those two

### 2022-03-15T13:20:13Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1067980243)

I actually wonder if we should simply have a timer that wakes up every few seconds to check if there was an update and reflect it, this should be simpler, reliable and fairly acceptable UX.

### 2022-03-15T13:39:30Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1068000540)

We just need to trigger the Reconcile from queuedworkload_controller. @ArangoGutierrez is looking into how to do that with controller-runtime.

> I actually wonder if we should simply have a timer that wakes up every few seconds to check if there was an update and reflect it

How often? Iterate over all objects? It sounds like the kind of rabbit hole the old CronJob went into.

### 2022-03-15T13:49:19Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1068010466)

/retitle Integration test is flaky for status updates

- 2022-03-15T13:49:20Z · @k8s-ci-robot changed the title from "queue-controller integration test is flaky"

### 2022-03-15T13:56:12Z · @ahg-g commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1068017628)

> We just need to trigger the Reconcile from queuedworkload_controller. @ArangoGutierrez is looking into how to do that with controller-runtime.

We need to throttle the update frequency and perhaps do some form of batching, issuing an update on every workload that starts or finish could be too much in a busy cluster.

> How often? Iterate over all objects? It sounds like the kind of rabbit hole the old CronJob went into.

I think this is different, and could be a reasonable short term solution; for one, we wouldn't be listing from the API server, the list is already indexed in memory; second, the scale is different: the number of Qs and CQs should be a lot less than number of jobs. We already iterate over all nodes and sometimes pods in the scheduler, which is far more than what we would have as Qs/QCs.

### 2022-03-15T13:59:52Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1068021644)

> We need to throttle the update frequency and perhaps do some form of batching, issuing an update on every workload that starts or finish could be too much in a busy cluster.

That's not hard to do.

```golang
workqueue.AddAfter(key, batchPeriod)
```

### 2022-03-15T14:03:05Z · @ahg-g commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1068025136)

> workqueue.AddAfter(key, batchPeriod)

How would that batch things? doesn't it just shift processing the events?

This actually might a good short term hack to fix the flake, just delay the status update a few seconds :)

### 2022-03-15T14:06:15Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1068028595)

> How would that batch things? doesn't it just shift processing the events?

hmm, actually this would help because we don't need the other events to be processed to reflect on the status.

### 2022-03-15T14:19:23Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1068042539)

so if at 00:00 you do `AddAfter(key, 1h)`

Any other calls between 00:00 and 01:00 are basically ignored.

### 2022-03-15T15:33:48Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1068129007)

tried this solution by doing `s/Add/AddAfter` here
https://github.com/kubernetes-sigs/kueue/blob/fc647daae1b4ebe9e4cc9a438e1f068ff2fcd14b/pkg/controller/core/queue_controller.go#L129-L164

and up to 3 seconds, the e2e still fails :(

### 2022-03-15T15:39:15Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1068134784)

Yesterday I played around changing the controller watch from `kind` to `informer` but is still the same race.

### 2022-03-15T15:45:10Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1068142047)

> and up to 3 seconds, the e2e still fails :(

did you do it to all of them? seems working better for me in a live cluster. Of course timing is never going to solve a flake, but I am surprised that it is still happening frequent enough for you to spot it.

- 2022-03-15T15:52:00Z · @ArangoGutierrez referenced in PR [#120](https://github.com/kubernetes-sigs/kueue/pull/120)

### 2022-03-15T15:52:57Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1068151292)

testing it on PROW infra.

### 2022-03-15T15:55:52Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1068154500)

Here you go -> https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/120/pull-kueue-test-integration-main/1503761433379213312

### 2022-03-15T15:58:21Z · @ArangoGutierrez commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1068157645)

#120 got 1/5 runs

### 2022-03-15T16:30:00Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1068194734)

Locally using `while true; do KUBEBUILDER_ASSETS="/home/eduardo/.local/share/kubebuilder-envtest/k8s/1.23.3-linux-amd64" go test -count=1 ./test/integration/...; done` 
Test fails 1/8 times

- 2022-03-15T17:18:37Z · @ArangoGutierrez referenced in PR [#121](https://github.com/kubernetes-sigs/kueue/pull/121)
- 2022-03-15T19:59:43Z · @k8s-ci-robot closed this (completed)

### 2022-03-15T20:09:20Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1068421146)

/reopen

this is mitigated, not fixed.

- 2022-03-15T20:09:33Z · @k8s-ci-robot (bot): @alculquicondor: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/101#issuecomment-1068421336)
- 2022-03-15T20:09:33Z · @k8s-ci-robot reopened this
- 2022-03-16T13:16:55Z · @ArangoGutierrez referenced in issue [#102](https://github.com/kubernetes-sigs/kueue/issues/102)
- 2022-03-18T21:35:44Z · @ArangoGutierrez referenced in PR [#125](https://github.com/kubernetes-sigs/kueue/pull/125)
- 2022-03-25T19:56:57Z · @alculquicondor referenced in PR [#154](https://github.com/kubernetes-sigs/kueue/pull/154)
- 2022-03-28T14:39:24Z · @k8s-ci-robot closed this (completed)
