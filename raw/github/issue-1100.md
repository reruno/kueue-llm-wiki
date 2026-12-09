---
kind: issue
number: 1100
title: "Do not export `DefaultOptions` is not needed"
url: "https://github.com/kubernetes-sigs/kueue/issues/1100"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2023-09-08T09:13:46Z
updated: 2023-09-14T15:20:15Z
closed: 2023-09-14T15:20:15Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["lowang-bh"]
participants: ["lowang-bh", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1121]
reactions: 0
comments: 1
---

# Issue #1100: Do not export `DefaultOptions` is not needed

## Description

This is a follow up to address: https://github.com/kubernetes-sigs/kueue/pull/1069#discussion_r1319089505

**What would you like to be cleaned**:

The `DefaultOptions` is not used externally so does not need to be exported.

**Why is this needed**:

To improve readability by allowing to deduce about the scope of variables quickly.

## Timeline

- 2023-09-08T09:13:46Z · @mimowo labels: added `kind/cleanup`
- 2023-09-08T09:14:03Z · @mimowo referenced in PR [#1069](https://github.com/kubernetes-sigs/kueue/pull/1069)
- 2023-09-14T14:47:04Z · @lowang-bh referenced in PR [#1121](https://github.com/kubernetes-sigs/kueue/pull/1121)

### 2023-09-14T14:48:54Z · @lowang-bh commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1100#issuecomment-1719605374)

/assign

- 2023-09-14T14:48:56Z · @k8s-ci-robot assigned @lowang-bh
- 2023-09-14T15:20:15Z · @k8s-ci-robot closed this (completed)
