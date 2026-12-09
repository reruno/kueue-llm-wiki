---
kind: issue
number: 6184
title: "FlavorFungability: replace FlavorFungibilityImplicitPreferenceDefault feature gate with API"
url: "https://github.com/kubernetes-sigs/kueue/issues/6184"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-07-25T13:06:31Z
updated: 2025-11-14T16:02:42Z
closed: 2025-11-14T16:02:41Z
labels: ["kind/feature"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["mimowo", "vladikkuzn"]
mentioned: ["gabesaba", "pajakd", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #6184: FlavorFungability: replace FlavorFungibilityImplicitPreferenceDefault feature gate with API

## Description

**What would you like to be added**:

An API which will allow to users to determine flavor preference in case the set of identified candidate flavors has either Borrowing, Preemption, and potentially BorrowAndPreempt flavors.

consider 
```yaml
whenCanBorrow: TryNextFlavor
whenCanPreempt: TryNextFlavor
```
may return multiple flavors like: (Borrow, Fit), (BorrowAndPreempt), (Preempt).

Current algorithm, without the feature gate returns Borrow.

However, this is problematic to some users, because borrowing workloads are likely preemption targets by reclaiming workloads, just a couple minutes later. So, some users prefer to proactively preemption rather than borrow to be preempted soon after. This is common pattern when FairSharing is enabled, but not only then.

**Why is this needed**:

The feature gate cannot be graduated to GA, because it changes the behavior which can be breaking to some users. So, we need to provide API which supports both preferring Borrowing, or Preemption.

Some API ideas were discussed in the KEP PR, but it was too close to release to choose wisely: https://github.com/kubernetes-sigs/kueue/pull/6133

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-07-25T13:06:32Z · @mimowo labels: added `kind/feature`

### 2025-07-25T13:07:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6184#issuecomment-3117743467)

cc @tenzen-y @pajakd @gabesaba

- 2025-08-08T07:24:32Z · @mimowo referenced in issue [#6498](https://github.com/kubernetes-sigs/kueue/issues/6498)
- 2025-10-13T12:34:52Z · @mimowo referenced in issue [#7245](https://github.com/kubernetes-sigs/kueue/issues/7245)

### 2025-10-17T19:17:36Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6184#issuecomment-3416793958)

/assign

- 2025-10-17T19:17:39Z · @k8s-ci-robot assigned @vladikkuzn
- 2025-10-17T19:23:50Z · @vladikkuzn referenced in PR [#7316](https://github.com/kubernetes-sigs/kueue/pull/7316)
- 2025-10-17T19:25:13Z · @vladikkuzn referenced in PR [#7317](https://github.com/kubernetes-sigs/kueue/pull/7317)

### 2025-11-14T16:02:36Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6184#issuecomment-3533453139)

/close

- 2025-11-14T16:02:41Z · @k8s-ci-robot (bot): @vladikkuzn: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6184#issuecomment-3533453707)
- 2025-11-14T16:02:41Z · @k8s-ci-robot closed this (completed)
