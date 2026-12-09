---
kind: issue
number: 2667
title: "[Flaky test] The scalability test TestScalability/WorkloadClasses/large  flakes"
url: "https://github.com/kubernetes-sigs/kueue/issues/2667"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-07-22T14:23:04Z
updated: 2024-07-22T15:39:29Z
closed: 2024-07-22T15:39:29Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2670]
reactions: 1
comments: 2
---

# Issue #2667: [Flaky test] The scalability test TestScalability/WorkloadClasses/large  flakes

## Description

**What happened**:

The TestScalability/WorkloadClasses/large  failed on a non-related branch: https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2659/pull-kueue-test-scheduling-perf-main/1815372699975815168

**What you expected to happen**:

No random failures.

## Timeline

- 2024-07-22T14:23:04Z · @mimowo labels: added `kind/bug`

### 2024-07-22T14:23:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2667#issuecomment-2243091426)

/cc @trasc @mbobrovskyi

- 2024-07-22T15:20:59Z · @mbobrovskyi referenced in PR [#2670](https://github.com/kubernetes-sigs/kueue/pull/2670)

### 2024-07-22T15:21:28Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2667#issuecomment-2243224426)

/assign

- 2024-07-22T15:21:29Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-07-22T15:39:29Z · @k8s-ci-robot closed this (completed)
