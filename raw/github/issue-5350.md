---
kind: issue
number: 5350
title: "[flaky test] Creating a Job With Queueing Should allow to schedule Jobs via CronJob"
url: "https://github.com/kubernetes-sigs/kueue/issues/5350"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-05-26T10:35:09Z
updated: 2025-06-11T09:37:19Z
closed: 2025-06-11T09:37:18Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [5378]
reactions: 0
comments: 5
---

# Issue #5350: [flaky test] Creating a Job With Queueing Should allow to schedule Jobs via CronJob

## Description

**What happened**:

Failure on unreleated branch; https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/5327/pull-kueue-test-e2e-main-1-31/1926944014251069440

**What you expected to happen**:
no failure

**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:
```
{Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:125 with:
Error matcher expects an error.  Got:
    <nil>: nil failed [FAILED] Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:125 with:
Error matcher expects an error.  Got:
    <nil>: nil
In [AfterEach] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/e2e_test.go:118 @ 05/26/25 10:25:10.353
}
```

## Timeline

- 2025-05-26T10:35:10Z · @mimowo labels: added `kind/bug`
- 2025-05-26T10:35:28Z · @mimowo referenced in PR [#5327](https://github.com/kubernetes-sigs/kueue/pull/5327)

### 2025-05-27T15:06:26Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5350#issuecomment-2912905892)

/assign

- 2025-05-27T15:06:28Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-05-27T15:06:40Z · @mbobrovskyi referenced in PR [#5378](https://github.com/kubernetes-sigs/kueue/pull/5378)
- 2025-05-27T15:30:19Z · @k8s-ci-robot closed this (completed)

### 2025-06-11T08:18:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5350#issuecomment-2961682683)

/reopen 
as this occurred on 0.11 branch: https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-release-0-11-1-31/1932601473795887104

- 2025-06-11T08:18:38Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5350#issuecomment-2961682925)
- 2025-06-11T08:18:38Z · @k8s-ci-robot reopened this
- 2025-06-11T09:06:24Z · @mbobrovskyi referenced in PR [#5619](https://github.com/kubernetes-sigs/kueue/pull/5619)

### 2025-06-11T09:37:13Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5350#issuecomment-2961945457)

/close

Due to fixed on https://github.com/kubernetes-sigs/kueue/pull/5619.

- 2025-06-11T09:37:18Z · @k8s-ci-robot closed this (completed)
- 2025-06-11T09:37:19Z · @k8s-ci-robot (bot): @mbobrovskyi: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5350#issuecomment-2961945732)
