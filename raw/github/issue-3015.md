---
kind: issue
number: 3015
title: "Add integration tests for detecting CRD installed after Kueue started"
url: "https://github.com/kubernetes-sigs/kueue/issues/3015"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-09-09T07:45:02Z
updated: 2024-10-11T18:48:25Z
closed: 2024-10-11T18:48:25Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["alculquicondor", "christianzaccaria", "tenzen-y", "varshaprasad96"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3209]
reactions: 0
comments: 3
---

# Issue #3015: Add integration tests for detecting CRD installed after Kueue started

## Description

**What would you like to be cleaned**:

This is a follow up to https://github.com/kubernetes-sigs/kueue/pull/2574. 

**Why is this needed**:

To gain confidence the mechanism works as expected since there are pieces of the code which are hard to cover with unit tests.

## Timeline

- 2024-09-09T07:45:02Z · @mimowo labels: added `kind/cleanup`

### 2024-09-09T07:45:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3015#issuecomment-2337370673)

/cc @ChristianZaccaria @varshaprasad96 @alculquicondor @tenzen-y

- 2024-09-09T13:06:18Z · @mimowo referenced in issue [#2837](https://github.com/kubernetes-sigs/kueue/issues/2837)
- 2024-09-10T09:40:17Z · @mimowo referenced in PR [#2574](https://github.com/kubernetes-sigs/kueue/pull/2574)

### 2024-09-11T17:11:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3015#issuecomment-2344245545)

That makes sense. Since we implemented the watcher by hand, we should keep to prove that the watcher works fine.

- 2024-09-12T15:31:33Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-09-20T07:15:22Z · @mbobrovskyi unassigned @mbobrovskyi

### 2024-10-09T12:51:27Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3015#issuecomment-2402236461)

/assign

- 2024-10-09T12:51:29Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-10-09T18:24:47Z · @mbobrovskyi referenced in PR [#3209](https://github.com/kubernetes-sigs/kueue/pull/3209)
- 2024-10-11T18:48:25Z · @k8s-ci-robot closed this (completed)
