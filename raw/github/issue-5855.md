---
kind: issue
number: 5855
title: "[DOC] Add a doc to explain how to enable Kueue to manage RayService"
url: "https://github.com/kubernetes-sigs/kueue/issues/5855"
state: closed
state_reason: completed
author: weizhaowz
author_association: CONTRIBUTOR
created: 2025-07-02T21:00:15Z
updated: 2025-07-08T17:56:25Z
closed: 2025-07-08T17:56:25Z
labels: ["kind/documentation"]
milestone: null
assignees: []
participants: ["tenzen-y", "weizhaowz"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #5855: [DOC] Add a doc to explain how to enable Kueue to manage RayService

## Description

Kueue currently doesn't support RayService, and a [pr](https://github.com/kubernetes-sigs/kueue/pull/5664) tries to implement RayService controller, webhook and multikueue-adapter. However, this pr won't work as there is asynchronization between RayService's embedded RayCluster object and the RayCluster object created for the target RayService, and this issue cannot be fixed by Kueue or current RayService controller on KubeRay side. On the other hand, RayService's label is propagated to the RayCluster for it, so it's able to let Kueue manage a RayService through its RayCluster. Therefore, a doc is needed to explain the process.

## Timeline

- 2025-07-02T21:02:35Z · @weizhaowz referenced in PR [#5822](https://github.com/kubernetes-sigs/kueue/pull/5822)

### 2025-07-08T17:56:01Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5855#issuecomment-3049827101)

/kind documentation

- 2025-07-08T17:56:03Z · @k8s-ci-robot labels: added `kind/documentation`

### 2025-07-08T17:56:20Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5855#issuecomment-3049827865)

/close
as completed by #5822

- 2025-07-08T17:56:25Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5855#issuecomment-3049828083)
- 2025-07-08T17:56:25Z · @k8s-ci-robot closed this (completed)
