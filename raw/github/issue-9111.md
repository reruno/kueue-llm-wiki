---
kind: issue
number: 9111
title: "Parallel make verify produces interleaved/messy output, making failed target errors hard to find"
url: "https://github.com/kubernetes-sigs/kueue/issues/9111"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2026-02-11T09:52:06Z
updated: 2026-02-12T04:30:01Z
closed: 2026-02-12T04:30:01Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["ikchifo"]
participants: ["ikchifo", "mbobrovskyi"]
mentioned: ["vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9131]
reactions: 0
comments: 2
---

# Issue #9111: Parallel make verify produces interleaved/messy output, making failed target errors hard to find

## Description

**What would you like to be cleaned**:

After we introduce parallel `verify`, the output from multiple targets becomes interleaved.
If some targets fail, the error messages are scattered throughout the log and mixed with output from other targets (still running or successful). This makes it very difficult to locate and read the actual errors.

Here is a real-world example from a recent Prow job where the problem is visible:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/9095/pull-kueue-verify-main/2021228992547262464

**Why is this needed**:

Easier debugging of failures during parallel verify runs.

## Timeline

- 2026-02-11T09:52:07Z · @mbobrovskyi labels: added `kind/cleanup`

### 2026-02-11T09:52:14Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9111#issuecomment-3883369418)

/cc @vladikkuzn

### 2026-02-11T15:58:30Z · @ikchifo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9111#issuecomment-3885367697)

/assign

- 2026-02-11T15:58:35Z · @k8s-ci-robot assigned @ikchifo
- 2026-02-11T16:22:50Z · @ikchifo referenced in PR [#9131](https://github.com/kubernetes-sigs/kueue/pull/9131)
- 2026-02-12T04:30:01Z · @k8s-ci-robot closed this (completed)
