---
kind: issue
number: 9610
title: "[release-0.15] Flaky Test: Scheduler when Requeueing Inadmissible Workloads Should collapse requeue requests to ClusterQueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/9610"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2026-03-02T05:36:18Z
updated: 2026-03-03T06:14:50Z
closed: 2026-03-02T13:46:17Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 2
---

# Issue #9610: [release-0.15] Flaky Test: Scheduler when Requeueing Inadmissible Workloads Should collapse requeue requests to ClusterQueue

## Description

**Which test is flaking?**:

Scheduler Suite: [It] Scheduler when Requeueing Inadmissible Workloads Should collapse requeue requests to ClusterQueue

**Link to failed CI job or steps to reproduce locally**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-release-0-15/2027016273371598848

**Failure message or logs**:
```shell
{Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:577 with:
pending_workloads with status=inadmissible
Expected
    <int>: 10
to be <=
    <int>: 5 failed [FAILED] Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:577 with:
pending_workloads with status=inadmissible
Expected
    <int>: 10
to be <=
    <int>: 5
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/singlecluster/scheduler/scheduler_test.go:3065 @ 02/26/26 14:02:39.634
}
```

**Anything else we need to know?**:

This might be sibling issue with https://github.com/kubernetes-sigs/kueue/issues/9591

## Timeline

- 2026-03-02T05:36:20Z · @tenzen-y labels: added `kind/bug`, `kind/flake`
- 2026-03-02T05:36:49Z · @tenzen-y changed the title from "release-0.15: Flaky Test: Scheduler when Requeueing Inadmissible Workloads Should collapse requeue requests to ClusterQueue"

### 2026-03-02T13:46:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9610#issuecomment-3984508535)

the failure is from Thursday, and refers to lines which were moved in https://github.com/kubernetes-sigs/kueue/pull/9531/ to solve this specific problem. So, I believe this is already solved.
Let me close, and let's open a new one if this remains an issue.

- 2026-03-02T13:46:17Z · @mimowo closed this (completed)

### 2026-03-03T06:14:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9610#issuecomment-3988900326)

> the failure is from Thursday, and refers to lines which were moved in [#9531](https://github.com/kubernetes-sigs/kueue/pull/9531) to solve this specific problem. So, I believe this is already solved. Let me close, and let's open a new one if this remains an issue.

That sounds reasonable, thank you for investigating that 👍
