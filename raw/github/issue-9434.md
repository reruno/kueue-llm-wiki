---
kind: issue
number: 9434
title: "kueueviz: Add ability to edit workload priority from the dashboard"
url: "https://github.com/kubernetes-sigs/kueue/issues/9434"
state: closed
state_reason: not_planned
author: "david-gang"
author_association: CONTRIBUTOR
created: 2026-02-23T18:28:09Z
updated: 2026-07-23T20:04:15Z
closed: 2026-07-23T20:04:14Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["david-gang"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #9434: kueueviz: Add ability to edit workload priority from the dashboard

## Description

**What would you like to be added**:

The ability to edit workload priority from the kueueviz dashboard.

Kueueviz is currently read-only. Researchers and platform teams working with ML/HPC
workloads often need to reprioritize jobs at runtime — for example, bumping a pending
workload to get it admitted sooner, or lowering the priority of a running workload to
allow preemption by a more urgent job.

The Workload API already supports runtime priority changes, but the behavior differs
across the workload lifecycle, and there are some subtleties I'd like the maintainers'
input on.

#### Background: Two lifecycle phases

**Phase 1 — Before admission (pending workloads)**

While a workload is pending (no `QuotaReserved` condition), both fields are mutable:
- `spec.priorityClassRef` — the reference to a PriorityClass or WorkloadPriorityClass
- `spec.priority` — the numeric priority value

Changing either affects the workload's position in the scheduling queue.

**Phase 2 — After admission (admitted/running workloads)**

Once quota is reserved, `spec.priorityClassRef` becomes immutable (enforced by CEL
validation on the CRD). However, `spec.priority` (the numeric value) remains always
mutable. The scheduler reads it live at each cycle, so changes affect preemption
decisions immediately.

#### Open question: WorkloadPriorityClass override

The `WorkloadPriorityClassReconciler` watches for changes to `WorkloadPriorityClass`
objects and syncs the class's `.value` into `spec.priority` for all referencing workloads
(see `pkg/controller/core/workloadpriorityclass_controller.go:96-106`).

This means that if a user manually patches `spec.priority` on a workload that references
a `WorkloadPriorityClass`, the controller will eventually overwrite it back to the class's
value on the next reconcile.

This raises some design questions I'd appreciate guidance on:

1. **Should the UI only allow editing `spec.priority` for workloads with no
   `priorityClassRef`?** This is safe since nothing will override the value, but limits
   the feature's usefulness.

2. **Should the UI instead offer a `priorityClassRef` selector (dropdown) for pending
   workloads?** This would let users switch to a higher/lower priority class. It wouldn't
   work for admitted workloads since the ref is immutable after quota reservation.

3. **Should the UI allow editing the `WorkloadPriorityClass` value itself?** This is
   simple but affects *all* workloads using that class, not just one — which may or may
   not be the desired behavior.

4. **Is there a preferred pattern for per-workload priority overrides that coexist with
   a `WorkloadPriorityClass`?** For example, should the reconciler be made aware of
   manual overrides, or is this intentionally not supported?

#### Proposed scope (pending feedback)

Regardless of the approach chosen for the above, the implementation would involve:
- A new `PATCH` endpoint in the kueueviz backend (first mutation endpoint)
- An inline-edit UI control on the WorkloadDetail page
- Toast notifications for success/error feedback
- The existing 5-second WebSocket polling handles refreshing the updated value

Happy to contribute the implementation once we align on the right UX.

**Why is this needed**:

- Researchers running ML/HPC workloads need a way to dynamically reprioritize jobs
  without using kubectl
- Priority changes affect both queue ordering (pending) and preemption eligibility
  (admitted), making this a high-impact workflow
- Kueueviz already displays priority info but offers no way to act on it

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

Note: No Kueue CRD changes are needed. "API change" here would only be a new kueueviz
REST endpoint. The design decisions above should be resolved before implementation.

## Timeline

- 2026-02-23T18:28:11Z · @david-gang labels: added `kind/feature`
- 2026-05-24T19:11:43Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9434#issuecomment-4529707418)
- 2026-05-24T19:11:46Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-06-23T19:40:15Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/9434#issuecomment-4782819669)
- 2026-06-23T19:40:18Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-07-23T20:04:09Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/9434#issuecomment-5062823850)
- 2026-07-23T20:04:14Z · @kubernetes-prow closed this (not_planned)
- 2026-07-23T20:04:15Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/9434#issuecomment-5062825111)
