---
kind: issue
number: 488
title: "Flaky test for WaitForPodsReady if two workloads are considered in the same scheduling cycle"
url: "https://github.com/kubernetes-sigs/kueue/issues/488"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-12-21T19:00:20Z
updated: 2022-12-22T16:55:28Z
closed: 2022-12-22T16:55:28Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mimowo"]
participants: ["alculquicondor", "mimowo", "tenzen-y"]
mentioned: ["alculquicondor", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [491]
reactions: 2
comments: 3
---

# Issue #488: Flaky test for WaitForPodsReady if two workloads are considered in the same scheduling cycle

## Description

**What happened**:

/kind flake

Failing test:

```
Scheduler with WaitForPodsReady Suite: [It] SchedulerWithWaitForPodsReady when Scheduling workloads on clusterQueues Should block admission of one new workload if two are considered in the same scheduling cycle
```

**What you expected to happen**:

The test to succeed.

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/415/pull-kueue-test-integration-main/1605630317664669696

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`): main branch
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2022-12-21T19:00:20Z · @alculquicondor labels: added `kind/bug`
- 2022-12-21T19:00:21Z · @k8s-ci-robot labels: added `kind/flake`

### 2022-12-21T19:00:29Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/488#issuecomment-1361911593)

/assign @mimowo

- 2022-12-21T19:00:30Z · @k8s-ci-robot assigned @mimowo
- 2022-12-21T19:01:52Z · @alculquicondor referenced in issue [#349](https://github.com/kubernetes-sigs/kueue/issues/349)

### 2022-12-21T19:05:27Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/488#issuecomment-1361924488)

Thanks for creating this! I faced this issue on #415.

- 2022-12-22T07:11:36Z · @mimowo referenced in PR [#491](https://github.com/kubernetes-sigs/kueue/pull/491)

### 2022-12-22T16:22:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/488#issuecomment-1363029200)

@alculquicondor please review the fix: https://github.com/kubernetes-sigs/kueue/pull/491

- 2022-12-22T16:55:28Z · @k8s-ci-robot closed this (completed)
