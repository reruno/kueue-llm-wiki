---
kind: issue
number: 7230
title: "[flaky test] Scheduler when ClusterQueue head has inadmissible workload sticky workload deleted, next workload can admit"
url: "https://github.com/kubernetes-sigs/kueue/issues/7230"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-13T08:11:20Z
updated: 2025-10-22T06:25:15Z
closed: 2025-10-22T06:25:14Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["mimowo", "pajakd"]
mentioned: ["mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #7230: [flaky test] Scheduler when ClusterQueue head has inadmissible workload sticky workload deleted, next workload can admit

## Description

**What happened**:

failure on periodic build https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-main/1977627531985031168

**What you expected to happen**:
no failure
**How to reproduce it (as minimally and precisely as possible)**:

ci

**Anything else we need to know?**:

```
Scheduler Fair Sharing Suite: [It] Scheduler when ClusterQueue head has inadmissible workload sticky workload deleted, next workload can admit expand_less	14s
{Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:695 with:
Expected
    <int>: 0
to equal
    <int>: 1 failed [FAILED] Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:695 with:
Expected
    <int>: 0
to equal
    <int>: 1
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/singlecluster/scheduler/fairsharing/fair_sharing_test.go:946 @ 10/13/25 07:07:18.088
}
```

## Timeline

- 2025-10-13T08:11:21Z · @mimowo labels: added `kind/bug`

### 2025-10-15T07:25:15Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7230#issuecomment-3404952459)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-main/1978352315156926464

### 2025-10-15T07:26:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7230#issuecomment-3404955237)

Seems like currently this is the most common flake

### 2025-10-22T06:23:32Z · @pajakd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7230#issuecomment-3430667017)

@mimowo this looks like a duplicate of #7250

### 2025-10-22T06:25:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7230#issuecomment-3430670987)

/close
indeed

- 2025-10-22T06:25:14Z · @k8s-ci-robot closed this (completed)
- 2025-10-22T06:25:15Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7230#issuecomment-3430671231)
