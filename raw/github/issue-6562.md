---
kind: issue
number: 6562
title: "[Flaky E2E] Job reconciliation with ManagedJobsNamespaceSelectorAlwaysRespected should reconcile a job in managed namespace and create a workload"
url: "https://github.com/kubernetes-sigs/kueue/issues/6562"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-08-12T14:01:15Z
updated: 2026-01-19T07:39:25Z
closed: 2026-01-19T07:39:24Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["kannon92", "mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["pannagarao"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #6562: [Flaky E2E] Job reconciliation with ManagedJobsNamespaceSelectorAlwaysRespected should reconcile a job in managed namespace and create a workload

## Description

/kind flake

**What happened**:
End To End Custom Configs handling Suite: kindest/node:v1.33.1: [It] Job reconciliation with ManagedJobsNamespaceSelectorAlwaysRespected should reconcile a job in managed namespace and create a workload 

```
{Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/reconcile_test.go:118 with:
Expected
    <[]v1beta1.Workload | len:0, cap:0>: []
to have length 1 failed [FAILED] Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/reconcile_test.go:118 with:
Expected
    <[]v1beta1.Workload | len:0, cap:0>: []
to have length 1
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/reconcile_test.go:119 @ 08/11/25 13:52:47.895
}
```

**What you expected to happen**:
No errors

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6528/pull-kueue-test-e2e-customconfigs-main/1954899181080416256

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

- 2025-08-12T14:01:16Z · @mbobrovskyi labels: added `kind/bug`
- 2025-08-12T14:01:17Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-08-12T14:01:56Z · @mbobrovskyi referenced in PR [#6528](https://github.com/kubernetes-sigs/kueue/pull/6528)
- 2025-08-12T14:02:54Z · @mbobrovskyi changed the title from "Job reconciliation with ManagedJobsNamespaceSelectorAlwaysRespected should reconcile a job in managed namespace and create a workload"

### 2025-08-12T19:27:46Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6562#issuecomment-3180718465)

cc @PannagaRao

- 2025-11-10T19:29:09Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6562#issuecomment-3513542271)
- 2025-11-10T19:29:11Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-11-10T19:32:43Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6562#issuecomment-3513553127)

/remove-lifecycle stale

- 2025-11-10T19:32:48Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-01-19T07:39:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6562#issuecomment-3766897413)

/close
1. we no longer have logs to investigate
2. it has not re-occurred for long
3. we made a number of improvements to stabilize Kueue reloading in the "customconfig" suites. Maybe the failure was related to Kueue not being properly restarted - but we don't have logs to know now.

We will open another ticket if that re-occurs.

- 2026-01-19T07:39:24Z · @k8s-ci-robot closed this (completed)
- 2026-01-19T07:39:25Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6562#issuecomment-3766897739)
