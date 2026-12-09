---
kind: issue
number: 936
title: "Use released version of jobset"
url: "https://github.com/kubernetes-sigs/kueue/issues/936"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-06-30T13:22:36Z
updated: 2023-07-04T12:33:06Z
closed: 2023-07-04T12:33:06Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [939]
reactions: 0
comments: 1
---

# Issue #936: Use released version of jobset

## Description

**What would you like to be cleaned**:

Update go.mod to use the released version of jobset https://github.com/kubernetes-sigs/jobset/releases/tag/v0.2.0

**Why is this needed**:

It's not safe to pin to a commit

## Timeline

- 2023-06-30T13:22:36Z · @alculquicondor labels: added `kind/cleanup`

### 2023-06-30T13:22:44Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/936#issuecomment-1614646597)

/assign @trasc

- 2023-06-30T13:22:45Z · @k8s-ci-robot assigned @trasc
- 2023-07-03T06:58:40Z · @trasc referenced in PR [#939](https://github.com/kubernetes-sigs/kueue/pull/939)
- 2023-07-04T12:33:06Z · @k8s-ci-robot closed this (completed)
