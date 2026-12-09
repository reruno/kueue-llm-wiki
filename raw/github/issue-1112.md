---
kind: issue
number: 1112
title: "Avoid capturing the tests *testing.T in subtests"
url: "https://github.com/kubernetes-sigs/kueue/issues/1112"
state: closed
state_reason: completed
author: trasc
author_association: MEMBER
created: 2023-09-12T05:47:26Z
updated: 2023-09-18T15:51:17Z
closed: 2023-09-18T14:24:32Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1132]
reactions: 0
comments: 1
---

# Issue #1112: Avoid capturing the tests *testing.T in subtests

## Description

**What would you like to be cleaned**:
https://github.com/kubernetes-sigs/kueue/pull/1079/files#r1322068774

**Why is this needed**:
Otherwise , a subtest failing will fail the parent test.

## Timeline

- 2023-09-12T05:47:26Z · @trasc labels: added `kind/cleanup`
- 2023-09-12T07:28:40Z · @trasc referenced in PR [#1079](https://github.com/kubernetes-sigs/kueue/pull/1079)
- 2023-09-18T11:25:25Z · @trasc referenced in PR [#1132](https://github.com/kubernetes-sigs/kueue/pull/1132)

### 2023-09-18T14:08:12Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1112#issuecomment-1723502592)

/assign @trasc

- 2023-09-18T14:08:14Z · @k8s-ci-robot assigned @trasc
- 2023-09-18T14:24:33Z · @k8s-ci-robot closed this (completed)
