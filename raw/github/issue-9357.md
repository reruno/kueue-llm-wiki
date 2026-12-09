---
kind: issue
number: 9357
title: "[Flaky Performance] TestScalability/WorkloadClasses/small"
url: "https://github.com/kubernetes-sigs/kueue/issues/9357"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2026-02-19T08:42:34Z
updated: 2026-03-02T08:16:47Z
closed: 2026-03-02T08:16:46Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["asverdlov"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #9357: [Flaky Performance] TestScalability/WorkloadClasses/small

## Description

**Which test is flaking?**:

sigs.k8s.io/kueue/test/performance/scheduler/checker: TestScalability/WorkloadClasses/small 

**Link to failed CI job or steps to reproduce locally**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/9340/pull-kueue-test-scheduling-perf-main/2024397273403756544

**Failure message or logs**:
```
{Failed  === RUN   TestScalability/WorkloadClasses/small
    checker_test.go:112: Average wait for admission 247896ms is more then expected 233000ms
--- FAIL: TestScalability/WorkloadClasses/small (0.00s)
}
```

**Anything else we need to know?**:

## Timeline

- 2026-02-19T08:42:35Z · @mbobrovskyi labels: added `kind/bug`, `kind/flake`
- 2026-02-19T08:42:52Z · @mbobrovskyi referenced in PR [#9340](https://github.com/kubernetes-sigs/kueue/pull/9340)

### 2026-02-19T08:44:40Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9357#issuecomment-3925667771)

/cc @ASverdlov 

Probably it happens after https://github.com/kubernetes-sigs/kueue/pull/9238.

### 2026-02-19T08:57:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9357#issuecomment-3925720279)

> Probably it happens after https://github.com/kubernetes-sigs/kueue/pull/9238.

I think this is unlikely, because the failure is for the "baseline" test, whereas the referenced PR only changed TAS configuration.

### 2026-02-19T08:59:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9357#issuecomment-3925728995)

I would pose question differently - it seems the test was not retried despite the first failure. We should retry the performance test. We already knew in the past that sometimes the tests flake, and thus we introduced the retry mechanism, which doesn't seem to work as expected.

- 2026-02-27T14:49:44Z · @Sebastianhayashi referenced in PR [#9581](https://github.com/kubernetes-sigs/kueue/pull/9581)

### 2026-03-02T08:16:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9357#issuecomment-3982836741)

/close
Fixed by https://github.com/kubernetes-sigs/kueue/pull/9581

- 2026-03-02T08:16:46Z · @k8s-ci-robot closed this (completed)
- 2026-03-02T08:16:47Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9357#issuecomment-3982837139)
