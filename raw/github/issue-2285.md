---
kind: issue
number: 2285
title: "Restructure PodsReadyTimeout integration tests with short timeout"
url: "https://github.com/kubernetes-sigs/kueue/issues/2285"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-05-27T10:26:34Z
updated: 2024-05-30T17:16:31Z
closed: 2024-05-30T17:16:31Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2329]
reactions: 0
comments: 1
---

# Issue #2285: Restructure PodsReadyTimeout integration tests with short timeout

## Description

**What would you like to be cleaned**:
As we discussed [here](https://github.com/kubernetes-sigs/kueue/pull/2219#discussion_r1615215775), we should use a shorter timeout (10ms) for the test cases with a single or second reconciliation and should keep using a 1s for test cases with 3 reconciliations.

For example, deactivation test cases consume 3 API calls:
 
1. [workload-controller] Set `.spec.active=false` in the Workload
2. [workload-controller] Set  `Evicted` condition
3. [jobframework controller] Stop a Job with a Requeued condition.

**Why is this needed**:
It would be better to decrease the duration for performing integration tests.

## Timeline

- 2024-05-27T10:26:34Z · @tenzen-y labels: added `kind/cleanup`
- 2024-05-27T10:26:55Z · @tenzen-y referenced in PR [#2219](https://github.com/kubernetes-sigs/kueue/pull/2219)

### 2024-05-29T15:57:25Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2285#issuecomment-2137756319)

/assign

- 2024-05-29T15:57:27Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-05-30T05:58:15Z · @mbobrovskyi referenced in PR [#2329](https://github.com/kubernetes-sigs/kueue/pull/2329)
- 2024-05-30T17:16:31Z · @k8s-ci-robot closed this (completed)
