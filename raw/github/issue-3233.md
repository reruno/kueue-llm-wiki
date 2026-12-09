---
kind: issue
number: 3233
title: "[Flaky integration test] SchedulerWithWaitForPodsReadyNonblockingMode Long PodsReady timeout Should not block admission"
url: "https://github.com/kubernetes-sigs/kueue/issues/3233"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-10-15T06:56:46Z
updated: 2024-10-16T16:16:22Z
closed: 2024-10-16T16:16:19Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mbobrovskyi", "mimowo"]
mentioned: ["irvingmg", "mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #3233: [Flaky integration test] SchedulerWithWaitForPodsReadyNonblockingMode Long PodsReady timeout Should not block admission

## Description

/kind flake

**What happened**:

Test failed: https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-main/1844256892138819584
testgring link: https://testgrid.k8s.io/sig-scheduling#periodic-kueue-test-integration-main

![image](https://github.com/user-attachments/assets/d6fce02c-d9b5-47ef-a3ab-14819378fe18)

**What you expected to happen**:

No random failures

**How to reproduce it (as minimally and precisely as possible)**:

Repeat the build.

**Anything else we need to know?**:

```
{Timed out after 5.001s.
Not enough workloads are pending
Expected
    <int>: 1
to equal
    <int>: 2 failed [FAILED] Timed out after 5.001s.
Not enough workloads are pending
Expected
    <int>: 1
to equal
    <int>: 2
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/scheduler/podsready/scheduler_test.go:635 @ 10/10/24 06:15:45.64
}
```

## Timeline

- 2024-10-15T06:56:46Z · @mimowo labels: added `kind/bug`
- 2024-10-15T06:56:48Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-10-15T06:57:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3233#issuecomment-2413050271)

/assign @IrvingMg 
who is also looking at the similarly looking issue: https://github.com/kubernetes-sigs/kueue/issues/3212

- 2024-10-15T06:57:32Z · @k8s-ci-robot assigned @IrvingMg

### 2024-10-15T06:59:49Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3233#issuecomment-2413054234)

/cc @mbobrovskyi 
who may have useful knowledge about the tests

### 2024-10-16T14:41:08Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3233#issuecomment-2417044051)

> /assign @IrvingMg who is also looking at the similarly looking issue: #3212

I think it's a duplicate of https://github.com/kubernetes-sigs/kueue/issues/3212.

### 2024-10-16T15:38:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3233#issuecomment-2417205924)

I suspect the same, but I wasn't sure as these are 2 different tests. We can keep both open for now, and close as we fully understand the issue and confirm it is the same root cause.

### 2024-10-16T15:56:58Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3233#issuecomment-2417253684)

> In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/scheduler/podsready/scheduler_test.go:635 @ 10/10/24 06:15:45.64

Looks like the error in the same line. So I think it's duplicate.

### 2024-10-16T15:59:33Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3233#issuecomment-2417261000)

And the test name also the same.

### 2024-10-16T16:16:15Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3233#issuecomment-2417300459)

Ah, yes my mistake. I thought the names are different
/close

- 2024-10-16T16:16:19Z · @k8s-ci-robot closed this (completed)
- 2024-10-16T16:16:20Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3233#issuecomment-2417300633)
