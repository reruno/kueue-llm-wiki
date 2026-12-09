---
kind: issue
number: 3439
title: "Raise an event when a WorkloadPriorityClass.kueue.x-k8s.io is not found"
url: "https://github.com/kubernetes-sigs/kueue/issues/3439"
state: closed
state_reason: completed
author: akram
author_association: MEMBER
created: 2024-11-04T18:59:38Z
updated: 2026-08-19T22:33:10Z
closed: 2026-08-19T22:33:10Z
labels: ["kind/feature", "good first issue", "help wanted"]
milestone: null
assignees: ["j4ckstraw"]
participants: ["akram", "j4ckstraw", "kannon92", "mimowo", "tenzen-y", "thc1006", "wryyyds7"]
mentioned: ["akram", "j4ckstraw", "mbobrovskyi", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6688, 13645, 13775]
reactions: 0
comments: 25
---

# Issue #3439: Raise an event when a WorkloadPriorityClass.kueue.x-k8s.io is not found

## Description

**What would you like to be added**:
When a job is created with a specified  `kueue.x-k8s.io/priority-class` that does not exist ; then an event should be raised with a `Warning` level in the `namespace` of the `job` and with the job as the `involvedObject.name`

**Why is this needed**:
When such a job is created nothing happens and it is difficult for the user to understand what is wrong except by reading the kueue controller manager logs. As this may require admin privileges, user may just remain blocked while searching for information.

**Completion requirements**:

The keueue logs show the following error message:
```
{"level":"error","ts":"2024-11-04T18:56:42.686021656Z","caller":"controller/controller.go:329","msg":"Reconciler error","controller":"job","controllerGroup":"batch","controllerKind":"Job","Job":{"name":"low-priority-job-tg6tr","namespace":"keue-viz"},"namespace":"keue-viz","name":"low-priority-job-tg6tr","reconcileID":"1e033921-c262-401c-a462-28b74583ee51","error":"WorkloadPriorityClass.kueue.x-k8s.io \"low\" not found","stacktrace":"sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).reconcileHandler\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:329\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).processNextWorkItem\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:266\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).Start.func2.2\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:227"}

```

The relevant part being:
```
error":"WorkloadPriorityClass.kueue.x-k8s.io \"low\" not found",
```

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-11-04T18:59:38Z · @akram labels: added `kind/feature`

### 2024-11-05T08:26:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3439#issuecomment-2456527025)

+1, 
I'm also wondering if we should consider deactivating such a workload as it will not get scheduled until some manual intervention. WDYT @tenzen-y ?

### 2024-11-05T09:09:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3439#issuecomment-2456620164)

OTOH, maybe deactivating can be considered as a breaking change for some flows when the priority class is created after the workload or in parallel. So, I'm fine for just an event now.

### 2024-11-05T09:24:54Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3439#issuecomment-2456655293)

> OTOH, maybe deactivating can be considered as a breaking change for some flows when the priority class is created after the workload or in parallel. So, I'm fine for just an event now.

I think that we should implement the validation webhook to verify if the specified PriorityClass exists in the cluster.
That is the same specifications as the core API PriorityClass.

### 2024-11-05T09:51:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3439#issuecomment-2456715725)

> I think that we should implement the validation webhook to verify if the specified PriorityClass exists in the cluster.

Technically we could but IIUC this means validation per Job CRD which is a lot of code.

> That is the same specifications as the core API PriorityClass.

I just tested it using batch/Job and referenced a non-existing `priorityClassName`, but the Pod creation failed (Kueue was not installed). Then an event is sent for the owner Job:
```
Warning  FailedCreate  4s (x5 over 19s)  job-controller  Error creating: pods "sample-job-a-qsvvf-" is forbidden: no PriorityClass with name non-existing was found
```
So, on vanilla k8s the Job creation isn't blocked, and we get an event on the Job object. I think reproducing this is reasonable.

### 2024-11-05T09:54:31Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3439#issuecomment-2456722958)

> So, on vanilla k8s the Job creation isn't blocked, and we get an event on the Job object. I think reproducing this is reasonable.

Yeah, I indicated the Pod creation:

```shell
cat <<EOF | k apply -f -
> apiVersion: v1
kind: Pod
metadata:
  name: high-priority-pod
  namespace: default
spec:
  priorityClassName: high-priority
  containers:
    - name: nginx
      image: nginx:latest
      ports:
        - containerPort: 80
> EOF
Error from server (Forbidden): error when creating "STDIN": pods "high-priority-pod" is forbidden: no PriorityClass with name high-priority was found
```

### 2024-11-05T10:00:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3439#issuecomment-2456736695)

I see, but IIUC `WorkloadPriorityClass` does not translate to Pods, so we wouldn't be able to capture that in pod webhook.

### 2024-11-05T12:32:44Z · @akram commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3439#issuecomment-2457050635)

An additional 2cts: The admission controller should not protect from a later deletion of `WorkloadPriorityClass` .
One can create the workload with the existing `WorkloadPriorityClass` and then delete the `WorkloadPriorityClass` impacting already existing `Workloads`.

In any case, I think that transparency improves user experience. Even if the Workload is disabled, that would be great to log the event; or to have information in the status.

### 2024-11-05T12:39:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3439#issuecomment-2457063399)

Yes, we definitely want the event, the only thing is that if we deactivate then we already have a mechanism to propagate the event to the Job object, so the solution will be shorter by reusing this path, and the information will be reflected both in event and status. wdyt @tenzen-y ?

### 2025-01-24T11:34:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3439#issuecomment-2612309769)

/kind dashboard

- 2025-01-24T11:34:51Z · @k8s-ci-robot labels: added `area/dashboard`

### 2025-01-24T11:35:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3439#issuecomment-2612310777)

sorry, I think this is not directly related to dashboard
/kind-remove dashboard

### 2025-01-24T11:35:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3439#issuecomment-2612311473)

/remove-kind dashboard

- 2025-01-24T11:35:51Z · @k8s-ci-robot labels: removed `area/dashboard`

### 2025-02-09T22:17:23Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3439#issuecomment-2646625227)

> Yes, we definitely want the event, the only thing is that if we deactivate then we already have a mechanism to propagate the event to the Job object, so the solution will be shorter by reusing this path, and the information will be reflected both in event and status. wdyt [@tenzen-y](https://github.com/tenzen-y) ?

Deactivating the corresponding Workload sounds reasonable. 

Batch user PoV, if we do not deactivate the Workload, and it is never admitted, it's challenging to identify the reason why their Workload is never admitted.

Cluster Admin PoV, they do not want to handle the Workload with non-existence WoriloadPriorityClass as default Priority (1) since it potentially could break priority design in the cluster.

- 2025-05-10T22:58:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3439#issuecomment-2869188081)
- 2025-05-10T22:58:24Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-12T12:55:27Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3439#issuecomment-2872454578)

This looks like a still valid request.
/remove-lifecycle stale

- 2025-05-12T12:55:29Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-08-10T13:50:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3439#issuecomment-3172647241)
- 2025-08-10T13:50:48Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-08-11T08:41:34Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3439#issuecomment-3173781038)

/remove-lifecycle stale

- 2025-08-11T08:41:36Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-08-24T16:21:53Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3439#issuecomment-3218217547)

/help
/good-first-issue

- 2025-08-24T16:21:55Z · @k8s-ci-robot (bot): @kannon92: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any… · [link](https://github.com/kubernetes-sigs/kueue/issues/3439#issuecomment-3218217558)
- 2025-08-24T16:21:56Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`

### 2025-08-26T11:14:26Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3439#issuecomment-3223730482)

I'm not sure if this is a good first issue since the contributor must implement the Workload deactivation mechanism.

### 2025-08-27T08:10:43Z · @j4ckstraw commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3439#issuecomment-3227227861)

I'd like to do some work.

### 2025-08-27T14:53:33Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3439#issuecomment-3228542232)

> I'd like to do some work.

@j4ckstraw Thank you for your interest in this issue. Feel free to take this one with `/assign` comment.

### 2025-08-28T01:26:01Z · @j4ckstraw commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3439#issuecomment-3230890795)

/assign

- 2025-08-28T01:26:03Z · @k8s-ci-robot assigned @j4ckstraw
- 2025-08-28T13:16:55Z · @j4ckstraw referenced in PR [#6688](https://github.com/kubernetes-sigs/kueue/pull/6688)
- 2026-07-30T02:31:56Z · @thc1006 referenced in PR [#13645](https://github.com/kubernetes-sigs/kueue/pull/13645)
- 2026-08-03T19:23:18Z · @kubernetes-prow closed this (completed)

### 2026-08-03T20:12:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3439#issuecomment-5171207708)

/reopen
https://github.com/kubernetes-sigs/kueue/pull/13645 didn't intend to close the issue

- 2026-08-03T20:12:01Z · @mimowo reopened this
- 2026-08-03T22:19:03Z · @thc1006 referenced in PR [#13775](https://github.com/kubernetes-sigs/kueue/pull/13775)

### 2026-08-04T01:14:38Z · @thc1006 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3439#issuecomment-5173461982)

Two PRs point at this issue now, so a short map in case it saves anyone time.

#6688 is @j4ckstraw's original and covers the event together with admission-time rejection. #13775 is the event-only split @mbobrovskyi asked for, written against current `main`, with unit and integration coverage.

Neither proposes anything new here. @mimowo landed on wanting the event in this thread back in 2024, and @akram's point that admission cannot protect against a `WorkloadPriorityClass` being deleted afterwards is why it reports rather than rejects.

@j4ckstraw, I have not asked for the assignment and am not asking now. If you would rather carry the event part yourself, say so and I will close mine.

Written with AI assistance.

- 2026-08-10T14:56:08Z · @tenzen-y referenced in PR [#14125](https://github.com/kubernetes-sigs/kueue/pull/14125)

### 2026-08-12T09:37:39Z · @wryyyds7 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3439#issuecomment-5264981688)

I'm working on this. The plan is to emit a Warning Event on the Job object when the referenced WorkloadPriorityClass is not found, so users can diagnose the issue via `kubectl get events` without needing access to controller logs.

The change targets two call sites in `pkg/controller/jobframework/reconciler.go` where `prepareWorkload` returns a NotFound error: `handleJobWithNoWorkload` (workload creation) and `updateWorkloadToMatchJob` (workload update). Both will now emit a `PriorityClassNotFound` Warning Event before returning the error.

- 2026-08-12T09:37:53Z · @wryyyds7 referenced in PR [#14288](https://github.com/kubernetes-sigs/kueue/pull/14288)
- 2026-08-19T22:33:10Z · @kubernetes-prow closed this (completed)
- 2026-09-04T07:39:45Z · @thc1006 referenced in issue [#15171](https://github.com/kubernetes-sigs/kueue/issues/15171)
- 2026-11-28T20:27:28Z · @YevheniiOrlovEngineering referenced in issue [#19946](https://github.com/kubernetes-sigs/kueue/issues/19946)
