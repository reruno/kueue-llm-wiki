---
kind: issue
number: 8550
title: "[Release-0.14 Flaky E2E] LeaderWorkerSet integration when LeaderWorkerSet created should allow to scale up, scale down fast LeaderReadyStartupPolicy"
url: "https://github.com/kubernetes-sigs/kueue/issues/8550"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2026-01-12T17:06:37Z
updated: 2026-01-19T18:47:52Z
closed: 2026-01-19T18:47:52Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [8671]
reactions: 0
comments: 11
---

# Issue #8550: [Release-0.14 Flaky E2E] LeaderWorkerSet integration when LeaderWorkerSet created should allow to scale up, scale down fast LeaderReadyStartupPolicy

## Description

**What happened**:
End To End Suite: kindest/node:v1.32.8: [It] LeaderWorkerSet integration when LeaderWorkerSet created should allow to scale up, scale down fast LeaderReadyStartupPolicy

```
{Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/leaderworkerset_test.go:471 with:
Error matcher expects an error.  Got:
    <nil>: nil failed [FAILED] Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/leaderworkerset_test.go:471 with:
Error matcher expects an error.  Got:
    <nil>: nil
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/leaderworkerset_test.go:472 @ 01/12/26 16:56:48.831
}
```

**What you expected to happen**:
No issue

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/8520/pull-kueue-test-e2e-release-0-14-1-32/2010751664939601920

**Anything else we need to know?**:

/kind flake

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2026-01-12T17:06:39Z · @mbobrovskyi labels: added `kind/bug`
- 2026-01-12T17:06:40Z · @k8s-ci-robot labels: added `kind/flake`
- 2026-01-12T17:07:05Z · @mbobrovskyi changed the title from "[Flaky E2E] LeaderWorkerSet integration when LeaderWorkerSet created should allow to scale up, scale down fast LeaderReadyStartupPolicy"
- 2026-01-12T17:07:23Z · @mbobrovskyi referenced in PR [#8520](https://github.com/kubernetes-sigs/kueue/pull/8520)

### 2026-01-12T17:11:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8550#issuecomment-3739595697)

Im wondering maybe this is another issue caused by the finalizers, but havent checked. If this is the case we could close it by the pending work.

### 2026-01-14T13:41:26Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8550#issuecomment-3749619352)

Let me close it because it looks likely caused by the finalizers indeed. We can see the pod `lws-e2e-pzq9z/lws-1` was created, however the Workload was not deleted. I think likely because the finalizer was never removed from the Pod.

So this is likely fixed by https://github.com/kubernetes-sigs/kueue/pull/8530

Let's reopen if this re-occurs still.

- 2026-01-14T13:41:26Z · @mimowo closed this (completed)

### 2026-01-14T15:18:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8550#issuecomment-3750055358)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/8590/pull-kueue-test-e2e-release-0-14-1-32/2011450320491646976
/reopen

- 2026-01-14T15:18:48Z · @k8s-ci-robot reopened this
- 2026-01-14T15:18:49Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8550#issuecomment-3750055864)
- 2026-01-14T15:21:34Z · @mbobrovskyi referenced in PR [#8582](https://github.com/kubernetes-sigs/kueue/pull/8582)

### 2026-01-15T05:08:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8550#issuecomment-3752927607)

We observed this again: https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-release-0-14-1-32/2011652723933450240

### 2026-01-16T11:55:15Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8550#issuecomment-3759702807)

Interesting, all the failures are for 0.14 release, suggesting this is flaky only on 0.14, but I cannot recall any changes which could explain that it would be fixed in 0.15+. One candidate set of changes cherrypicked to 0.15 was around workload WPC mutability, but I'm not clear this is related here.

### 2026-01-19T07:45:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8550#issuecomment-3766918221)

This one shows now quite often on the 0.14 branch, just from the last couple of days:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-release-0-14-1-35/2013107453721317376
https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-release-0-14-1-34/2012558837130727424
https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-release-0-14-1-32/2012196440914268160

### 2026-01-19T12:07:23Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8550#issuecomment-3768009599)

/assign

- 2026-01-19T12:07:26Z · @k8s-ci-robot assigned @mbobrovskyi

### 2026-01-19T12:33:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8550#issuecomment-3768119283)

I don't think it was flaking when we started the 0.14 branch, and not it is failing pretty often. So I think instead of guessing we could also try to bisect the history of the 0.14 branch. Maybe there was some unfortunate CP.

### 2026-01-19T12:37:45Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8550#issuecomment-3768133926)

Yeah, first time it happens 01/12/26. Let's which PR is blame.

### 2026-01-19T12:53:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8550#issuecomment-3768203540)

Thank you for looking into this, I'm quite curious :)

- 2026-01-19T18:06:51Z · @mbobrovskyi referenced in PR [#8671](https://github.com/kubernetes-sigs/kueue/pull/8671)
- 2026-01-19T18:47:52Z · @k8s-ci-robot closed this (completed)
- 2026-01-19T18:55:11Z · @mbobrovskyi referenced in PR [#8672](https://github.com/kubernetes-sigs/kueue/pull/8672)
- 2026-01-19T18:58:43Z · @mbobrovskyi referenced in PR [#8673](https://github.com/kubernetes-sigs/kueue/pull/8673)
