---
kind: issue
number: 5463
title: "[TAS] Support preemption when searching for node replacement"
url: "https://github.com/kubernetes-sigs/kueue/issues/5463"
state: closed
state_reason: not_planned
author: "PBundyra"
author_association: MEMBER
created: 2025-06-03T09:50:22Z
updated: 2026-04-30T11:09:42Z
closed: 2026-04-30T11:09:41Z
labels: ["kind/bug", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mimowo", "PBundyra"]
mentioned: ["pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 10
---

# Issue #5463: [TAS] Support preemption when searching for node replacement

## Description

**What would you like to be added**:
Remove ifs that have been added during #5287 to prevent preemption when searching for node replacement:

- https://github.com/kubernetes-sigs/kueue/pull/5287/files#diff-0870ec2c0ea330a7d087a6ef599905bf9b7164a0dd889d1b00ba17c31a1bfd05R482-R484

- https://github.com/kubernetes-sigs/kueue/pull/5287/files#diff-fb3d6b36d3cd727e1dd2353fb86c0aee0bfaae1c900e0f005ab913620021d551L492-R492

Populate information about nodeToReplace to function
https://github.com/kubernetes-sigs/kueue/pull/5287/files#diff-cd44f6e671ae7fdc7882224c13986f4b1b98e1ea45f65bdbcc9ae185d8e91496R490

Heavily test the changes with unit and integration tests 

**Why is this needed**:
For the feature completeness 

**Completion requirements**:
Relatively few coding changes
Lots of tests

No new API is needed

## Timeline

- 2025-06-03T09:50:24Z · @PBundyra labels: added `kind/feature`

### 2025-06-03T09:53:12Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5463#issuecomment-2934432782)

@PBundyra 
can you fill in `Why is this needed:`. 

Also, is this something we should consider feature or a bug? If feature, should it have API?

### 2025-06-03T09:56:09Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5463#issuecomment-2934442570)

/remove-kind feature
/kind bug

- 2025-06-03T09:56:12Z · @k8s-ci-robot labels: added `kind/bug`; removed `kind/feature`
- 2025-09-01T10:39:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5463#issuecomment-3241866941)
- 2025-09-01T10:39:36Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-01T11:00:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5463#issuecomment-3241933756)

/remove-lifecycle stale

- 2025-09-01T11:00:28Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-11-30T11:40:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5463#issuecomment-3592480438)
- 2025-11-30T11:40:26Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-12-01T09:35:34Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5463#issuecomment-3595515477)

/remove-lifecycle stale

- 2025-12-01T09:35:36Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-03-01T09:46:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5463#issuecomment-3979594754)
- 2026-03-01T09:46:42Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-03-31T10:19:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5463#issuecomment-4161533076)
- 2026-03-31T10:19:58Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-04-30T11:09:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5463#issuecomment-4351938724)
- 2026-04-30T11:09:41Z · @k8s-ci-robot closed this (not_planned)
- 2026-04-30T11:09:42Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5463#issuecomment-4351939368)
- 2026-07-02T09:53:40Z · @j-skiba referenced in issue [#12701](https://github.com/kubernetes-sigs/kueue/issues/12701)
