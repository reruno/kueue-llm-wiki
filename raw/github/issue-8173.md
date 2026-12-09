---
kind: issue
number: 8173
title: "Eliminate the error prone ExpectWorkloadsToBeAdmittedCount function"
url: "https://github.com/kubernetes-sigs/kueue/issues/8173"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-12-10T18:33:34Z
updated: 2025-12-22T08:34:40Z
closed: 2025-12-22T08:34:40Z
labels: ["priority/important-soon", "kind/cleanup"]
milestone: null
assignees: ["mykysha"]
participants: ["mimowo", "mykysha"]
mentioned: ["mbobrovskyi", "mykysha", "sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8373]
reactions: 0
comments: 6
---

# Issue #8173: Eliminate the error prone ExpectWorkloadsToBeAdmittedCount function

## Description

**What would you like to be cleaned**:

Eliminate the ExpectWorkloadsToBeAdmittedCount function from our asserts

This may require adjusting existing tests which already use it, but I think this is worth the effort in the long run. Hope no test really needs it.

**Why is this needed**:

As summarized in https://github.com/kubernetes-sigs/kueue/pull/8170/files#r2607775406

1. it makes the tests intrinsically non-deterministic, I think we should avoid such tests as much as possible
2. it is currently buggy because it actually checks the count is "equal", it just makes the check very often so it usually hits the right moment

## Timeline

- 2025-12-10T18:33:36Z · @mimowo labels: added `kind/cleanup`

### 2025-12-10T18:33:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8173#issuecomment-3638436573)

cc @mykysha @mbobrovskyi @sohankunkerkar

- 2025-12-10T18:33:59Z · @mimowo referenced in PR [#8170](https://github.com/kubernetes-sigs/kueue/pull/8170)

### 2025-12-10T18:41:10Z · @mykysha commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8173#issuecomment-3638460930)

/assign

- 2025-12-10T18:41:13Z · @k8s-ci-robot assigned @mykysha

### 2025-12-11T09:54:45Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8173#issuecomment-3641138162)

@mykysha if eliminating the function proves complex, we can just submit the first PR to fix (2.), basically by checking the number of observed admitted workloads is >= "count", rather than "equal". 

This will already eliminate flakes related to the use of the function, then we can take more time to properly refactor the existing tests, wdyt?

### 2025-12-11T09:57:21Z · @mykysha commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8173#issuecomment-3641147760)

Surely, the flakes are a more pressing matter here. Will do in multiple PRs then

- 2025-12-11T12:24:40Z · @mykysha referenced in PR [#8184](https://github.com/kubernetes-sigs/kueue/pull/8184)

### 2025-12-19T07:43:44Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8173#issuecomment-3673957315)

I have synced with @mykysha regarding this issue and I propose the following:
1. remove the use of the function from metrics_test.go, and adjust the test to be deterministic
2. in other cases were we have non-deterministic order rename the function to ExpectAtLeastWorkloadsToBeAdmittedFromSet, and verify that (1) set of admitted is subset of input workloads, (2.) count of admitted is >= atLeastCount. This will produce better failure messages, and we will check that the admitted is subset of expected.

### 2025-12-19T09:38:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8173#issuecomment-3674305671)

/priority important-soon

- 2025-12-19T09:38:06Z · @k8s-ci-robot labels: added `priority/important-soon`
- 2025-12-19T14:47:32Z · @mykysha referenced in PR [#8373](https://github.com/kubernetes-sigs/kueue/pull/8373)
- 2025-12-22T08:34:40Z · @k8s-ci-robot closed this (completed)
