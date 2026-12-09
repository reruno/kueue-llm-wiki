---
kind: issue
number: 8229
title: "Backport RayJob autoscaling support to v0.14"
url: "https://github.com/kubernetes-sigs/kueue/issues/8229"
state: closed
state_reason: completed
author: "ns-sundar"
author_association: NONE
created: 2025-12-15T06:16:03Z
updated: 2025-12-16T18:34:54Z
closed: 2025-12-16T18:34:53Z
labels: []
milestone: null
assignees: ["ns-sundar"]
participants: ["mimowo", "ns-sundar"]
mentioned: ["tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 4
---

# Issue #8229: Backport RayJob autoscaling support to v0.14

## Description

Support for RayJob autoscaling was requested via [Issue 7605](https://github.com/kubernetes-sigs/kueue/issues/7605) and implemented via [PR 8082](https://github.com/kubernetes-sigs/kueue/pull/8082).

By default, it will be available in v0.16. This is a request to back port it to v0.14.

## Timeline

### 2025-12-15T06:45:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8229#issuecomment-3653744834)

I'm ok with that since this does not involve any API changes. cc @tenzen-y

### 2025-12-15T17:41:42Z · @ns-sundar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8229#issuecomment-3656856205)

/assign

- 2025-12-15T17:41:44Z · @k8s-ci-robot assigned @ns-sundar

### 2025-12-16T18:34:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8229#issuecomment-3661881219)

/close 
as the PR are merging:
- 0.14: https://github.com/kubernetes-sigs/kueue/pull/8282
- 0.15: https://github.com/kubernetes-sigs/kueue/pull/8284

- 2025-12-16T18:34:53Z · @k8s-ci-robot closed this (completed)
- 2025-12-16T18:34:54Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8229#issuecomment-3661881547)
- 2026-01-17T17:13:46Z · @sohankunkerkar referenced in issue [#8651](https://github.com/kubernetes-sigs/kueue/issues/8651)
