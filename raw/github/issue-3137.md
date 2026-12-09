---
kind: issue
number: 3137
title: "Remove webhook builder when controller-runtime allows overriding a mutation handler"
url: "https://github.com/kubernetes-sigs/kueue/issues/3137"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-09-25T15:36:14Z
updated: 2024-11-06T08:46:09Z
closed: 2024-11-06T08:46:07Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["alculquicondor", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 4
---

# Issue #3137: Remove webhook builder when controller-runtime allows overriding a mutation handler

## Description

**What would you like to be cleaned**:

Remove `pkg/controller/jobframework/webhook/builder.go` when https://github.com/kubernetes-sigs/controller-runtime/pull/2932 is merged and released.

**Why is this needed**:

We duplicated the file to be able to provide a fix in Kueue faster in #3132

## Timeline

- 2024-09-25T15:36:14Z · @alculquicondor labels: added `kind/cleanup`

### 2024-09-25T15:37:01Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3137#issuecomment-2374440357)

Do not assign this issue yet, because #3132 is not merged yet.

### 2024-11-06T08:45:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3137#issuecomment-2459021945)

Closing in favor of https://github.com/kubernetes-sigs/kueue/issues/3469, as with the controller-runtime fix we can drop also our defaulter altogether.

### 2024-11-06T08:46:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3137#issuecomment-2459022273)

/close

- 2024-11-06T08:46:08Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3137#issuecomment-2459022522)
- 2024-11-06T08:46:08Z · @k8s-ci-robot closed this (completed)
- 2026-01-26T15:19:19Z · @mszadkow referenced in PR [#8786](https://github.com/kubernetes-sigs/kueue/pull/8786)
