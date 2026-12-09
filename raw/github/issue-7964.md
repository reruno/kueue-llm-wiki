---
kind: issue
number: 7964
title: "[flaky test]  Pod groups when Single CQ should admit group that fits"
url: "https://github.com/kubernetes-sigs/kueue/issues/7964"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-27T15:22:23Z
updated: 2025-11-28T02:08:21Z
closed: 2025-11-28T02:08:21Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["mimowo", "sohankunkerkar", "tenzen-y"]
mentioned: ["sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7969]
reactions: 0
comments: 3
---

# Issue #7964: [flaky test]  Pod groups when Single CQ should admit group that fits

## Description

**What happened**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7938/pull-kueue-test-e2e-main-1-32/1994057749700284416

**What you expected to happen**:

no failure
**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:
```
End To End Suite: kindest/node:v1.32.8: [It] Pod groups when Single CQ should admit group that fits expand_less	11s
{Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:317 with:
Not enough workloads were admitted
Expected
    <int>: 0
to equal
    <int>: 1 failed [FAILED] Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:317 with:
Not enough workloads were admitted
Expected
    <int>: 0
to equal
    <int>: 1
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/pod_test.go:98 @ 11/27/25 15:09:46.256
}
```

## Timeline

- 2025-11-27T15:22:24Z · @mimowo labels: added `kind/bug`

### 2025-11-27T15:22:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7964#issuecomment-3586431053)

cc @sohankunkerkar

- 2025-11-27T15:28:56Z · @IrvingMg referenced in PR [#7938](https://github.com/kubernetes-sigs/kueue/pull/7938)

### 2025-11-27T15:57:14Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7964#issuecomment-3586571475)

/assign @sohankunkerkar

- 2025-11-27T15:57:16Z · @k8s-ci-robot assigned @sohankunkerkar
- 2025-11-27T16:45:34Z · @sohankunkerkar referenced in PR [#7969](https://github.com/kubernetes-sigs/kueue/pull/7969)

### 2025-11-27T17:23:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7964#issuecomment-3586860235)

/kind flake

- 2025-11-27T17:23:22Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-11-28T02:08:21Z · @k8s-ci-robot closed this (completed)
