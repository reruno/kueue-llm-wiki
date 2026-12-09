---
kind: issue
number: 6773
title: "[flaky test] Scheduler when Preemption is enabled in fairsharing and there are best effort and guaranteed workloads Guaranteed workloads cause preemption of a single best effort workload"
url: "https://github.com/kubernetes-sigs/kueue/issues/6773"
state: closed
state_reason: completed
author: pajakd
author_association: MEMBER
created: 2025-09-09T13:49:20Z
updated: 2025-11-12T07:48:47Z
closed: 2025-11-12T07:48:46Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["mimowo", "pajakd"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 2
---

# Issue #6773: [flaky test] Scheduler when Preemption is enabled in fairsharing and there are best effort and guaranteed workloads Guaranteed workloads cause preemption of a single best effort workload

## Description

**What happened**:

failure https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6769/pull-kueue-test-integration-baseline-main/1965399536276869120

**What you expected to happen**:

no failure :)

**How to reproduce it (as minimally and precisely as possible)**:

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

- 2025-09-09T13:49:21Z · @pajakd labels: added `kind/bug`
- 2025-09-09T13:49:59Z · @pajakd referenced in PR [#6769](https://github.com/kubernetes-sigs/kueue/pull/6769)

### 2025-11-12T07:48:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6773#issuecomment-3520501222)

/close
Duplicate of https://github.com/kubernetes-sigs/kueue/issues/7004 which has more comments

- 2025-11-12T07:48:46Z · @k8s-ci-robot closed this (completed)
- 2025-11-12T07:48:47Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6773#issuecomment-3520501582)
