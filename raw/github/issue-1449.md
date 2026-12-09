---
kind: issue
number: 1449
title: "Improve execution of e2e tests by eliminating waiting for 5s for containers to complete"
url: "https://github.com/kubernetes-sigs/kueue/issues/1449"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2023-12-13T09:23:21Z
updated: 2024-04-17T14:00:39Z
closed: 2024-04-17T14:00:39Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["kaisoz"]
participants: ["kaisoz", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1947]
reactions: 0
comments: 1
---

# Issue #1449: Improve execution of e2e tests by eliminating waiting for 5s for containers to complete

## Description

**What would you like to be cleaned**:

There are a couple of e2e tests which need long container runtime, like 5s to perform checks, then check that the job / workload finished. Examples:
- "Should unsuspend a job and set nodeSelectors"
- "Should unsuspend a job only after all checks are cleared"

We could do something similar to here: https://github.com/kubernetes-sigs/kueue/blob/e7e232067040f6c602b33b642600a568c944e0a0/test/e2e/e2e_test.go#L175. 

**Why is this needed**:

To optimize the time taken to run e2e tests.

## Timeline

- 2023-12-13T09:23:21Z · @mimowo labels: added `kind/cleanup`
- 2023-12-14T12:51:38Z · @mimowo referenced in PR [#1358](https://github.com/kubernetes-sigs/kueue/pull/1358)

### 2024-01-31T20:32:53Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1449#issuecomment-1919908171)

/assign

- 2024-01-31T20:32:54Z · @k8s-ci-robot assigned @kaisoz
- 2024-02-06T08:37:09Z · @mimowo referenced in PR [#1668](https://github.com/kubernetes-sigs/kueue/pull/1668)
- 2024-04-04T20:43:44Z · @kaisoz referenced in PR [#1947](https://github.com/kubernetes-sigs/kueue/pull/1947)
- 2024-04-17T14:00:39Z · @k8s-ci-robot closed this (completed)
