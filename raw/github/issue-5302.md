---
kind: issue
number: 5302
title: "[Flaky test]  WaitForPodsReady Job Controller E2E when WaitForPodsReady has a tiny Timeout and no RecoveryTimeout should evict and requeue workload when pods readiness timeout is surpassed"
url: "https://github.com/kubernetes-sigs/kueue/issues/5302"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-05-20T14:48:20Z
updated: 2025-05-23T11:14:36Z
closed: 2025-05-23T11:14:36Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mykysha"]
participants: ["mimowo", "mykysha", "PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [5320]
reactions: 0
comments: 6
---

# Issue #5302: [Flaky test]  WaitForPodsReady Job Controller E2E when WaitForPodsReady has a tiny Timeout and no RecoveryTimeout should evict and requeue workload when pods readiness timeout is surpassed

## Description

**What happened**:

Failure on unrelated branch https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/5300/pull-kueue-test-e2e-customconfigs-main/1924833078941847552

**What you expected to happen**:

no failure

**How to reproduce it (as minimally and precisely as possible)**:

ci

**Anything else we need to know?**:
 
```
{Timed out after 133.023s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/e2e.go:355 with:
Unexpected error:
    <exec.CodeExitError>: 
    command terminated with exit code 28
    {
        Err: <*errors.errorString | 0xc000264040>{
            s: "command terminated with exit code 28",
        },
        Code: 28,
    }
occurred failed [FAILED] Timed out after 133.023s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/e2e.go:355 with:
Unexpected error:
    <exec.CodeExitError>: 
    command terminated with exit code 28
    {
        Err: <*errors.errorString | 0xc000264040>{
            s: "command terminated with exit code 28",
        },
        Code: 28,
    }
occurred
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/waitforpodsready_test.go:174 @ 05/20/25 14:34:09.404
}
```

## Timeline

- 2025-05-20T14:48:21Z · @mimowo labels: added `kind/bug`

### 2025-05-20T14:48:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5302#issuecomment-2894712398)

/kind flake

- 2025-05-20T14:48:30Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-05-20T14:48:37Z · @mimowo referenced in PR [#5300](https://github.com/kubernetes-sigs/kueue/pull/5300)
- 2025-05-20T19:12:25Z · @mimowo referenced in PR [#5276](https://github.com/kubernetes-sigs/kueue/pull/5276)

### 2025-05-21T08:31:01Z · @mykysha commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5302#issuecomment-2897078767)

/assign

- 2025-05-21T08:31:03Z · @k8s-ci-robot assigned @mykysha

### 2025-05-21T13:02:40Z · @mykysha commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5302#issuecomment-2897893180)

Seems to appear quite often and is easily reproducible locally, working on finding the reason. Looks like the helper pod for retrieving metrics is failing

- 2025-05-21T13:05:51Z · @pajakd referenced in PR [#5272](https://github.com/kubernetes-sigs/kueue/pull/5272)

### 2025-05-22T09:11:39Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5302#issuecomment-2900475540)

it happen again https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-customconfigs-main/1925318387680940032

This seems very common

### 2025-05-22T09:13:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5302#issuecomment-2900479643)

> Looks like the helper pod for retrieving metrics is failing

This is surprising, could it be that the kueue pod is crashing, and thus it does not serve metrics while restarting? If you have a local repro then please check `kubectl get po -nkueue-system` and check if there are any restarts.

### 2025-05-22T11:38:46Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5302#issuecomment-2900901148)

Another one: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/5287/pull-kueue-test-e2e-customconfigs-main/1925512230246289408

- 2025-05-23T10:17:42Z · @mykysha referenced in PR [#5320](https://github.com/kubernetes-sigs/kueue/pull/5320)
- 2025-05-23T11:14:36Z · @k8s-ci-robot closed this (completed)
