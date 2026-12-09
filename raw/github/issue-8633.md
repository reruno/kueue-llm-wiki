---
kind: issue
number: 8633
title: "Testing: eliminate using Evicted in favor of EvictedAt in unit tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/8633"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-01-16T12:03:33Z
updated: 2026-02-11T14:16:09Z
closed: 2026-02-11T14:16:09Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["mimowo", "skools-here"]
mentioned: ["skools-here"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9123]
reactions: 1
comments: 3
---

# Issue #8633: Testing: eliminate using Evicted in favor of EvictedAt in unit tests

## Description

**What would you like to be cleaned**:

I would like to replace all uses of Evicted to EvictedAt in unit tests. Example: https://github.com/kubernetes-sigs/kueue/blob/0880bb125aada2662cb298d6910cdce30a7a9c1a/pkg/workload/workload_test.go#L1492

**Why is this needed**:

* To prevent flakes due to differing timestamps, as in unit tests we should use fake clock consistently.
* consistency with AdmittedAt or ReserveQuotaAt

## Timeline

- 2026-01-16T12:03:34Z · @mimowo labels: added `kind/cleanup`
- 2026-01-16T12:04:26Z · @mimowo referenced in PR [#8431](https://github.com/kubernetes-sigs/kueue/pull/8431)

### 2026-01-16T12:04:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8633#issuecomment-3759737146)

cc @skools-here

### 2026-01-16T13:32:04Z · @skools-here commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8633#issuecomment-3760041840)

While removing Evicted() from tests, I noticed eviction is represented via a status condition (WorkloadEvicted + LastTransitionTime), and there’s no EvictedAt field or builder.

For updating the remaining tests, should eviction be set explicitly via the condition each time, or would you prefer a small test helper? I can follow either approach.

### 2026-01-16T13:42:50Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8633#issuecomment-3760079891)

I meant to introduce the EvictedAt function on the WorkloadWrapper, similar to AdmittedAt. This function would set the Evicted condition, setting the timestamp passed as LastTransitionTime.

- 2026-01-17T19:40:45Z · @skools-here referenced in PR [#8652](https://github.com/kubernetes-sigs/kueue/pull/8652)
- 2026-02-11T13:19:26Z · @Frakt90 referenced in PR [#9123](https://github.com/kubernetes-sigs/kueue/pull/9123)
- 2026-02-11T14:16:09Z · @k8s-ci-robot closed this (completed)
