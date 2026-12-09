---
kind: issue
number: 3343
title: "Replace Background and TODO contexts with utiltesting.ContextWithLog in tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/3343"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-10-28T12:41:27Z
updated: 2024-10-29T18:02:57Z
closed: 2024-10-29T18:02:57Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow"]
mentioned: ["mbobrovskyi", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3364]
reactions: 2
comments: 2
---

# Issue #3343: Replace Background and TODO contexts with utiltesting.ContextWithLog in tests

## Description

**What would you like to be cleaned**:

We use TODO and Background context even though we create the local ctx with ContextWithLog. Example:
https://github.com/kubernetes-sigs/kueue/blob/main/pkg/cache/clusterqueue_test.go#L372-L384

**Why is this needed**:

To use consistent style. In some scenarios using Background context can result in leaking goroutines.

## Timeline

- 2024-10-28T12:41:27Z · @mimowo labels: added `kind/cleanup`

### 2024-10-28T12:41:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3343#issuecomment-2441483298)

/cc @mbobrovskyi @tenzen-y

### 2024-10-29T08:30:27Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3343#issuecomment-2443559348)

/assign

- 2024-10-29T08:30:29Z · @k8s-ci-robot assigned @mszadkow
- 2024-10-29T16:45:50Z · @mszadkow referenced in PR [#3364](https://github.com/kubernetes-sigs/kueue/pull/3364)
- 2024-10-29T18:02:57Z · @k8s-ci-robot closed this (completed)
