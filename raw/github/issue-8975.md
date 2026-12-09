---
kind: issue
number: 8975
title: "[Flaky] Scheduler when Preemption is enabled and CQs have 0 weight should not cause an infinite preemption cycle"
url: "https://github.com/kubernetes-sigs/kueue/issues/8975"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2026-02-04T08:17:24Z
updated: 2026-02-10T16:02:02Z
closed: 2026-02-10T16:02:02Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["gabesaba", "mbobrovskyi", "sohankunkerkar"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [9079]
reactions: 0
comments: 2
---

# Issue #8975: [Flaky] Scheduler when Preemption is enabled and CQs have 0 weight should not cause an infinite preemption cycle

## Description

**What happened**:

Scheduler Fair Sharing Suite: [It] Scheduler when Preemption is enabled and CQs have 0 weight should not cause an infinite preemption cycle [feature:fairsharing] 

```
{Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:798 with:
Expected
    <int>: 2
to equal
    <int>: 1 failed [FAILED] Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:798 with:
Expected
    <int>: 2
to equal
    <int>: 1
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/singlecluster/scheduler/fairsharing/fair_sharing_test.go:365 @ 02/04/26 07:35:33.844
}
```

**What you expected to happen**:

No issue

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-main/2018946258751721472

**Anything else we need to know?**:

/kind flake

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2026-02-04T08:17:25Z · @mbobrovskyi labels: added `kind/bug`
- 2026-02-04T08:17:27Z · @k8s-ci-robot labels: added `kind/flake`

### 2026-02-09T22:11:35Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8975#issuecomment-3874140434)

/assign

- 2026-02-09T22:11:38Z · @k8s-ci-robot assigned @sohankunkerkar
- 2026-02-10T06:54:49Z · @sohankunkerkar referenced in PR [#9079](https://github.com/kubernetes-sigs/kueue/pull/9079)

### 2026-02-10T14:11:51Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8975#issuecomment-3877890796)

May be the same flake I noted here: https://github.com/kubernetes-sigs/kueue/pull/8726#issuecomment-3785152932

- 2026-02-10T16:02:03Z · @k8s-ci-robot closed this (completed)
