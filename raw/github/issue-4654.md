---
kind: issue
number: 4654
title: "Log namespace to improve debuggability of  ginkgo tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/4654"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-03-17T14:20:01Z
updated: 2025-03-19T16:24:41Z
closed: 2025-03-19T16:24:41Z
labels: ["kind/feature"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow"]
mentioned: ["mszadkow", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4690]
reactions: 0
comments: 2
---

# Issue #4654: Log namespace to improve debuggability of  ginkgo tests

## Description

**What would you like to be added**:

Log the created namspece in BeforeEach for tests which create namespaces. 

We can consider an extra helper like CreateNamespaceWithLog.

**Why is this needed**:

We have a number of flakes recently, and grepping by namespace seems quite efficient to get the logs we want.

However, currently the namespace is not logged for most test failures, so we need to figure out by timestamps, and this is time-consuming.

Example: https://github.com/kubernetes-sigs/kueue/issues/4651, or https://github.com/kubernetes-sigs/kueue/issues/4626 show issues without namespace logged. We can figure out by timestamps, but it is not convenient.

## Timeline

- 2025-03-17T14:20:01Z · @mimowo labels: added `kind/feature`

### 2025-03-17T14:20:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4654#issuecomment-2729696968)

cc @mszadkow @tenzen-y

### 2025-03-17T14:21:56Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4654#issuecomment-2729702250)

/assign

- 2025-03-17T14:21:59Z · @k8s-ci-robot assigned @mszadkow
- 2025-03-19T13:45:59Z · @mszadkow referenced in PR [#4690](https://github.com/kubernetes-sigs/kueue/pull/4690)
- 2025-03-19T16:24:41Z · @k8s-ci-robot closed this (completed)
- 2025-03-20T15:04:14Z · @mszadkow referenced in PR [#4721](https://github.com/kubernetes-sigs/kueue/pull/4721)
