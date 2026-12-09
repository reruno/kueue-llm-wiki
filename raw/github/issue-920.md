---
kind: issue
number: 920
title: "Use  `$(PROJECT_DIR)` instead of  ` $(shell pwd)` in the Makefile where ever it's possible."
url: "https://github.com/kubernetes-sigs/kueue/issues/920"
state: closed
state_reason: completed
author: trasc
author_association: MEMBER
created: 2023-06-29T07:54:27Z
updated: 2023-06-29T13:33:39Z
closed: 2023-06-29T13:33:39Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["trasc"]
participants: ["trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [923]
reactions: 0
comments: 1
---

# Issue #920: Use  `$(PROJECT_DIR)` instead of  ` $(shell pwd)` in the Makefile where ever it's possible.

## Description

**What would you like to be cleaned**:
Use  `$(PROJECT_DIR)` instead of  ` $(shell pwd)` in the Makefile where ever it's possible.

Wait for #762 to be merged first.

**Why is this needed**:

## Timeline

- 2023-06-29T07:54:27Z · @trasc labels: added `kind/cleanup`
- 2023-06-29T07:54:40Z · @trasc referenced in PR [#762](https://github.com/kubernetes-sigs/kueue/pull/762)

### 2023-06-29T11:23:59Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/920#issuecomment-1612943406)

/assign

- 2023-06-29T11:24:01Z · @k8s-ci-robot assigned @trasc
- 2023-06-29T11:53:52Z · @trasc referenced in PR [#923](https://github.com/kubernetes-sigs/kueue/pull/923)
- 2023-06-29T13:33:39Z · @k8s-ci-robot closed this (completed)
