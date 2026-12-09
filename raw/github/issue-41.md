---
kind: issue
number: 41
title: "Some variables collide with buildin func"
url: "https://github.com/kubernetes-sigs/kueue/issues/41"
state: closed
state_reason: completed
author: jiwq
author_association: CONTRIBUTOR
created: 2022-02-21T15:35:45Z
updated: 2022-02-22T16:47:16Z
closed: 2022-02-22T16:47:16Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["jiwq"]
participants: ["jiwq"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [49]
reactions: 0
comments: 1
---

# Issue #41: Some variables collide with buildin func

## Description

We'd better rename these variables  to avoid unnecessary troubles. Such as cap/copy/new and so on.

/kind cleanup

## Timeline

- 2022-02-21T15:35:46Z · @k8s-ci-robot labels: added `kind/cleanup`

### 2022-02-21T15:36:13Z · @jiwq commented · [link](https://github.com/kubernetes-sigs/kueue/issues/41#issuecomment-1047004576)

/assign

- 2022-02-21T15:36:14Z · @k8s-ci-robot assigned @jiwq
- 2022-02-22T15:37:12Z · @jiwq referenced in PR [#49](https://github.com/kubernetes-sigs/kueue/pull/49)
- 2022-02-22T16:13:49Z · @jiwq changed the title from "Variable 'cap' collides with the 'builtin' function "
- 2022-02-22T16:47:17Z · @k8s-ci-robot closed this (completed)
