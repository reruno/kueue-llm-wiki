---
kind: issue
number: 1098
title: "Release the lock as soon as possible when computing the snapashot for CQ visibility"
url: "https://github.com/kubernetes-sigs/kueue/issues/1098"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2023-09-08T08:00:30Z
updated: 2023-09-19T06:25:55Z
closed: 2023-09-19T06:25:55Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["mimowo", "stuton", "tenzen-y"]
mentioned: ["lowang-bh"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1124]
reactions: 0
comments: 2
---

# Issue #1098: Release the lock as soon as possible when computing the snapashot for CQ visibility

## Description

This is a follow up for review remark: https://github.com/kubernetes-sigs/kueue/pull/1069/files/3b1f7c19d16b67a267d30ba8945ae1a3bb2b501e#r1319099583

**What would you like to be cleaned**:

The sort operation can be done once the lock is released.

**Why is this needed**:

Improve performance of Kueue by reducing lock contention.

## Timeline

- 2023-09-08T08:00:30Z · @mimowo labels: added `kind/cleanup`
- 2023-09-08T08:01:54Z · @mimowo referenced in PR [#1069](https://github.com/kubernetes-sigs/kueue/pull/1069)
- 2023-09-15T10:52:24Z · @lowang-bh referenced in PR [#1124](https://github.com/kubernetes-sigs/kueue/pull/1124)
- 2023-09-18T11:44:43Z · @k8s-ci-robot assigned @stuton
- 2023-09-18T11:45:24Z · @stuton unassigned @stuton

### 2023-09-19T04:28:57Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1098#issuecomment-1724814725)

/assign @lowang-bh

- 2023-09-19T04:28:59Z · @k8s-ci-robot (bot): @tenzen-y: GitHub didn't allow me to assign the following users: lowang-bh. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have commented on… · [link](https://github.com/kubernetes-sigs/kueue/issues/1098#issuecomment-1724814741)
- 2023-09-19T06:25:56Z · @k8s-ci-robot closed this (completed)
