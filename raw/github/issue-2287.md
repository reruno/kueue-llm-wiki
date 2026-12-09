---
kind: issue
number: 2287
title: "[kueuectl] Use the fake time instead of real in tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/2287"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-05-27T19:34:16Z
updated: 2024-06-07T14:14:52Z
closed: 2024-06-07T14:14:52Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mszadkow"]
participants: ["mbobrovskyi", "mszadkow"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2364]
reactions: 1
comments: 1
---

# Issue #2287: [kueuectl] Use the fake time instead of real in tests

## Description

**What would you like to be cleaned**:
Introduce the same approach as controllers like this:

https://github.com/kubernetes-sigs/kueue/blob/4b9744b29bec33bbd34e01a66f09002b478a6493/pkg/controller/core/workload_controller.go#L117

https://github.com/kubernetes-sigs/kueue/blob/4b9744b29bec33bbd34e01a66f09002b478a6493/pkg/controller/core/workload_controller_test.go#L807

Also check [this](https://github.com/kubernetes-sigs/kueue/pull/2195#discussion_r1607067637).

**Why is this needed**:

## Timeline

- 2024-05-27T19:34:16Z · @mbobrovskyi labels: added `kind/cleanup`
- 2024-05-27T19:34:36Z · @mbobrovskyi referenced in PR [#2195](https://github.com/kubernetes-sigs/kueue/pull/2195)

### 2024-06-03T09:50:50Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2287#issuecomment-2144767113)

/assign

- 2024-06-03T09:50:52Z · @k8s-ci-robot assigned @mszadkow
- 2024-06-05T11:44:35Z · @mszadkow referenced in PR [#2364](https://github.com/kubernetes-sigs/kueue/pull/2364)
- 2024-06-05T11:47:22Z · @mbobrovskyi referenced in PR [#2354](https://github.com/kubernetes-sigs/kueue/pull/2354)
- 2024-06-07T14:14:52Z · @k8s-ci-robot closed this (completed)
