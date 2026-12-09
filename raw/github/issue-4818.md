---
kind: issue
number: 4818
title: "Reduce Verbosity of Scheduler Unit Tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/4818"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2025-03-28T13:43:20Z
updated: 2025-08-13T18:15:09Z
closed: 2025-08-13T18:15:09Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["IrvingMg"]
participants: ["gabesaba", "IrvingMg", "mimowo"]
mentioned: ["irvingmg"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6544]
reactions: 0
comments: 4
---

# Issue #4818: Reduce Verbosity of Scheduler Unit Tests

## Description

**What would you like to be cleaned**:
Test definition of https://github.com/kubernetes-sigs/kueue/blob/main/pkg/scheduler/scheduler_test.go is super verbose. Refactor/cleanup to make these more expressive with less code. At the very least, we should get rid of having to define LocalQueues, but I imagine that there are other low-hanging fruit.

See https://github.com/kubernetes-sigs/kueue/pull/4695 for inspiration. Additionally, use judgement to see if there are other ways to improve.

**Why is this needed**:
New tests are hard to write, and existing tests are painful to read

## Timeline

- 2025-03-28T13:43:20Z · @gabesaba labels: added `kind/cleanup`

### 2025-05-13T08:19:35Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4818#issuecomment-2875501746)

/assign

- 2025-05-13T08:19:37Z · @k8s-ci-robot assigned @IrvingMg
- 2025-08-11T09:03:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4818#issuecomment-3173849768)
- 2025-08-11T09:03:49Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-08-11T09:05:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4818#issuecomment-3173856754)

/remove-lifecycle stale
What is the status @IrvingMg ?

- 2025-08-11T09:05:32Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-08-11T10:49:13Z · @IrvingMg commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4818#issuecomment-3174205253)

> What is the status [@IrvingMg](https://github.com/IrvingMg) ?

I haven't had the capacity to work on this yet, but I can take it on now.

- 2025-08-11T16:11:32Z · @IrvingMg referenced in PR [#6544](https://github.com/kubernetes-sigs/kueue/pull/6544)
- 2025-08-13T18:15:09Z · @k8s-ci-robot closed this (completed)
