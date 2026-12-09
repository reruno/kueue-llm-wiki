---
kind: issue
number: 6359
title: "For eviction metrics use the single label value \"Deactivated\" along with the \"underlying_cause\""
url: "https://github.com/kubernetes-sigs/kueue/issues/6359"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-08-01T14:26:35Z
updated: 2025-08-27T10:24:09Z
closed: 2025-08-27T10:24:09Z
labels: ["kind/feature"]
milestone: null
assignees: ["mykysha"]
participants: ["mimowo", "mykysha", "tenzen-y"]
mentioned: ["tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6590, 6956]
reactions: 0
comments: 4
---

# Issue #6359: For eviction metrics use the single label value "Deactivated" along with the "underlying_cause"

## Description

**What would you like to be added**:

Currently the metrics for eviction have this pattern "DeactivatedDueToXYZ" in label value names. 

Instead, we could have the single "Deactivated" label value, and the XYZ cause can now be exposed in the underlyingCause.

**Why is this needed**:

The current approach introduces many metrics label values and is a bit hard to aggregate in grafana. We prefer a more structured approach.

See for more details  the [discussion](https://github.com/kubernetes-sigs/kueue/pull/6332/files#r2248078820)

## Timeline

- 2025-08-01T14:26:36Z · @mimowo labels: added `kind/feature`

### 2025-08-01T14:26:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6359#issuecomment-3144778205)

cc @tenzen-y

### 2025-08-04T10:28:19Z · @mykysha commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6359#issuecomment-3150034602)

/assign

- 2025-08-04T10:28:21Z · @k8s-ci-robot assigned @mykysha

### 2025-08-04T10:35:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6359#issuecomment-3150054218)

I think technically there are two options:
1. introduce a dedicated condition like "Deactivated" which would host the "undrelying_cause".
2. parse out the XYZ from the "DeactivatedDueToXYZ" reason under Evicted condition.

I'm leaning to (1.) as this is more "structured" approach. Similarly as we have "Preempted" or "PodsReady" conditions which host the underlying_cause for other scenarios.

Wdyt @tenzen-y ?

- 2025-08-15T08:29:59Z · @mykysha referenced in PR [#6590](https://github.com/kubernetes-sigs/kueue/pull/6590)

### 2025-08-21T18:21:16Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6359#issuecomment-3211642692)

> I think technically there are two options:
> 
> 1. introduce a dedicated condition like "Deactivated" which would host the "undrelying_cause".
> 2. parse out the XYZ from the "DeactivatedDueToXYZ" reason under Evicted condition.
> 
> I'm leaning to (1.) as this is more "structured" approach. Similarly as we have "Preempted" or "PodsReady" conditions which host the underlying_cause for other scenarios.
> 
> Wdyt [@tenzen-y](https://github.com/tenzen-y) ?

If we can introduce the `Deactivated` condition only to `schedulingStats.eviction`, we can take (1. Otherwise, we should take (2.

We should keep using "DeactivatedDueToXYZ" in status conditions so that we can avoid making the condition state machine more complex.
The `schedulingStats` is just recording for users, but we act based on any kind of status.conditions change.

- 2025-08-27T10:24:09Z · @k8s-ci-robot closed this (completed)
- 2025-09-23T09:59:34Z · @mykysha referenced in PR [#6956](https://github.com/kubernetes-sigs/kueue/pull/6956)
