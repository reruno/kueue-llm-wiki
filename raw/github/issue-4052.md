---
kind: issue
number: 4052
title: "Fix kueue-viz frontend error handling"
url: "https://github.com/kubernetes-sigs/kueue/issues/4052"
state: closed
state_reason: completed
author: akram
author_association: MEMBER
created: 2025-01-24T07:39:40Z
updated: 2025-03-25T12:58:35Z
closed: 2025-03-25T12:58:35Z
labels: ["kind/cleanup", "area/dashboard"]
milestone: null
assignees: []
participants: ["akram", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [4783]
reactions: 0
comments: 1
---

# Issue #4052: Fix kueue-viz frontend error handling

## Description

**What would you like to be cleaned**:

When backend is not available or returns incorrect data, the frontend only displays a generic error "Websockets error".

**Why is this needed**:
To have a better user experience and for debuggability purposes, it would be great to have a better error handling.

## Timeline

- 2025-01-24T07:39:40Z · @akram labels: added `kind/cleanup`

### 2025-01-24T11:33:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4052#issuecomment-2612306794)

/kind dashboard

- 2025-01-24T11:33:04Z · @k8s-ci-robot labels: added `area/dashboard`
- 2025-03-25T06:41:26Z · @akram referenced in PR [#4783](https://github.com/kubernetes-sigs/kueue/pull/4783)
- 2025-03-25T12:58:35Z · @k8s-ci-robot closed this (completed)
