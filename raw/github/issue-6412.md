---
kind: issue
number: 6412
title: "[Flaky] Scheduler when Using AdmissionFairSharing at Cohort level should preempt a workload from LQ with higher recent usage"
url: "https://github.com/kubernetes-sigs/kueue/issues/6412"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-08-04T09:12:17Z
updated: 2025-08-04T10:31:41Z
closed: 2025-08-04T10:31:41Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["PBundyra"]
mentioned: ["irvingmg", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6418]
reactions: 0
comments: 6
---

# Issue #6412: [Flaky] Scheduler when Using AdmissionFairSharing at Cohort level should preempt a workload from LQ with higher recent usage

## Description

**What happened**:
AFS integration test flaked

**What you expected to happen**:

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6400/pull-kueue-test-integration-baseline-main/1952288809257275392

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

- 2025-08-04T09:12:18Z · @PBundyra labels: added `kind/bug`

### 2025-08-04T09:15:37Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6412#issuecomment-3149765255)

cc @mimowo @IrvingMg

### 2025-08-04T09:31:53Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6412#issuecomment-3149816562)

Appeared again at: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6406/pull-kueue-test-integration-baseline-main/1952295248356970496

### 2025-08-04T09:36:21Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6412#issuecomment-3149829728)

Analyzed the logs and I have a hypothesis behind the root cause of the flake. This is because of a race condition between scheduler and lq's controller, where scheduler has a stale snapshot when deciding on which workload to preempt:

The flow is as following:

1. A workload from `lq-a` is admitted.
2. The test proceeds, expecting the fair sharing usage of the `lq-a` LocalQueue to be updated.
3. A new scheduling cycle begins in the scheduler.
4. The scheduler calls `s.cache.Snapshot()`
5. The race: This snapshot is created before the localqueue-reconciler's update has fully propagated back to the scheduler's cache.
6. LQ's controller updates `lq-a`'s status with usage `>12` and releases a new workload submitted to `cq2`
7. The scheduler then makes a preemption decision based on the (now stale) usage data in its snapshot

### 2025-08-04T09:39:05Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6412#issuecomment-3149837746)

This is similar to what happened before in a sense that a new workload is submitted in a moment where `lq-a`'s usage is less than `lq-b`'s usage which doesnt capture the intention of the test

### 2025-08-04T09:54:44Z · @PBundyra commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6412#issuecomment-3149890408)

Actually, this flake might be caused because in [tests](https://github.com/kubernetes-sigs/kueue/blob/main/test/integration/singlecluster/scheduler/fairsharing/fair_sharing_test.go#L758) we compare `milliValue` with 12 instead of 12_000.

I'll fix that and rerun a few hundreads of time to see if this is the reason indeed

### 2025-08-04T10:02:01Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6412#issuecomment-3149914574)

Run it 100+ times already and no flakes so far. I'm creating a PR with the fix

- 2025-08-04T10:05:40Z · @PBundyra referenced in PR [#6418](https://github.com/kubernetes-sigs/kueue/pull/6418)
- 2025-08-04T10:31:41Z · @k8s-ci-robot closed this (completed)
- 2025-08-04T13:54:55Z · @PBundyra referenced in issue [#6437](https://github.com/kubernetes-sigs/kueue/issues/6437)
