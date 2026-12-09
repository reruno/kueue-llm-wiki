---
kind: issue
number: 6559
title: "Pending Workloads in integration tests occasionally have incorrect `QuotaReserved` condition"
url: "https://github.com/kubernetes-sigs/kueue/issues/6559"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-08-12T12:39:02Z
updated: 2025-12-10T14:28:37Z
closed: 2025-12-10T14:28:36Z
labels: ["kind/bug", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mimowo", "PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #6559: Pending Workloads in integration tests occasionally have incorrect `QuotaReserved` condition

## Description

**What happened**:
When running integration tests, pending Workloads are not discovered by the `ExpectWorkloadsToBePending` util function, even if the workload is indeed pending and the `ExpectPendingWorkloadsMetric` return the correct value.

**What you expected to happen**:
Pending Workloads to have `QuotaReserved=false` condition

**How to reproduce it (as minimally and precisely as possible)**:
No clear scenario to reproduce, need further investigation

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

- 2025-08-12T12:39:03Z · @PBundyra labels: added `kind/bug`
- 2025-08-12T12:39:17Z · @PBundyra referenced in PR [#6556](https://github.com/kubernetes-sigs/kueue/pull/6556)
- 2025-08-12T12:39:45Z · @PBundyra changed the title from "Pending workloads in integration tests occasionally have wrong `QuotaReserved` condition"
- 2025-11-10T13:29:08Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6559#issuecomment-3511661079)
- 2025-11-10T13:29:10Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-12-10T14:19:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6559#issuecomment-3637311775)
- 2025-12-10T14:19:36Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-12-10T14:28:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6559#issuecomment-3637353378)

I think this is likely solved by this PR: https://github.com/kubernetes-sigs/kueue/issues/6789
/close

- 2025-12-10T14:28:36Z · @k8s-ci-robot closed this (completed)
- 2025-12-10T14:28:37Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6559#issuecomment-3637353859)
