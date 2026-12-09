---
kind: issue
number: 4173
title: "FairSharing Preemption Configuration"
url: "https://github.com/kubernetes-sigs/kueue/issues/4173"
state: closed
state_reason: not_planned
author: gabesaba
author_association: MEMBER
created: 2025-02-07T16:42:24Z
updated: 2026-06-07T05:49:52Z
closed: 2026-06-07T05:49:51Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["gabesaba", "mimowo", "tenzen-y"]
mentioned: ["gabesaba"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 16
---

# Issue #4173: FairSharing Preemption Configuration

## Description

**What would you like to be added**:
The semantics of ClusterQueue.preemption are underspecified and potentially misleading for FairSharing. As of `v0.10.1`, we are using `borrowWithinCohort` in a counter-intuitive way: rather than it limiting preemptions to a certain threshold, it guarantees that workloads below that threshold are always preempted while ignoring the fair sharing value. See https://github.com/kubernetes-sigs/kueue/pull/4165

Updating how FairSharing uses `borrowWithinCohort` to limit preemptions to a threshold results in additional complexity (see https://github.com/kubernetes-sigs/kueue/pull/4165#issuecomment-2642662029), and confusing semantics compared to Classical Preemption. While enabling `borrowWithinCohort` (versus only `reclaimWithinCohort`) in Classical Preemption results in more targets, this proposal would result in fewer targets in FairSharing.

I propose the following changes:

1) `preemption.borrowWithinCohort` is made incompatible with FairSharing. As currently stated in the documentation, only `preemption.reclaimWithinCohort` and `preemption.withinClusterQueue` are compatible with `FairSharing`.
2) `preemption.reclaimWithinCohort` and `preemption.withinClusterQueue` are extended to have a threshold priority, similarly to `preemption.borrowWithinCohort`
3) FairSharing, in addition to Classical Preemption, will respect these new thresholds. This allows FairSharing users to limit preemption of important workloads with priorities above some threshold.

**Why is this needed**:
Make configuration more user friendly, and more powerful for FairSharing.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-02-07T16:42:24Z · @gabesaba labels: added `kind/feature`
- 2025-02-07T16:51:53Z · @gabesaba referenced in PR [#4165](https://github.com/kubernetes-sigs/kueue/pull/4165)

### 2025-02-10T10:31:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4173#issuecomment-2647574970)

+1, the issue with extending `reclaimWithinCohort` is that it is a string field so it would be a breaking change to make it a struct. We could introduce something like `reclaimWithinCohortConfig`, and re-design the API when upgrading to v1beta2.

### 2025-02-10T10:53:39Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4173#issuecomment-2647627570)

Basically, lgtm
In that case, what is the value of the `preemption.borrowWithinCohort`? IIUC, fairSharing completely covers and overlaps the `preemption.borrowWithinCohort` feature. So, we might be able to deprecate `preemption.borrowWithinCohort` then remove it in the v1beta2.

### 2025-02-10T11:07:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4173#issuecomment-2647660586)

I'm happy to consider dropping `preemption.borrowWithinCohort` (and I'm pretty sure @gabesaba would be happy to do so :)), but consider what we do with users who are already using it without fair sharing.

One potential obstacle is that fair sharing is global while `preemption.borrowWithinCohort` is per CQ. Maybe we could make fair sharing cohort-scoped, then I think this one goes away.

- 2025-05-11T12:06:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4173#issuecomment-2869814933)
- 2025-05-11T12:06:23Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-12T12:50:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4173#issuecomment-2872438956)

/remove-lifecycle stale

We are still discussing for this one.

- 2025-05-12T12:50:23Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-08-10T12:50:45Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4173#issuecomment-3172608689)
- 2025-08-10T12:50:47Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-09-09T12:55:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4173#issuecomment-3270621725)
- 2025-09-09T12:55:55Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-09-09T12:57:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4173#issuecomment-3270627172)

/remove-lifecycle stale

### 2025-09-09T12:57:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4173#issuecomment-3270627567)

/remove-lifecycle rotten

- 2025-09-09T12:57:36Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2025-12-08T12:59:32Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4173#issuecomment-3626843473)
- 2025-12-08T12:59:35Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-07T13:50:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4173#issuecomment-3718987951)
- 2026-01-07T13:50:04Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-01-08T03:48:12Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4173#issuecomment-3721757905)

/remove-lifecycle rotten

- 2026-01-08T03:48:14Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-04-08T03:58:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4173#issuecomment-4203714796)
- 2026-04-08T03:58:24Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-05-08T04:55:42Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4173#issuecomment-4403459373)
- 2026-05-08T04:55:44Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-06-07T05:49:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4173#issuecomment-4641576901)
- 2026-06-07T05:49:51Z · @k8s-ci-robot closed this (not_planned)
- 2026-06-07T05:49:52Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4173#issuecomment-4641577060)
