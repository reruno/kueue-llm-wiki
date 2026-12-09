---
kind: issue
number: 9034
title: "[flake] End To End Suite: kindest/node:v1.34.0: [It] LeaderWorkerSet integration when LeaderWorkerSet created should allow to scale up, scale down fast LeaderReadyStartupPolicy"
url: "https://github.com/kubernetes-sigs/kueue/issues/9034"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-06T15:33:28Z
updated: 2026-02-17T12:51:18Z
closed: 2026-02-17T12:51:17Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["PannagaRao"]
participants: ["mbobrovskyi", "mimowo", "PannagaRao", "sohankunkerkar"]
mentioned: ["mbobrovskyi", "pannagarao", "sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #9034: [flake] End To End Suite: kindest/node:v1.34.0: [It] LeaderWorkerSet integration when LeaderWorkerSet created should allow to scale up, scale down fast LeaderReadyStartupPolicy

## Description

**Which test is flaking?**:
End To End Suite: kindest/node:v1.34.0: [It] LeaderWorkerSet integration when LeaderWorkerSet created should allow to scale up, scale down fast LeaderReadyStartupPolicy

**Link to failed CI job or steps to reproduce locally**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-release-0-15-1-34/2019767930811584512

**Failure message or logs**:
```
End To End Suite: kindest/node:v1.34.0: [It] LeaderWorkerSet integration when LeaderWorkerSet created should allow to scale up, scale down fast LeaderReadyStartupPolicy expand_less	49s
{Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:120 with:
Error matcher expects an error.  Got:
    <nil>: nil failed [FAILED] Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:120 with:
Error matcher expects an error.  Got:
    <nil>: nil
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/leaderworkerset_test.go:486 @ 02/06/26 14:03:20.927
}
```

**Anything else we need to know?**:

## Timeline

- 2026-02-06T15:33:29Z · @mimowo labels: added `kind/bug`, `kind/flake`

### 2026-02-06T17:10:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9034#issuecomment-3861617823)

cc @mbobrovskyi @sohankunkerkar, any ideas?

### 2026-02-06T21:17:42Z · @PannagaRao commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9034#issuecomment-3862605021)

/assign @PannagaRao

- 2026-02-06T21:17:45Z · @k8s-ci-robot assigned @PannagaRao

### 2026-02-06T22:10:56Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9034#issuecomment-3862781903)

While going through the logs, it looks like this is a controller bug in the LWS reconciler. The workload for replica group 2 never gets deleted after scale-down. There seems to be a race condition in filterWorkloads(). I will let @PannagaRao figure that out.

- 2026-02-07T03:06:16Z · @mbobrovskyi referenced in PR [#9042](https://github.com/kubernetes-sigs/kueue/pull/9042)
- 2026-02-11T21:54:45Z · @PannagaRao referenced in PR [#9135](https://github.com/kubernetes-sigs/kueue/pull/9135)
- 2026-02-16T06:15:34Z · @mbobrovskyi referenced in PR [#9264](https://github.com/kubernetes-sigs/kueue/pull/9264)

### 2026-02-16T06:15:43Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9034#issuecomment-3906649644)

One more https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/9264/pull-kueue-test-e2e-release-0-15-1-33/2023273959285329920.

### 2026-02-17T12:51:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9034#issuecomment-3914540051)

/close 
Addressed by https://github.com/kubernetes-sigs/kueue/pull/9135

- 2026-02-17T12:51:17Z · @k8s-ci-robot closed this (completed)
- 2026-02-17T12:51:18Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9034#issuecomment-3914540525)
