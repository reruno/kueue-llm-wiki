---
kind: issue
number: 1518
title: "Verify shcellscript by shellcheck"
url: "https://github.com/kubernetes-sigs/kueue/issues/1518"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2023-12-26T08:05:12Z
updated: 2024-03-10T10:21:28Z
closed: 2024-03-09T11:23:46Z
labels: ["good first issue", "help wanted", "kind/cleanup"]
milestone: null
assignees: ["Vandit1604"]
participants: ["jaydee029", "mayens", "tenzen-y", "Vandit1604"]
mentioned: ["jaydee029", "mayens", "tenzen-y", "vandit1604"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1552]
reactions: 0
comments: 12
---

# Issue #1518: Verify shcellscript by shellcheck

## Description

**What would you like to be cleaned**:
It would be better to verify all shell scripts by the [spellcheck](https://github.com/koalaman/shellcheck) every PR.

**Why is this needed**:
We should have more stable shell scripts.

## Timeline

- 2023-12-26T08:05:12Z · @tenzen-y labels: added `kind/cleanup`

### 2023-12-26T08:05:25Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1518#issuecomment-1869348834)

/good-first-issue

- 2023-12-26T08:05:27Z · @k8s-ci-robot (bot): @tenzen-y: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any… · [link](https://github.com/kubernetes-sigs/kueue/issues/1518#issuecomment-1869348867)
- 2023-12-26T08:05:28Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`

### 2023-12-26T09:45:12Z · @jaydee029 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1518#issuecomment-1869413722)

Hi, I would like to work on this, @tenzen-y 
do we create a ci workflow for this .

### 2023-12-26T09:55:52Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1518#issuecomment-1869420844)

@jaydee029 No, we don't. We need to add a Make target like https://github.com/kubernetes-sigs/kueue/blob/b83b2448fbfb8ad263724ee53277081955d2735a/Makefile#L189-L191, then we can call the target in the Make verify target: https://github.com/kubernetes-sigs/kueue/blob/b83b2448fbfb8ad263724ee53277081955d2735a/Makefile#L194

### 2023-12-26T09:57:12Z · @jaydee029 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1518#issuecomment-1869421728)

okay , sure

### 2023-12-26T09:58:46Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1518#issuecomment-1869422653)

> okay , sure

@jaydee029 You can take this issue by the comment as `/assign`

### 2023-12-26T10:01:33Z · @jaydee029 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1518#issuecomment-1869424540)

/assign

- 2023-12-26T10:01:35Z · @k8s-ci-robot assigned @jaydee029

### 2024-01-07T00:08:04Z · @Vandit1604 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1518#issuecomment-1879886118)

Hey @jaydee029, Are you still working on this?
If not, I would like to take a stab on it.

- 2024-01-07T04:17:54Z · @jaydee029 unassigned @jaydee029

### 2024-01-07T04:18:11Z · @jaydee029 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1518#issuecomment-1879932621)

Go for it

- 2024-01-07T22:06:29Z · @Vandit1604 referenced in PR [#1552](https://github.com/kubernetes-sigs/kueue/pull/1552)

### 2024-01-08T22:47:22Z · @Vandit1604 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1518#issuecomment-1881942121)

/assign

- 2024-01-08T22:47:23Z · @k8s-ci-robot assigned @Vandit1604

### 2024-01-21T21:49:16Z · @mayens commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1518#issuecomment-1902777439)

Hi @Vandit1604 
Are you still working on it? If not I'm interested
Thanks

- 2024-03-09T11:23:46Z · @k8s-ci-robot closed this (completed)

### 2024-03-10T10:21:27Z · @Vandit1604 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1518#issuecomment-1987174290)

Hey @mayens , 
I'm working on this.
Thanks

- 2024-03-14T13:42:16Z · @alexandear referenced in PR [#1840](https://github.com/kubernetes-sigs/kueue/pull/1840)
