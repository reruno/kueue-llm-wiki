---
kind: issue
number: 5592
title: "The preemption \"In a multi-level cohort\" test does not clear global resources after itself"
url: "https://github.com/kubernetes-sigs/kueue/issues/5592"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-06-10T06:12:36Z
updated: 2025-10-07T08:16:19Z
closed: 2025-10-07T08:16:17Z
labels: ["lifecycle/stale", "kind/cleanup"]
milestone: null
assignees: ["kaisoz"]
participants: ["kaisoz", "mimowo"]
mentioned: ["gabesaba", "kaisoz"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #5592: The preemption "In a multi-level cohort" test does not clear global resources after itself

## Description

/kind cleanup
/king bug

**What would you like to be cleaned**:

This test https://github.com/kubernetes-sigs/kueue/blob/21f36d3e040c1cd192e3b552db399e77f302f6cb/test/integration/singlecluster/scheduler/preemption_test.go#L915 does not clear global resources after itself in AfterEach.

**Why is this needed**:

It risks conflicts with other tests, it also prevents running the preemption tests in a loop to detect flakes.

## Timeline

- 2025-06-10T06:12:37Z · @mimowo labels: added `kind/cleanup`

### 2025-06-10T06:12:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5592#issuecomment-2957800633)

cc @kaisoz @gabesaba

### 2025-06-10T06:15:38Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5592#issuecomment-2957806097)

/assign

Thanks!

- 2025-06-10T06:15:39Z · @k8s-ci-robot assigned @kaisoz
- 2025-09-08T06:29:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5592#issuecomment-3264797609)
- 2025-09-08T06:29:53Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-10-07T08:16:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5592#issuecomment-3375714187)

/close
done in https://github.com/kubernetes-sigs/kueue/pull/5867

- 2025-10-07T08:16:17Z · @k8s-ci-robot closed this (completed)
- 2025-10-07T08:16:18Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5592#issuecomment-3375714569)
