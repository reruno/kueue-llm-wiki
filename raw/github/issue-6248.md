---
kind: issue
number: 6248
title: "AFS: add unit tests for scheduling logic with AFS"
url: "https://github.com/kubernetes-sigs/kueue/issues/6248"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-07-29T13:22:59Z
updated: 2025-08-12T07:43:08Z
closed: 2025-08-12T07:43:08Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mimowo"]
mentioned: ["irvingmg", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6436]
reactions: 0
comments: 2
---

# Issue #6248: AFS: add unit tests for scheduling logic with AFS

## Description

**What would you like to be cleaned**:

Add unit tests for scheduling with AFS which includes entry penalties.

It could be a new test function like "TestScheduleForAFS", by analogy to "TestScheduleForTAS", because the main "TestSchedule" is already enormous. 

**Why is this needed**:

They were not added in the main PR: https://github.com/kubernetes-sigs/kueue/pull/6189

Unit tests are very useful for the ease of debugging. Unit tests are also much faster to run than integration tests, which already take 20min, so they allow to cover many corner cases almost cost free.

## Timeline

- 2025-07-29T13:23:00Z · @mimowo labels: added `kind/cleanup`

### 2025-07-29T13:23:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6248#issuecomment-3132528420)

cc @PBundyra @IrvingMg

### 2025-07-29T13:29:12Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6248#issuecomment-3132552624)

/assign

- 2025-07-29T13:29:15Z · @k8s-ci-robot assigned @IrvingMg
- 2025-08-04T13:52:28Z · @IrvingMg referenced in PR [#6436](https://github.com/kubernetes-sigs/kueue/pull/6436)
- 2025-08-12T07:43:08Z · @k8s-ci-robot closed this (completed)
