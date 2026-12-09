---
kind: issue
number: 7350
title: "[MultiKueue] Eviction initiated on manager doesn't work"
url: "https://github.com/kubernetes-sigs/kueue/issues/7350"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-10-23T07:18:44Z
updated: 2025-12-19T16:56:32Z
closed: 2025-12-19T16:56:32Z
labels: ["kind/bug", "priority/critical-urgent", "area/multikueue"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mimowo", "mszadkow", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8151, 9308]
reactions: 0
comments: 10
---

# Issue #7350: [MultiKueue] Eviction initiated on manager doesn't work

## Description

**What happened**:
I'm trying to create high priority job to preempt low priority job but it is not working as expect. The workload stuck on.

Status from high priority job:

```yaml
- lastTransitionTime: "2025-10-23T06:33:18Z"
   message: 'couldn''t assign flavors to pod set main: insufficient unused quota
    for memory in flavor default, 1953125Ki more needed. Pending the preemption
    of 1 workload(s)'
   observedGeneration: 1
   reason: Pending
   status: "False"
   type: QuotaReserved
```

Status from low priority job:

```yaml
conditions:
  - lastTransitionTime: "2025-10-23T06:33:17Z"
   message: Quota reserved in ClusterQueue q1
   observedGeneration: 1
   reason: QuotaReserved
   status: "True"
   type: QuotaReserved
  - lastTransitionTime: "2025-10-23T06:33:18Z"
   message: 'Preempted to accommodate a workload (UID: 9f542104-a9e2-4344-ad2e-9c136204da18,
    JobUID: a20d0a6a-64a3-46ce-9b95-8cfb3bf6e675) due to prioritization in the
    ClusterQueue'
   observedGeneration: 1
   reason: Preempted
   status: "True"
   type: Evicted
  - lastTransitionTime: "2025-10-23T06:33:18Z"
   message: The workload is admitted
   observedGeneration: 1
   reason: Admitted
   status: "True"
   type: Admitted
  - lastTransitionTime: "2025-10-23T06:33:18Z"
   message: 'Preempted to accommodate a workload (UID: 9f542104-a9e2-4344-ad2e-9c136204da18,
    JobUID: a20d0a6a-64a3-46ce-9b95-8cfb3bf6e675) due to prioritization in the
    ClusterQueue'
   reason: InClusterQueue
   status: "True"
   type: Preempted
```

Logs from the manager cluster occurring in a loop:

```
2025-10-23T07:13:10.668141483Z	DEBUG	events	recorder/recorder.go:104	couldn't assign flavors to pod set main: insufficient unused quota for memory in flavor default, 1953125Ki more needed. Pending the preemption of 1 workload(s)	{"type": "Warning", "object": {"kind":"Workload","namespace":"multikueue-vggw9","name":"job-job2-f620a","uid":"4cc488da-107c-4814-8248-b44ac9462816","apiVersion":"kueue.x-k8s.io/v1beta1","resourceVersion":"14153"}, "reason": "Pending"}
2025-10-23T07:13:10.76844517Z	LEVEL(-3)	scheduler	queue/manager.go:661	Obtained ClusterQueue heads	{"schedulingCycle": 12168, "count": 1}
2025-10-23T07:13:10.768592836Z	LEVEL(-3)	scheduler	scheduler/fair_sharing_iterator.go:69	Returning workload from ClusterQueue without Cohort	{"schedulingCycle": 12168, "clusterQueue": {"name":"q1"}, "workload": {"name":"job-job2-f620a","namespace":"multikueue-vggw9"}}
2025-10-23T07:13:10.768610128Z	LEVEL(-2)	scheduler	scheduler/scheduler.go:252	Attempting to schedule workload	{"schedulingCycle": 12168, "workload": {"name":"job-job2-f620a","namespace":"multikueue-vggw9"}, "clusterQueue": {"name":"q1"}}
2025-10-23T07:13:10.768633711Z	LEVEL(-3)	scheduler	preemption/preemption.go:190	Preemption ongoing	{"schedulingCycle": 12168, "workload": {"name":"job-job2-f620a","namespace":"multikueue-vggw9"}, "clusterQueue": {"name":"q1"}, "targetWorkload": {"name":"job-job1-6f320","namespace":"multikueue-vggw9"}, "preemptingWorkload": {"name":"job-job2-f620a","namespace":"multikueue-vggw9"}}
2025-10-23T07:13:10.768676628Z	LEVEL(-3)	scheduler	scheduler/logging.go:42	Workload evaluated for admission	{"schedulingCycle": 12168, "workload": {"name":"job-job2-f620a","namespace":"multikueue-vggw9"}, "clusterQueue": {"name":"q1"}, "status": "", "reason": "couldn't assign flavors to pod set main: insufficient unused quota for memory in flavor default, 1953125Ki more needed. Pending the preemption of 1 workload(s)"}
2025-10-23T07:13:10.768709211Z	LEVEL(-2)	scheduler	scheduler/scheduler.go:778	Workload re-queued	{"schedulingCycle": 12168, "workload": {"name":"job-job2-f620a","namespace":"multikueue-vggw9"}, "clusterQueue": {"name":"q1"}, "queue": {"name":"q1","namespace":"multikueue-vggw9"}, "requeueReason": "PendingPreemption", "added": true, "status": ""}
```

**What you expected to happen**:
The high priority job should be successfully admitted.

**How to reproduce it (as minimally and precisely as possible)**:
- Create low priority job
- Create high priority job

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-10-23T07:18:46Z · @mbobrovskyi labels: added `kind/bug`

### 2025-10-23T07:18:59Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7350#issuecomment-3435495726)

/cc @mszadkow

- 2025-10-29T15:19:41Z · @mimowo referenced in issue [#7429](https://github.com/kubernetes-sigs/kueue/issues/7429)

### 2025-10-29T15:20:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7350#issuecomment-3462191756)

This is prerequisite issue for https://github.com/kubernetes-sigs/kueue/issues/7429

### 2025-11-04T08:40:41Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7350#issuecomment-3484609021)

/assign

- 2025-11-04T08:40:42Z · @k8s-ci-robot assigned @mbobrovskyi

### 2025-11-04T11:22:55Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7350#issuecomment-3485464140)

We checked this together with @mszadkow and found the problem.

After eviction, we should stop the job (which works fine):
https://github.com/kubernetes-sigs/kueue/blob/7a8b75bc06450cc4e319280eb2091f95e84f2de5/pkg/controller/jobframework/reconciler.go#L540-L542

After that, if the job is not active and has a reservation, we should unset the quota reservation:
https://github.com/kubernetes-sigs/kueue/blob/7a8b75bc06450cc4e319280eb2091f95e84f2de5/pkg/controller/jobframework/reconciler.go#L543-L559

We get stuck here because the status:
https://github.com/kubernetes-sigs/kueue/blob/7a8b75bc06450cc4e319280eb2091f95e84f2de5/pkg/controller/jobs/job/job_controller.go#L157-L159

is never updated — we only run SyncJob if it is finished:
https://github.com/kubernetes-sigs/kueue/blob/7a8b75bc06450cc4e319280eb2091f95e84f2de5/pkg/controller/admissionchecks/multikueue/workload.go#L347-L357

and if it’s creation:
https://github.com/kubernetes-sigs/kueue/blob/7a8b75bc06450cc4e319280eb2091f95e84f2de5/pkg/controller/admissionchecks/multikueue/workload.go#L402-L421

I think this issue affects not only preemption but also other types of eviction.

- 2025-11-04T11:24:38Z · @mbobrovskyi closed this (completed)

### 2025-11-04T11:24:47Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7350#issuecomment-3485475824)

/reopen

Sorry, closed by mistake.

- 2025-11-04T11:24:52Z · @k8s-ci-robot reopened this
- 2025-11-04T11:24:53Z · @k8s-ci-robot (bot): @mbobrovskyi: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7350#issuecomment-3485476325)

### 2025-11-04T11:33:01Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7350#issuecomment-3485522450)

I think to fix this, we need to update the workload controller and all adapters — specifically, the SyncJob function in each of them. We should copy the job spec from the local job to the remote job in each change, and copy the remote job status back to the local one. In that case, it should work, and we’ll be able to update and know the Active() status in the local (manager) cluster.

@mimowo @tenzen-y WDYT?

- 2025-12-01T12:19:24Z · @mimowo referenced in issue [#8019](https://github.com/kubernetes-sigs/kueue/issues/8019)
- 2025-12-05T09:32:52Z · @mimowo referenced in issue [#8089](https://github.com/kubernetes-sigs/kueue/issues/8089)

### 2025-12-09T14:25:56Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7350#issuecomment-3632534319)

After investigating, I found that the problem is not only with preemption (as part of eviction) but with eviction itself. So I decided to rename the issue.

/retitle [MultiKueue] The eviction is not working

- 2025-12-09T14:25:58Z · @k8s-ci-robot changed the title from "[MultiKueue] The preemption is not working"
- 2025-12-09T16:10:26Z · @mbobrovskyi referenced in PR [#8151](https://github.com/kubernetes-sigs/kueue/pull/8151)
- 2025-12-10T08:44:01Z · @mimowo referenced in issue [#5979](https://github.com/kubernetes-sigs/kueue/issues/5979)

### 2025-12-17T13:16:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7350#issuecomment-3665314915)

/retitle [MultiKueue] Eviction initiated on manager doesn't work

- 2025-12-17T13:16:58Z · @k8s-ci-robot changed the title from "[MultiKueue] The eviction is not working"

### 2025-12-19T08:22:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7350#issuecomment-3674062590)

/area multikueue
/priority critical-urgent

- 2025-12-19T08:22:22Z · @k8s-ci-robot labels: added `area/multikueue`, `priority/critical-urgent`
- 2025-12-19T16:56:32Z · @k8s-ci-robot closed this (completed)
- 2026-02-17T09:24:48Z · @olekzabl referenced in PR [#9308](https://github.com/kubernetes-sigs/kueue/pull/9308)
- 2026-06-01T10:20:48Z · @olekzabl referenced in issue [#11375](https://github.com/kubernetes-sigs/kueue/issues/11375)
