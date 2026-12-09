---
kind: issue
number: 4548
title: "TAS: add unit tests for error branches in tas_flavor_assigner"
url: "https://github.com/kubernetes-sigs/kueue/issues/4548"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-03-11T07:35:08Z
updated: 2025-07-22T12:38:29Z
closed: 2025-07-22T12:38:29Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["Horiodino"]
participants: ["Horiodino", "mimowo", "tenzen-y"]
mentioned: ["pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6008]
reactions: 0
comments: 4
---

# Issue #4548: TAS: add unit tests for error branches in tas_flavor_assigner

## Description

**What would you like to be cleaned**:

cover the error branches in tas_flavor_assigner:

https://github.com/kubernetes-sigs/kueue/blob/6e8d4143e4969d424597d9a30c7672f6ea1210fc/pkg/scheduler/flavorassigner/tas_flavorassigner.go#L55-L57

https://github.com/kubernetes-sigs/kueue/blob/6e8d4143e4969d424597d9a30c7672f6ea1210fc/pkg/scheduler/flavorassigner/tas_flavorassigner.go#L65-L67

These could be new test cases for `WorkloadsTopologyRequests`. 

**Why is this needed**:

To cover the code with tests, this was suggested in comments  https://github.com/kubernetes-sigs/kueue/pull/4200#discussion_r1951691235 and https://github.com/kubernetes-sigs/kueue/pull/4200#discussion_r1952616625 .

## Timeline

- 2025-03-11T07:35:08Z · @mimowo labels: added `kind/cleanup`

### 2025-03-11T07:35:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4548#issuecomment-2712987566)

cc @tenzen-y @PBundyra

### 2025-04-11T16:48:49Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4548#issuecomment-2797469470)

/assign

- 2025-04-11T16:48:51Z · @k8s-ci-robot assigned @Horiodino
- 2025-07-10T17:45:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4548#issuecomment-3058370581)
- 2025-07-10T17:45:50Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-07-10T17:49:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4548#issuecomment-3058380173)

/remove-lifecycle stale

- 2025-07-10T17:49:46Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-07-17T17:09:36Z · @Horiodino referenced in PR [#6008](https://github.com/kubernetes-sigs/kueue/pull/6008)
- 2025-07-22T12:38:29Z · @k8s-ci-robot closed this (completed)
