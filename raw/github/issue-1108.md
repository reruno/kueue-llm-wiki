---
kind: issue
number: 1108
title: "Pre-pull docker images used for testing"
url: "https://github.com/kubernetes-sigs/kueue/issues/1108"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2023-09-11T09:52:22Z
updated: 2023-09-19T06:23:32Z
closed: 2023-09-19T06:23:31Z
labels: []
milestone: null
assignees: []
participants: ["alculquicondor", "mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #1108: Pre-pull docker images used for testing

## Description

This is needed to prevent timeouts in e2e tests which now need to fetch images

Example flaky test, probably caused by the additional time on fetching the image: https://github.com/kubernetes-sigs/kueue/issues/1021. Another already closed issue: https://github.com/kubernetes-sigs/kueue/pull/1025.

## Timeline

### 2023-09-11T14:59:25Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1108#issuecomment-1714063920)

+1
We can use `kind load`

- 2023-09-17T15:38:24Z · @roopeshvs referenced in PR [#1126](https://github.com/kubernetes-sigs/kueue/pull/1126)

### 2023-09-19T06:23:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1108#issuecomment-1724896204)

fixed by: https://github.com/kubernetes-sigs/kueue/pull/1126
/close

- 2023-09-19T06:23:32Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1108#issuecomment-1724896263)
- 2023-09-19T06:23:32Z · @k8s-ci-robot closed this (completed)
