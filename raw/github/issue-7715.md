---
kind: issue
number: 7715
title: "[flaky test] Interacting with scheduler when the cluster queue has admission check and workload priority class Should readmit preempted Job with priorityClass in alternative flavor with admission check"
url: "https://github.com/kubernetes-sigs/kueue/issues/7715"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-17T16:51:44Z
updated: 2025-11-17T16:52:15Z
closed: 2025-11-17T16:52:14Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 2
---

# Issue #7715: [flaky test] Interacting with scheduler when the cluster queue has admission check and workload priority class Should readmit preempted Job with priorityClass in alternative flavor with admission check

## Description

**What happened**:

flake https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7711/pull-kueue-test-integration-baseline-main/1990446599133728768

**What you expected to happen**:
no failure 
**How to reproduce it (as minimally and precisely as possible)**:
ci

```

Job Controller Suite: [It] Interacting with scheduler when the cluster queue has admission check and workload priority class Should readmit preempted Job with priorityClass in alternative flavor with admission check expand_less	15s
{Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:615 with:
Expected
    <int>: 0
to equal
    <int>: 1 failed [FAILED] Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:615 with:
Expected
    <int>: 0
to equal
    <int>: 1
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/controller/jobs/job/job_controller_test.go:2454 @ 11/17/25 15:58:38.058
}
```

## Timeline

- 2025-11-17T16:51:45Z · @mimowo labels: added `kind/bug`

### 2025-11-17T16:52:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7715#issuecomment-3542899540)

/close 
duplicate of https://github.com/kubernetes-sigs/kueue/issues/7714

- 2025-11-17T16:52:14Z · @k8s-ci-robot closed this (completed)
- 2025-11-17T16:52:15Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7715#issuecomment-3542900073)
