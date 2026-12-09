---
kind: issue
number: 7437
title: "v1beta2: drop types related to QueueVisibility, eg ClusterQueuePendingWorkloadsStatus"
url: "https://github.com/kubernetes-sigs/kueue/issues/7437"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-30T08:32:08Z
updated: 2025-10-31T12:22:14Z
closed: 2025-10-31T12:22:14Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [7447]
reactions: 0
comments: 1
---

# Issue #7437: v1beta2: drop types related to QueueVisibility, eg ClusterQueuePendingWorkloadsStatus

## Description

**What would you like to be cleaned**:

Follow up to https://github.com/kubernetes-sigs/kueue/pull/7319#issuecomment-3466643486

Part of https://github.com/kubernetes-sigs/kueue/issues/7113

**Why is this needed**:

To make sure we don't leave dangling APIs in v1beta2

## Timeline

- 2025-10-30T08:32:10Z · @mimowo labels: added `kind/cleanup`
- 2025-10-30T08:32:25Z · @mimowo referenced in PR [#7319](https://github.com/kubernetes-sigs/kueue/pull/7319)
- 2025-10-30T08:32:34Z · @mimowo referenced in issue [#7113](https://github.com/kubernetes-sigs/kueue/issues/7113)

### 2025-10-30T12:15:24Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7437#issuecomment-3467707447)

/assign

- 2025-10-30T12:15:26Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-10-30T12:42:39Z · @mbobrovskyi referenced in PR [#7447](https://github.com/kubernetes-sigs/kueue/pull/7447)
- 2025-10-31T12:22:14Z · @k8s-ci-robot closed this (completed)
