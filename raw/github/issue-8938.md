---
kind: issue
number: 8938
title: "[Flaky E2E] LeaderWorkerSet integration when LeaderWorkerSet created [It] Rolling update with maxSurge creates workloads for surge pods and completes successfully"
url: "https://github.com/kubernetes-sigs/kueue/issues/8938"
state: closed
state_reason: completed
author: "IrvingMg"
author_association: MEMBER
created: 2026-02-02T15:20:24Z
updated: 2026-02-03T08:53:42Z
closed: 2026-02-03T08:53:41Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["PannagaRao"]
participants: ["IrvingMg", "mbobrovskyi", "mimowo", "PannagaRao"]
mentioned: ["pannagarao"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #8938: [Flaky E2E] LeaderWorkerSet integration when LeaderWorkerSet created [It] Rolling update with maxSurge creates workloads for surge pods and completes successfully

## Description

**Which test is flaking?**:
LeaderWorkerSet integration when LeaderWorkerSet created [It] Rolling update with maxSurge creates workloads for surge pods and completes successfully

**First observed in** (PR or commit, if known):
#8935 

**Link to failed CI job or steps to reproduce locally**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/8935/pull-kueue-test-e2e-main-1-34/2018329542707384320

**Failure message or logs**:
```
  STEP: Wait for the surge workloads to be created with maxSurge=2 @ 02/02/26 14:42:52.167
  STEP: Verify rolling update completes successfully with 4 replicas running @ 02/02/26 14:42:52.433
  [FAILED] in [It] - /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/leaderworkerset_test.go:761 @ 02/02/26 14:43:37.434
  << Timeline
  [FAILED] Timed out after 45.001s.
  The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/leaderworkerset_test.go:751 with:
  Expected
      <int32>: 3
  to equal
      <int32>: 4
  In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/leaderworkerset_test.go:761 @ 02/02/26 14:43:37.434
```

**Anything else we need to know?**:

## Timeline

- 2026-02-02T15:20:25Z · @IrvingMg labels: added `kind/bug`, `kind/flake`
- 2026-02-02T15:22:06Z · @IrvingMg referenced in PR [#8935](https://github.com/kubernetes-sigs/kueue/pull/8935)

### 2026-02-02T15:39:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8938#issuecomment-3835964996)

oh I think this test was recently added, wondering if this is due to short timeout, or the rolling update getting stuck.

### 2026-02-02T16:28:18Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8938#issuecomment-3836277830)

cc: @PannagaRao

- 2026-02-02T21:45:05Z · @PannagaRao referenced in PR [#8942](https://github.com/kubernetes-sigs/kueue/pull/8942)

### 2026-02-03T00:52:44Z · @PannagaRao commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8938#issuecomment-3838129656)

Ran "Rolling update with maxSurge creates workloads for surge pods and completes successfully" 200 times - all passed without flaking . Verified that this was a timing issue and  `VeryLongTimeout` fix resolves the issue.

https://storage.googleapis.com/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/8942/pull-kueue-test-e2e-main-1-34/2018441201748807680/artifacts/run-test-e2e-singlecluster-1.34.3/junit.xml

Will create a clean PR with only the timeout change.

### 2026-02-03T00:53:00Z · @PannagaRao commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8938#issuecomment-3838130471)

/assign @PannagaRao

- 2026-02-03T00:53:02Z · @k8s-ci-robot assigned @PannagaRao
- 2026-02-03T04:56:33Z · @PannagaRao referenced in PR [#8946](https://github.com/kubernetes-sigs/kueue/pull/8946)

### 2026-02-03T08:53:35Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8938#issuecomment-3839964688)

/close

Fixed by #8946

- 2026-02-03T08:53:41Z · @k8s-ci-robot (bot): @IrvingMg: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8938#issuecomment-3839965129)
- 2026-02-03T08:53:41Z · @k8s-ci-robot closed this (completed)
