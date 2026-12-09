---
kind: issue
number: 2582
title: "SuspendJob feature gate is now removed"
url: "https://github.com/kubernetes-sigs/kueue/issues/2582"
state: closed
state_reason: completed
author: "m-mamdouhi"
author_association: NONE
created: 2024-07-11T12:08:46Z
updated: 2024-07-11T17:05:04Z
closed: 2024-07-11T17:05:03Z
labels: ["kind/support"]
milestone: null
assignees: []
participants: ["m-mamdouhi", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 2
---

# Issue #2582: SuspendJob feature gate is now removed

## Description

SuspendJob feature gate is now removed in kubernetes but it is still in the installation guide.

## Timeline

- 2024-07-11T12:08:46Z · @m-mamdouhi labels: added `kind/bug`

### 2024-07-11T17:04:59Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2582#issuecomment-2223449458)

We still support older kubernetes version like v1.25.
So, keeping the mentioning of the featureGate name would be worth it.

/kind support
/remove-kind bug
/close

- 2024-07-11T17:05:01Z · @k8s-ci-robot labels: added `kind/support`; removed `kind/bug`
- 2024-07-11T17:05:03Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2582#issuecomment-2223449770)
- 2024-07-11T17:05:03Z · @k8s-ci-robot closed this (completed)
