---
kind: issue
number: 1216
title: "Add integration test for resuming a partially completed job"
url: "https://github.com/kubernetes-sigs/kueue/issues/1216"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-10-17T13:23:23Z
updated: 2023-10-28T03:40:17Z
closed: 2023-10-28T03:40:17Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["stuton"]
participants: ["alculquicondor", "stuton"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1241]
reactions: 0
comments: 2
---

# Issue #1216: Add integration test for resuming a partially completed job

## Description

**What would you like to be cleaned**:

Add an integration test that:
1. Create a CQ with quota 3
2. Creates a workload A of size 3, which gets admitted.
2. Reclaim 1 from workload A
3. Create a workload B of size 3, with higher priority, which preempts workload A.
4. Reclaim 2 from workload B
5. Verify that workload A gets readmitted (only has 2 pods left, instead of 3).

This test can replace the existing tests `Should admit workloads when resources are dynamically reclaimed` and `Should admit workloads with 0 count for podSets due to reclaim` (in `test/integration/scheduler_test.go`), as it is more comprehensive.

**Why is this needed**:

To increase coverage of the dynamic reclaiming behavior

## Timeline

- 2023-10-17T13:23:23Z · @alculquicondor labels: added `kind/cleanup`

### 2023-10-17T13:24:15Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1216#issuecomment-1766413151)

I got this idea from #1215

### 2023-10-18T15:51:50Z · @stuton commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1216#issuecomment-1768779665)

/assign

- 2023-10-18T15:51:52Z · @k8s-ci-robot assigned @stuton
- 2023-10-23T10:18:21Z · @stuton referenced in PR [#1241](https://github.com/kubernetes-sigs/kueue/pull/1241)
- 2023-10-28T03:40:17Z · @k8s-ci-robot closed this (completed)
