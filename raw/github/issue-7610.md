---
kind: issue
number: 7610
title: "Automate default LocalQueue creation based on ClusterQueue namespaceSelector"
url: "https://github.com/kubernetes-sigs/kueue/issues/7610"
state: closed
state_reason: completed
author: "j-skiba"
author_association: MEMBER
created: 2025-11-12T10:33:47Z
updated: 2025-11-20T12:56:02Z
closed: 2025-11-20T12:56:02Z
labels: ["kind/feature"]
milestone: null
assignees: ["j-skiba"]
participants: ["Edwinhr716", "j-skiba", "kannon92"]
mentioned: ["ahg-g", "edwinhr716"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7611, 7655]
reactions: 0
comments: 3
---

# Issue #7610: Automate default LocalQueue creation based on ClusterQueue namespaceSelector

## Description

**What would you like to be added**:

This feature would automate the creation of a default `LocalQueue` within a namespace when that namespace is created or labeled to match a `ClusterQueue`'s `namespaceSelector`.

The proposal suggests making this an opt-in feature on the `ClusterQueue` spec, potentially through a new field like `autoLocalQueue`, which would specify the name for the default `LocalQueue` to be created.

**Why is this needed**:

Currently, even when a `ClusterQueue`'s `namespaceSelector` is configured to allow workloads from specific namespaces, an administrator must still manually create a `LocalQueue` in each of those namespaces. This enhancement would automate that manual step, simplifying the setup and management for administrators.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-11-12T10:33:48Z · @j-skiba labels: added `kind/feature`

### 2025-11-12T10:33:55Z · @j-skiba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7610#issuecomment-3521237867)

/assign

- 2025-11-12T10:33:57Z · @k8s-ci-robot assigned @j-skiba
- 2025-11-12T10:48:19Z · @j-skiba referenced in PR [#7611](https://github.com/kubernetes-sigs/kueue/pull/7611)

### 2025-11-12T16:40:31Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7610#issuecomment-3522857455)

@Edwinhr716 wdyt of this? Would this satisfy your use case for AutoKueue?

- 2025-11-12T16:41:26Z · @kannon92 referenced in issue [#7347](https://github.com/kubernetes-sigs/kueue/issues/7347)

### 2025-11-12T16:55:54Z · @Edwinhr716 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7610#issuecomment-3522942229)

Yes, this satisfies it. cc @ahg-g

- 2025-11-14T08:44:26Z · @j-skiba referenced in PR [#7655](https://github.com/kubernetes-sigs/kueue/pull/7655)
- 2025-11-17T11:02:16Z · @mimowo referenced in issue [#7245](https://github.com/kubernetes-sigs/kueue/issues/7245)
- 2025-11-20T12:56:02Z · @k8s-ci-robot closed this (completed)
- 2026-03-06T10:50:47Z · @j-skiba referenced in kubernetes/org issue [#6187](https://github.com/kubernetes/org/issues/6187)
- 2026-03-06T10:56:55Z · @j-skiba referenced in kubernetes/org issue [#6188](https://github.com/kubernetes/org/issues/6188)
