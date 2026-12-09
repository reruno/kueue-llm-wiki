---
kind: issue
number: 8831
title: "[Flaky Perf] TestScalability/CommandStats"
url: "https://github.com/kubernetes-sigs/kueue/issues/8831"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2026-01-27T16:17:51Z
updated: 2026-05-11T07:26:10Z
closed: 2026-05-11T07:26:09Z
labels: ["kind/bug", "lifecycle/stale", "kind/flake"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #8831: [Flaky Perf] TestScalability/CommandStats

## Description

/kind flake

**What happened**:

sigs.k8s.io/kueue/test/performance/scheduler/checker: TestScalability/CommandStats

```
{Failed  === RUN   TestScalability/WorkloadClasses/small
    checker_test.go:108: Average wait for admission 248062ms is more then expected 233000ms
--- FAIL: TestScalability/WorkloadClasses/small (0.00s)
}
```

sigs.k8s.io/kueue/test/performance/scheduler/checker: TestScalability/WorkloadClasses expand_less | 0s
```
{Failed  === RUN   TestScalability/WorkloadClasses
--- FAIL: TestScalability/WorkloadClasses (0.00s)
}
```

sigs.k8s.io/kueue/test/performance/scheduler/checker: TestScalability 

```
{Failed  === RUN   TestScalability
--- FAIL: TestScalability (0.01s)
}
```

```
=== Failed
=== FAIL: test/performance/scheduler/checker TestScalability/CommandStats (0.00s)
    checker_test.go:81: Wall time 493017ms is greater than maximum expected 425000ms
=== FAIL: test/performance/scheduler/checker TestScalability/WorkloadClasses/small (0.00s)
    checker_test.go:108: Average wait for admission 248062ms is more then expected 233000ms
=== FAIL: test/performance/scheduler/checker TestScalability/WorkloadClasses (0.00s)
=== FAIL: test/performance/scheduler/checker TestScalability (0.01s)
```

**What you expected to happen**:

No issue

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/8825/pull-kueue-test-scheduling-perf-main/2016176842435727360

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2026-01-27T16:17:52Z · @mbobrovskyi labels: added `kind/bug`
- 2026-01-27T16:17:54Z · @k8s-ci-robot labels: added `kind/flake`
- 2026-01-27T16:18:21Z · @mbobrovskyi referenced in PR [#8825](https://github.com/kubernetes-sigs/kueue/pull/8825)
- 2026-04-27T17:27:42Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8831#issuecomment-4329116306)
- 2026-04-27T17:27:44Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-27T18:27:43Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8831#issuecomment-4329481045)
- 2026-04-27T19:27:41Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8831#issuecomment-4329840958)

### 2026-05-11T07:26:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8831#issuecomment-4418414259)

/close
Closing stale tickets which haven't re-occur in 2 months, because maybe some of them are already fixed along the way. We will re-open when they re-occur again.

- 2026-05-11T07:26:09Z · @k8s-ci-robot closed this (completed)
- 2026-05-11T07:26:10Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8831#issuecomment-4418414996)
