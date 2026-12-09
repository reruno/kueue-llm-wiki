---
kind: issue
number: 5310
title: "Reconciliation logic should not happen in predicates"
url: "https://github.com/kubernetes-sigs/kueue/issues/5310"
state: closed
state_reason: not_planned
author: gabesaba
author_association: MEMBER
created: 2025-05-22T08:57:27Z
updated: 2026-07-06T16:26:03Z
closed: 2026-07-06T16:26:02Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["adoi", "gabesaba", "mimowo", "Singularity23x0", "tenzen-y"]
mentioned: ["gabesaba", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 21
---

# Issue #5310: Reconciliation logic should not happen in predicates

## Description

**What would you like to be cleaned**:
In some controllers such as [ClusterQueue](https://github.com/kubernetes-sigs/kueue/blob/2484ec74226aa47271e037d2457e8ad7045c8e02/pkg/controller/core/clusterqueue_controller.go#L319-L338) and Workload, we perform some reconcillation logic in the event filters. Compare this to [Cohort Controller](https://github.com/kubernetes-sigs/kueue/blob/2484ec74226aa47271e037d2457e8ad7045c8e02/pkg/controller/core/cohort_controller.go#L107-L127), where the event filter decides whether a reconciliation is needed

This is especially problematic when the logic may throw an error

**Why is this needed**:
Errors are being swallowed by filters, and not retried. If we had logic which may throw errors in the Reconciler, we could solve #5276 by having the TASCache throw an error

## Timeline

- 2025-05-22T08:57:28Z · @gabesaba labels: added `kind/cleanup`

### 2025-05-22T08:57:35Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5310#issuecomment-2900436780)

cc @mimowo

- 2025-05-22T13:07:57Z · @mimowo referenced in PR [#5276](https://github.com/kubernetes-sigs/kueue/pull/5276)

### 2025-05-30T13:43:43Z · @adoi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5310#issuecomment-2922440195)

@mimowo / @gabesaba  is this already under progress? I can take a look here if needed.

### 2025-05-30T13:46:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5310#issuecomment-2922447428)

No it is ready to be grabbed, but we are not yet fully committed to the final shape of the solution, so please share early PR and thoughts for early feedback.

### 2025-05-30T16:04:38Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5310#issuecomment-2922788820)

It looks like `filiter` indicates predicates.

/retitle Reconciliation logic should not happen in predicates

- 2025-05-30T16:04:40Z · @k8s-ci-robot changed the title from "Reconciliation logic should not happen in filters"

### 2025-05-30T16:06:45Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5310#issuecomment-2922793645)

@gabesaba @mimowo Do we look for ways to re-trigger reconciliation instead of just ignoring when predicates face any errors?

- 2025-07-17T20:00:59Z · @mimowo referenced in issue [#5041](https://github.com/kubernetes-sigs/kueue/issues/5041)
- 2025-08-28T17:02:29Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5310#issuecomment-3234269130)
- 2025-08-28T17:02:32Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-01T12:45:12Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5310#issuecomment-3242226967)

/remove-lifecycle stale

- 2025-09-01T12:45:15Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-09-16T08:22:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5310#issuecomment-3296533978)

Maybe it is important to decompose the problem. I would probably suggest focusing on this place specifically: https://github.com/kubernetes-sigs/kueue/blob/39ac24559f93bba69d6b74098dd04de3a336c4e6/pkg/controller/core/workload_controller.go#L625. 

I believe this is the source of issues on Kueue reboot, so this would not be just cleanup, but bugfix if proven.

- 2025-09-16T17:54:35Z · @mimowo referenced in PR [#5873](https://github.com/kubernetes-sigs/kueue/pull/5873)

### 2025-10-07T14:28:55Z · @Singularity23x0 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5310#issuecomment-3377170048)

/assign

- 2025-10-07T14:28:57Z · @k8s-ci-robot assigned @Singularity23x0

### 2025-10-09T09:32:43Z · @Singularity23x0 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5310#issuecomment-3384990570)

Core controllers (`pkg/controller/core/`) identified to have reconciliation logic embedded in predicates:

* `admissioncheck_controller.go`
* `clusterqueue_controller.go`
* `localqueue_controller.go`
* `resourceflavor_controller.go`
* `workload_controller.go`

### 2025-10-09T10:01:44Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5310#issuecomment-3385110509)

Let's focus on the workload_controller, I think this the most involving

### 2025-10-15T12:34:08Z · @Singularity23x0 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5310#issuecomment-3406186001)

Upon researching the contents of the controller, I can see that the reconciliation logic differs significantly depending on whether we create, update or delete - do we have a way to assume what is the case in the "Reconcile" method specifically? I know we don't get that information by design, so what are the condition describing what is happening to the workload that can help infer whether the workload is being created, updated or deleted?

### 2025-10-30T14:29:45Z · @Singularity23x0 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5310#issuecomment-3468318138)

> Maybe it is important to decompose the problem. I would probably suggest focusing on this place specifically:
> 
> [kueue/pkg/controller/core/workload_controller.go](https://github.com/kubernetes-sigs/kueue/blob/39ac24559f93bba69d6b74098dd04de3a336c4e6/pkg/controller/core/workload_controller.go#L625)
> 
> Line 625 in [39ac245](/kubernetes-sigs/kueue/commit/39ac24559f93bba69d6b74098dd04de3a336c4e6)
> 
>  log.V(2).Info("ignored an error for now", "error", err) 
> .
> I believe this is the source of issues on Kueue reboot, so this would not be just cleanup, but bugfix if proven.

Based on research done utilizing the #5276 test, the issue mentioned seems to occur for the same order of the "Create" predicate calls for the workloads (1 and 2) and the queues (local and cluster).

Running multiple iterations of the test without the step creating the 3rd, auxiliary workload (wl3), the test proved to be both successful and unsuccessful for the same event configurations:

* when the specific parts of the "Create" predicates for the inadmissible workload and local queue were run in the same order, in both cases the addition of the local queue (indicated by acquiring a lock on the queue manager) happening before the addition of the second workload (as indicated by it being granted the lock).
* with the cluster queue being recreated last,
* with the wl1 (the admitted workload) being recreated before the cluster queue, as such not performing any changes to the queues nor cache.

As such the bug seems to be more complex and the refactor is unlikely to be the only thing needed for the bug to be resolved.

### 2025-10-30T14:47:27Z · @Singularity23x0 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5310#issuecomment-3468402441)

One thing that seems to be consistent for each failing run is that upon the update of the admitted workload to the finished status, the cluster queue is consistently missing the inadmissible workload from its "inadmissibleWorkloads" list (see https://github.com/kubernetes-sigs/kueue/blob/94aa4c112962110377fb63f701bcbfd928b1ebe2/pkg/cache/queue/manager.go#L535 -> https://github.com/kubernetes-sigs/kueue/blob/94aa4c112962110377fb63f701bcbfd928b1ebe2/pkg/cache/queue/manager.go#L601)

- 2025-11-17T13:21:23Z · @Singularity23x0 referenced in PR [#7585](https://github.com/kubernetes-sigs/kueue/pull/7585)
- 2025-11-26T08:39:18Z · @mimowo referenced in PR [#7780](https://github.com/kubernetes-sigs/kueue/pull/7780)
- 2025-11-26T11:43:35Z · @Singularity23x0 referenced in issue [#6711](https://github.com/kubernetes-sigs/kueue/issues/6711)
- 2025-11-26T15:01:14Z · @Singularity23x0 referenced in PR [#7915](https://github.com/kubernetes-sigs/kueue/pull/7915)
- 2025-11-28T16:05:58Z · @Singularity23x0 referenced in PR [#8001](https://github.com/kubernetes-sigs/kueue/pull/8001)
- 2025-12-01T09:43:43Z · @Singularity23x0 referenced in PR [#8015](https://github.com/kubernetes-sigs/kueue/pull/8015)
- 2025-12-02T11:32:44Z · @Singularity23x0 referenced in PR [#8037](https://github.com/kubernetes-sigs/kueue/pull/8037)
- 2025-12-22T13:36:34Z · @Singularity23x0 referenced in PR [#8391](https://github.com/kubernetes-sigs/kueue/pull/8391)
- 2025-12-22T15:57:02Z · @Singularity23x0 referenced in PR [#8392](https://github.com/kubernetes-sigs/kueue/pull/8392)
- 2025-12-29T12:21:00Z · @Singularity23x0 referenced in PR [#8427](https://github.com/kubernetes-sigs/kueue/pull/8427)
- 2025-12-30T15:57:28Z · @Singularity23x0 referenced in PR [#8433](https://github.com/kubernetes-sigs/kueue/pull/8433)
- 2026-01-09T15:14:02Z · @mimowo referenced in issue [#8501](https://github.com/kubernetes-sigs/kueue/issues/8501)

### 2026-01-09T15:24:24Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5310#issuecomment-3729373683)

Once we move some predicate logics to the reconciler, which could occur, reconcile request requeuing in case of errors during reconciliations.

It will increase the number of processing reconciliations, increase the number of attempts to take the cache lock, and eventually might cause a deadlock for the cache Lock.
So, we might need to make our cache locks more fine-grained.

But, basically, I agree with this approach.

- 2026-01-12T12:51:14Z · @Singularity23x0 referenced in PR [#8540](https://github.com/kubernetes-sigs/kueue/pull/8540)
- 2026-01-15T10:23:00Z · @Singularity23x0 referenced in PR [#8604](https://github.com/kubernetes-sigs/kueue/pull/8604)
- 2026-01-15T11:27:28Z · @Singularity23x0 referenced in PR [#8608](https://github.com/kubernetes-sigs/kueue/pull/8608)
- 2026-01-19T10:16:02Z · @gabesaba referenced in PR [#8484](https://github.com/kubernetes-sigs/kueue/pull/8484)
- 2026-01-19T10:56:23Z · @Singularity23x0 referenced in PR [#8655](https://github.com/kubernetes-sigs/kueue/pull/8655)
- 2026-01-26T13:59:13Z · @Singularity23x0 referenced in issue [#8756](https://github.com/kubernetes-sigs/kueue/issues/8756)
- 2026-01-28T09:21:38Z · @gabesaba referenced in PR [#8839](https://github.com/kubernetes-sigs/kueue/pull/8839)
- 2026-01-29T15:24:07Z · @Singularity23x0 referenced in PR [#8872](https://github.com/kubernetes-sigs/kueue/pull/8872)
- 2026-02-03T09:12:29Z · @Singularity23x0 referenced in PR [#8959](https://github.com/kubernetes-sigs/kueue/pull/8959)
- 2026-02-05T15:28:54Z · @Singularity23x0 referenced in PR [#9010](https://github.com/kubernetes-sigs/kueue/pull/9010)
- 2026-02-06T13:48:30Z · @Singularity23x0 referenced in issue [#9030](https://github.com/kubernetes-sigs/kueue/issues/9030)

### 2026-02-06T14:03:41Z · @Singularity23x0 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5310#issuecomment-3860663163)

Status:
- Currently was able to move the logic form the Delete predicate of WorkloadController to the Reconcile.
- Doing a more widespread rework requires a comprehensive design of updating all of our core controllers with the following issue in mind:
   1. The logic in the Predicates and Event handlers behaves differently based on what event has occurred (including what exactly changed when an update was performed) - it is not possible to move the logic directly as is without losing the idempotency of the Reconcile.
   2. Kueue uses two separate sources of truth: the state of kubernetes objects and the data in the cache (queue cache and scheduler cache). Currently access to them is not synced and they are accessed in multiple places across Kueue.

An example of how issue (ii) could be problematic is when moving the Backoff handling form the Update predicate to the Reconciler, we allow for the following issue to occur:
1. We add wl with missing lq.
2. Reconciler marks wl as inadmissible.
3. lq becomes active -> we add the wl to the queue cache
4. Reconciler begins an update to the wl - it gets it in state Pending form the Client.
5. In the meantime scheduler schedules the wl. It updates the caches (moves wl form queue cache to scheduler cache) and sends the update to the Client.
6. Reconciler continues, overriding the caches: wl is Pending, so it adds it to the queue cache (where it is missing) and removes it from scheduler cache (where it was placed).
7. Scheduler begins another cycle, retrieving the wl again from the queue cache, and schedules it for a second time -> BUG

### 2026-02-06T14:03:58Z · @Singularity23x0 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5310#issuecomment-3860664471)

/unassign

- 2026-02-06T14:04:01Z · @k8s-ci-robot unassigned @Singularity23x0
- 2026-05-07T14:54:45Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5310#issuecomment-4398223869)
- 2026-05-07T14:54:49Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-06-06T15:47:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5310#issuecomment-4639519368)
- 2026-06-06T15:47:48Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-07-06T16:25:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5310#issuecomment-4895154988)
- 2026-07-06T16:26:02Z · @kubernetes-prow closed this (not_planned)
- 2026-07-06T16:26:03Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5310#issuecomment-4895156195)
- 2026-11-05T10:11:56Z · @mykysha referenced in PR [#18349](https://github.com/kubernetes-sigs/kueue/pull/18349)
