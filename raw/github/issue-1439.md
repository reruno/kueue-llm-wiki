---
kind: issue
number: 1439
title: "ClusterQueue namespace selector docs is not clear"
url: "https://github.com/kubernetes-sigs/kueue/issues/1439"
state: closed
state_reason: completed
author: moficodes
author_association: MEMBER
created: 2023-12-11T22:35:34Z
updated: 2024-05-07T01:42:06Z
closed: 2024-05-07T01:42:06Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["alizaidis", "moficodes", "tenzen-y"]
mentioned: ["alizaidis"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1442]
reactions: 0
comments: 3
---

# Issue #1439: ClusterQueue namespace selector docs is not clear

## Description

**What would you like to be added**:

Example / Clarification on how to select on specific namespace either using `matchLabel` or `matchExpressions` for `ClusterQueue`.

**Why is this needed**:

From the docs its not clear how users can target a specific namespace in clusterqueue.

**Completion requirements**:

Examples of targeting a specific namespace or a list of namespace in the clusterqueue docs.

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

@alizaidis

## Timeline

- 2023-12-11T22:35:34Z · @moficodes labels: added `kind/feature`

### 2023-12-11T22:38:15Z · @alizaidis commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1439#issuecomment-1851004473)

Example for matchLabels:

```
namespaceSelector:
    matchLabels:
      kubernetes.io/metadata.name: team-a
```

Example for matchExpressions:

```
matchExpressions:
    - key: kubernetes.io/metadata.name
      operator: In
      values:
      - team-a
      - team-b
      - team-c
```

- 2023-12-11T23:07:56Z · @alizaidis referenced in PR [#1441](https://github.com/kubernetes-sigs/kueue/pull/1441)
- 2023-12-12T01:33:36Z · @alizaidis referenced in PR [#1442](https://github.com/kubernetes-sigs/kueue/pull/1442)
- 2024-03-10T23:10:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1439#issuecomment-1987397515)
- 2024-03-10T23:10:59Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-03-10T23:12:34Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1439#issuecomment-1987398027)

/remove-lifecycle stale

- 2024-03-10T23:12:36Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-05-07T01:42:06Z · @k8s-ci-robot closed this (completed)
