---
kind: issue
number: 241
title: "A workload may not be retried if setting the Admission field fails"
url: "https://github.com/kubernetes-sigs/kueue/issues/241"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-05-01T03:16:48Z
updated: 2022-05-07T09:18:29Z
closed: 2022-05-07T09:18:29Z
labels: ["kind/bug"]
milestone: null
assignees: ["alculquicondor"]
participants: ["ahg-g", "alculquicondor", "kerthcet"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 13
---

# Issue #241: A workload may not be retried if setting the Admission field fails

## Description

**What happened**:

Test flake: https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/227/pull-kueue-test-integration-main/1520594730851766272

From the [logs](https://storage.googleapis.com/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/227/pull-kueue-test-integration-main/1520594730851766272/build-log.txt) , the workload was assumed but we failed to set the `Admission`  field because the object has changed:

```
Could not admit workload and assigning flavors in apiserver	{"workload": {"name":"job","namespace":"core-67497"}, 
"clusterQueue": {"name":"cluster-queue-with-selector"}, "error": "Operation cannot be fulfilled on workloads.kueue.x-k8s.io 
\"job\": the object has been modified; please apply your changes to the latest version and try again"}
```

and requeuing the workload didn't actually add it to the queue because the workload already existed, which is expected:

```
scheduler	Workload re-queued	{"workload": {"name":"job","namespace":"core-67497"}, "clusterQueue": 
{"name":"cluster-queue-with-selector"}, "workload": {"name":"job","namespace":"core-67497"}, 
"queue": {"name":"queue-for-selector","namespace":"core-67497"}, "added": false, "status": "assumed"}
```

but then the logs don't show that the workload was tried again, and so the scheduler never got to retry to set the admission field again in the apiserver.

**What you expected to happen**:

The workload to be retried and eventually admitted.

/kind bug

## Timeline

- 2022-05-01T03:16:48Z · @ahg-g labels: added `kind/bug`
- 2022-05-01T03:17:03Z · @ahg-g changed the title from "A workload may not be retried if setting binding fails "
- 2022-05-01T03:17:50Z · @ahg-g referenced in PR [#227](https://github.com/kubernetes-sigs/kueue/pull/227)
- 2022-05-01T15:12:31Z · @kerthcet referenced in PR [#242](https://github.com/kubernetes-sigs/kueue/pull/242)

### 2022-05-02T13:52:00Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/241#issuecomment-1114908315)

> and requeuing the workload didn't actually add it to the queue because the workload already existed, which is expected:

It existed because of the update event that happened during the scheduling cycle?
If so, wouldn't the pod be in the scheduling queue?

In any case, we need to prioritize SSA #164

### 2022-05-02T22:52:15Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/241#issuecomment-1115444015)

/assign

Even without SSA, there should have been more retries. I can investigate.

- 2022-05-02T22:52:16Z · @k8s-ci-robot assigned @alculquicondor

### 2022-05-03T03:25:03Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/241#issuecomment-1115624248)

I am guessing this is starting to happen because we shifted to use BestEffortFIFO in all the integration tests.

### 2022-05-03T03:44:34Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/241#issuecomment-1115690804)

There is another flake, slightly similar, but not exactly: https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/224/pull-kueue-test-integration-main/1521319895239757824

This case could be solved with SSA, but still why are we not trying with the newer version in the following attempts? 

btw, this potential bug is showing up probably because we are testing with the job-controller using Job, so there is certainly benefit to keep having those scheduler tests using jobs rather than workload only.

- 2022-05-03T10:57:09Z · @kerthcet referenced in PR [#245](https://github.com/kubernetes-sigs/kueue/pull/245)

### 2022-05-03T10:59:14Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/241#issuecomment-1115971160)

I think this pr https://github.com/kubernetes-sigs/kueue/pull/245 maybe solve the problem. I just make sure that the element requeued is the newest. At least to me, I haven't meet this error after.

### 2022-05-03T14:06:40Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/241#issuecomment-1116141980)

I think this could happen with just one workload if it barely fits in the ClusterQueue. This is the sequence of events:

1. Create workload
2. Workload is updated with pending status because Queue doesn't exist
3. Create queue
4. Workload is assumed and goes into async admission.
5. Event for update in 2 is received.
6. Scheduler tries to schedule the workload again. Since another version of the same workload is already assumed, it doesn't fit again. The workload is put in the inadmissible set.
7. The async admission fails because the workload had changed.
8. The workload is requeued, but with an old version. The newer version remains in the inadmissible set.

### 2022-05-03T14:10:17Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/241#issuecomment-1116145903)

We could say that there are 2 bugs, as described in step 8 above. #245 only resolves the first part, but leaves a phantom workload in the inadmissible set.

Solving just the second bug might make the first problem a non-bug.  But maybe it's better to always try to re-queue the newer version?

### 2022-05-03T14:51:38Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/241#issuecomment-1116192260)

> btw, this potential bug is showing up probably because we are testing with the job-controller using Job, so there is certainly benefit to keep having those scheduler tests using jobs rather than workload only.

I think it's still independent of it.

- 2022-05-03T15:06:59Z · @alculquicondor referenced in PR [#246](https://github.com/kubernetes-sigs/kueue/pull/246)

### 2022-05-03T15:24:37Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/241#issuecomment-1116228919)

> I think this could happen with just one workload if it barely fits in the ClusterQueue. This is the sequence of events:
> 
> 1. Create workload
> 2. Workload is updated with pending status because Queue doesn't exist
> 3. Create queue
> 4. Workload is assumed and goes into async admission.
> 5. Event for update in 2 is received.
> 6. Scheduler tries to schedule the workload again. Since another version of the same workload is already assumed, it doesn't fit again. The workload is put in the inadmissible set.
> 7. The async admission fails because the workload had changed.
> 8. The workload is requeued, but with an old version. The newer version remains in the inadmissible set.

The failing test is a StrictFIFO queue, and this problem might still happen. I have add some explains here https://github.com/kubernetes-sigs/kueue/pull/245#discussion_r863892663, maybe helpful.

### 2022-05-03T15:30:48Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/241#issuecomment-1116235695)

The error in the link above https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/224/pull-kueue-test-integration-main/1521319895239757824 is on a BestEffortFIFO queue.

I missed analyzing the original link https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/227/pull-kueue-test-integration-main/1520594730851766272. I'll do that now.

### 2022-05-03T17:45:58Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/241#issuecomment-1116376010)

Analysis for https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/227/pull-kueue-test-integration-main/1520594730851766272 is quite different.

1. Create workload
2. Admission attempt 1: fails because the namespace doesn't match. This produces a status update.
3. Workload is requeued immediately, because the queue is StrictFIFO
4. Admission attempt 2: enters the async admission.
5. Event for step 2 is receive, workload is queued again.
6. Admission attempt 3 starts, now the workload is not in the queue. The attempt fails because the workload is already assumed.
8.  Async admission from attemp 2 fails, because there was an update in the workload object. Requeue first version of the workload. Since there is no copy of the workload in the queues, it is accepted.
9. Requeue from admission attempt doesn't actually requeue, because the workload is already there. This version of the workload is lost.

With this analysis, I now agree that #245 is also necessary.

### 2022-05-03T18:31:17Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/241#issuecomment-1116425545)

> > btw, this potential bug is showing up probably because we are testing with the job-controller using Job, so there is certainly benefit to keep having those scheduler tests using jobs rather than workload only.
> 
> I think it's still independent of it.

May be, but this issue shows the tricky race conditions that could happen when objects are being updated by different controllers; the job controller is also involved in updating the workload object, and so it is beneficial to also have it in the test.

### 2022-05-07T09:18:29Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/241#issuecomment-1120172997)

With https://github.com/kubernetes-sigs/kueue/pull/245 being merged, I assume we can close this issue

- 2022-05-07T09:18:29Z · @ahg-g closed this (completed)
