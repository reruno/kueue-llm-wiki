---
kind: issue
number: 6437
title: "[Flaky] Scheduler when Using AdmissionFairSharing at Cohort level should preempt a workload from LQ with higher recent usage"
url: "https://github.com/kubernetes-sigs/kueue/issues/6437"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-08-04T13:54:09Z
updated: 2025-11-27T13:19:55Z
closed: 2025-11-27T13:19:54Z
labels: ["kind/bug", "lifecycle/stale", "kind/flake"]
milestone: null
assignees: []
participants: ["mimowo", "PBundyra"]
mentioned: ["irvingmg"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #6437: [Flaky] Scheduler when Using AdmissionFairSharing at Cohort level should preempt a workload from LQ with higher recent usage

## Description

**What happened**:
The test failed

**What you expected to happen**:
No failure

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6421/pull-kueue-test-integration-baseline-main/1952346938187714560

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

- 2025-08-04T13:54:10Z · @PBundyra labels: added `kind/bug`

### 2025-08-04T13:54:16Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6437#issuecomment-3150817202)

/kind flake

- 2025-08-04T13:54:18Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-08-04T13:54:55Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6437#issuecomment-3150819358)

The test continue to flake, so I'll validate my hypothesis from [here](https://github.com/kubernetes-sigs/kueue/issues/6412#issuecomment-3149829728)

- 2025-11-02T14:02:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6437#issuecomment-3477985616)
- 2025-11-02T14:02:08Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-11-27T13:19:49Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6437#issuecomment-3585827247)

/close
We don't have logs at this point, and we also likely have addressed that with the recent fix  https://github.com/kubernetes-sigs/kueue/pull/7780
cc @IrvingMg

- 2025-11-27T13:19:54Z · @k8s-ci-robot closed this (completed)
- 2025-11-27T13:19:55Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6437#issuecomment-3585827810)
