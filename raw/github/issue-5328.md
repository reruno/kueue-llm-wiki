---
kind: issue
number: 5328
title: "[Flaky test] Should be stuck in termination until admitted workloads finished running"
url: "https://github.com/kubernetes-sigs/kueue/issues/5328"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-05-23T15:57:17Z
updated: 2025-06-20T07:18:53Z
closed: 2025-06-20T07:18:53Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mykysha"]
participants: ["mimowo", "mykysha"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [5669]
reactions: 0
comments: 1
---

# Issue #5328: [Flaky test] Should be stuck in termination until admitted workloads finished running

## Description

/kind flake

**What happened**:

failure on unrelated branch: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/5276/pull-kueue-test-integration-baseline-main/1925940251549765632

**What you expected to happen**:

no failure

**How to reproduce it (as minimally and precisely as possible)**:

ci

**Anything else we need to know?**:

```
{Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:539 with:
local_queue_status with status=True
Expected
    <float64>: 1
to equal
    <float64>: 0 failed [FAILED] Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:539 with:
local_queue_status with status=True
Expected
    <float64>: 1
to equal
    <float64>: 0
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/controller/core/clusterqueue_controller_test.go:919 @ 05/23/25 15:48:12.255
}
```

## Timeline

- 2025-05-23T15:57:18Z · @mimowo labels: added `kind/bug`
- 2025-05-23T15:57:19Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-05-27T08:49:30Z · @mykysha commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5328#issuecomment-2911707901)

/assign

- 2025-05-27T08:49:33Z · @k8s-ci-robot assigned @mykysha
- 2025-06-17T07:41:28Z · @mykysha referenced in PR [#5669](https://github.com/kubernetes-sigs/kueue/pull/5669)
- 2025-06-20T07:18:53Z · @k8s-ci-robot closed this (completed)
