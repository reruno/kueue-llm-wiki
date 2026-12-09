---
kind: issue
number: 7850
title: "MultiKueue: add integration tests for using ClusterProfiles"
url: "https://github.com/kubernetes-sigs/kueue/issues/7850"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-24T13:56:54Z
updated: 2026-01-26T11:41:19Z
closed: 2026-01-26T11:41:19Z
labels: ["kind/feature", "priority/important-soon", "area/multikueue"]
milestone: null
assignees: ["mykysha"]
participants: ["mimowo", "mykysha", "tenzen-y"]
mentioned: ["hdp617", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8745]
reactions: 0
comments: 4
---

# Issue #7850: MultiKueue: add integration tests for using ClusterProfiles

## Description

Add integration tests for using ClusterProfiles. They don't need to be fully functional, but it is enough if we can show that the "MultiKueueCluster" instance is active / inactive depending on the state of the ClusterProfile.

## Timeline

### 2025-11-24T13:57:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7850#issuecomment-3570916499)

cc @mszadkow @hdp617

- 2025-11-24T13:58:45Z · @mimowo referenced in PR [#7843](https://github.com/kubernetes-sigs/kueue/pull/7843)

### 2025-11-25T12:46:15Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7850#issuecomment-3575480941)

/kind feature

- 2025-11-25T12:46:18Z · @k8s-ci-robot labels: added `kind/feature`
- 2025-11-27T09:50:05Z · @mimowo referenced in issue [#7943](https://github.com/kubernetes-sigs/kueue/issues/7943)
- 2025-11-27T09:50:32Z · @mimowo referenced in issue [#7942](https://github.com/kubernetes-sigs/kueue/issues/7942)

### 2025-12-02T09:44:20Z · @mykysha commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7850#issuecomment-3601133229)

/assign

- 2025-12-02T09:44:22Z · @k8s-ci-robot assigned @mykysha
- 2025-12-04T15:12:34Z · @mimowo referenced in PR [#8071](https://github.com/kubernetes-sigs/kueue/pull/8071)

### 2025-12-19T08:20:37Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7850#issuecomment-3674056943)

/area multikueue
/priority important-soon

- 2025-12-19T08:20:39Z · @k8s-ci-robot labels: added `area/multikueue`, `priority/important-soon`
- 2026-01-22T09:27:11Z · @mykysha referenced in PR [#8745](https://github.com/kubernetes-sigs/kueue/pull/8745)
- 2026-01-26T11:41:20Z · @k8s-ci-robot closed this (completed)
