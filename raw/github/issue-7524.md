---
kind: issue
number: 7524
title: "Add feature gate for reclaimable Pods feature"
url: "https://github.com/kubernetes-sigs/kueue/issues/7524"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-11-04T13:30:53Z
updated: 2025-11-05T08:40:55Z
closed: 2025-11-05T08:40:55Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["mimowo", "PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [7525]
reactions: 0
comments: 1
---

# Issue #7524: Add feature gate for reclaimable Pods feature

## Description

**What would you like to be added**:
Feature gate for reclaimable Pods feature

**Why is this needed**:
To disable the feature. We observed that it can lead to too aggressive preemption.

When part of the quota is released, the preemption is issued whereas if the quota was released entirely an incoming workload could fit in without preemption. The rest of the quota is released O(100ms) later  so the improvement is negligible.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-11-04T13:30:54Z · @PBundyra labels: added `kind/feature`
- 2025-11-04T13:34:06Z · @PBundyra referenced in PR [#7525](https://github.com/kubernetes-sigs/kueue/pull/7525)

### 2025-11-04T14:23:44Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7524#issuecomment-3486262011)

> The rest of the quota is released O(100ms) later so the improvement is negligible.

It is negligible on some environments, but might be important on others, especially using embarassingly parallel Jobs where different tasks complete independently at different times.

- 2025-11-05T08:40:55Z · @k8s-ci-robot closed this (completed)
