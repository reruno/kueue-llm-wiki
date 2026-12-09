---
kind: issue
number: 9358
title: "Flaky Test: Workload controller with resource retention when manager is setup with long retention period should not delete the workload before retention period elapses [slow]"
url: "https://github.com/kubernetes-sigs/kueue/issues/9358"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-19T08:45:52Z
updated: 2026-02-20T20:41:41Z
closed: 2026-02-20T20:41:41Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["mimowo", "sohankunkerkar"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [9384]
reactions: 0
comments: 1
---

# Issue #9358: Flaky Test: Workload controller with resource retention when manager is setup with long retention period should not delete the workload before retention period elapses [slow]

## Description

**Which test is flaking?**:
Flaky Test: Workload controller with resource retention when manager is setup with long retention period should not delete the workload before retention period elapses [slow]

**Link to failed CI job or steps to reproduce locally**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/9321/pull-kueue-test-integration-extended-main/2023776846776111104

**Failure message or logs**:
```
Core Controllers Suite: [It] Workload controller with resource retention when manager is setup with long retention period should not delete the workload before retention period elapses [slow] expand_less	15s
{Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/metrics.go:293 with:
Expected
    <float64>: 1
to equal
    <float64>: 0 failed [FAILED] Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/metrics.go:293 with:
Expected
    <float64>: 1
to equal
    <float64>: 0
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/controller/core/workload_controller_test.go:1043 @ 02/17/26 15:17:39.147
}
```

## Timeline

- 2026-02-19T08:45:54Z · @mimowo labels: added `kind/bug`, `kind/flake`
- 2026-02-19T08:46:12Z · @mimowo referenced in issue [#8847](https://github.com/kubernetes-sigs/kueue/issues/8847)

### 2026-02-19T21:44:14Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9358#issuecomment-3930292200)

/assign

- 2026-02-19T21:44:16Z · @k8s-ci-robot assigned @sohankunkerkar
- 2026-02-20T07:57:01Z · @sohankunkerkar referenced in PR [#9384](https://github.com/kubernetes-sigs/kueue/pull/9384)
- 2026-02-20T20:41:41Z · @k8s-ci-robot closed this (completed)
