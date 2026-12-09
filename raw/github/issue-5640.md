---
kind: issue
number: 5640
title: "[flaky test] LeaderWorkerSet integration when LeaderWorkerSet created should admit group with leader onl"
url: "https://github.com/kubernetes-sigs/kueue/issues/5640"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-06-13T07:43:35Z
updated: 2025-07-03T10:01:28Z
closed: 2025-07-03T10:01:28Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mykysha"]
participants: ["mbobrovskyi", "mimowo", "mykysha"]
mentioned: ["mykysha"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5780]
reactions: 0
comments: 2
---

# Issue #5640: [flaky test] LeaderWorkerSet integration when LeaderWorkerSet created should admit group with leader onl

## Description

**What happened**:

failed https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-release-0-12-1-32/1933255326035873792

**What you expected to happen**:
no failure
**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:
```
{Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/leaderworkerset_test.go:103 with:
Expected
    <int32>: 0
to equal
    <int32>: 1 failed [FAILED] Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/leaderworkerset_test.go:103 with:
Expected
    <int32>: 0
to equal
    <int32>: 1
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/leaderworkerset_test.go:105 @ 06/12/25 20:26:33.793
}
```

## Timeline

- 2025-06-13T07:43:37Z · @mimowo labels: added `kind/bug`

### 2025-06-17T11:29:34Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5640#issuecomment-2979994379)

/kind flake

- 2025-06-17T11:29:37Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-06-23T10:30:31Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5640#issuecomment-2995872710)

/assign @mykysha 

Who already working on https://github.com/kubernetes-sigs/kueue/issues/5639 and the problem looks like the same.

- 2025-06-23T10:30:33Z · @k8s-ci-robot assigned @mykysha
- 2025-06-26T11:10:22Z · @mykysha referenced in PR [#5780](https://github.com/kubernetes-sigs/kueue/pull/5780)
- 2025-07-03T10:01:28Z · @k8s-ci-robot closed this (completed)
