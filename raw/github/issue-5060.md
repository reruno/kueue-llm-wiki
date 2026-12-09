---
kind: issue
number: 5060
title: "Migrate from tools package to Go tool directive"
url: "https://github.com/kubernetes-sigs/kueue/issues/5060"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-04-21T19:58:10Z
updated: 2025-06-05T05:04:40Z
closed: 2025-06-05T05:04:40Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["kaisoz"]
participants: ["kaisoz", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [5242]
reactions: 1
comments: 1
---

# Issue #5060: Migrate from tools package to Go tool directive

## Description

**What would you like to be cleaned**:
We would like to migrate from the tools package to the tool directive for tools version management.

- The current tools package: https://github.com/kubernetes-sigs/kueue/blob/3279d9c05817e465229fac6bdc64250c890ea7dd/hack/internal/tools/pinversion.go

- new tool directive: https://tip.golang.org/doc/modules/managing-dependencies#tools

**Why is this needed**:

Since v1.24, Go introduced a new tool version management mechanism called the tool directive.
So, It would be better to migrate to it.

## Timeline

- 2025-04-21T19:58:10Z · @tenzen-y labels: added `kind/cleanup`

### 2025-04-22T08:08:46Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5060#issuecomment-2820516387)

/assign
I can take care of this one 😊

- 2025-04-22T08:08:48Z · @k8s-ci-robot assigned @kaisoz
- 2025-05-13T19:28:57Z · @kaisoz referenced in PR [#5242](https://github.com/kubernetes-sigs/kueue/pull/5242)
- 2025-06-05T05:04:40Z · @k8s-ci-robot closed this (completed)
