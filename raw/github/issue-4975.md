---
kind: issue
number: 4975
title: "Use WorkloadReference to improve static code analysis"
url: "https://github.com/kubernetes-sigs/kueue/issues/4975"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-04-15T08:22:03Z
updated: 2025-06-03T08:14:39Z
closed: 2025-06-03T08:14:39Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["mimowo", "vladikkuzn"]
mentioned: ["gabesaba", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5366]
reactions: 0
comments: 1
---

# Issue #4975: Use WorkloadReference to improve static code analysis

## Description

**What would you like to be cleaned**:

Follow up to https://github.com/kubernetes-sigs/kueue/issues/4530, focused on Workloads.

**Why is this needed**:

To make it easier to reason about the code which is using strings to represent workload Keys. For example in cache https://github.com/kubernetes-sigs/kueue/blob/82f1326d3c292a8381968d584d8ee11d78076f0d/pkg/cache/cache.go#L107

## Timeline

- 2025-04-15T08:22:03Z · @mimowo labels: added `kind/cleanup`

### 2025-04-15T08:22:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4975#issuecomment-2804232966)

/assign @vladikkuzn 
tentatively
cc @gabesaba

- 2025-04-15T08:22:19Z · @k8s-ci-robot assigned @vladikkuzn
- 2025-05-20T15:16:44Z · @mimowo referenced in PR [#5276](https://github.com/kubernetes-sigs/kueue/pull/5276)
- 2025-05-26T17:48:50Z · @vladikkuzn referenced in PR [#5366](https://github.com/kubernetes-sigs/kueue/pull/5366)
- 2025-06-03T08:14:39Z · @k8s-ci-robot closed this (completed)
