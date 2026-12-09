---
kind: issue
number: 8303
title: "MultiKueue: prevent starting preemptions in multiple worker clusters"
url: "https://github.com/kubernetes-sigs/kueue/issues/8303"
state: closed
state_reason: completed
author: mwielgus
author_association: MEMBER
created: 2025-12-17T14:03:19Z
updated: 2026-03-17T15:31:46Z
closed: 2026-03-17T15:31:46Z
labels: ["kind/feature", "priority/important-soon", "area/multikueue"]
milestone: null
assignees: ["kshalot"]
participants: ["kshalot", "mimowo", "mwielgus"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [9721]
reactions: 0
comments: 2
---

# Issue #8303: MultiKueue: prevent starting preemptions in multiple worker clusters

## Description

**What would you like to be added**:

A mechanism that prevents starting preemptions for the same workload in multiple clusters in the same time. 

**Why is this needed**:

A submission of a big, high-priority workload may trigger cluster-wide preemptions in multiple clusters. All but one will be disrupting other workloads for nothing.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change (maybe)
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-12-17T14:03:21Z · @mwielgus labels: added `kind/feature`

### 2025-12-19T08:18:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8303#issuecomment-3674051801)

/area multikueue
/priority important-soon

- 2025-12-19T08:18:55Z · @k8s-ci-robot labels: added `area/multikueue`, `priority/important-soon`

### 2026-01-09T10:22:00Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8303#issuecomment-3728293527)

/assign

- 2026-01-09T10:22:03Z · @k8s-ci-robot assigned @kshalot
- 2026-01-27T15:56:48Z · @mimowo referenced in issue [#8829](https://github.com/kubernetes-sigs/kueue/issues/8829)
- 2026-01-29T11:02:40Z · @kshalot referenced in PR [#8844](https://github.com/kubernetes-sigs/kueue/pull/8844)
- 2026-02-04T14:26:36Z · @kshalot referenced in PR [#8985](https://github.com/kubernetes-sigs/kueue/pull/8985)
- 2026-03-06T17:23:44Z · @kshalot referenced in PR [#9721](https://github.com/kubernetes-sigs/kueue/pull/9721)
- 2026-03-17T15:31:46Z · @k8s-ci-robot closed this (completed)
- 2026-11-01T22:45:28Z · @prash2512 referenced in issue [#17701](https://github.com/kubernetes-sigs/kueue/issues/17701)
