---
kind: issue
number: 8769
title: "LeaderWorkerSet pods get stuck during rolling updates"
url: "https://github.com/kubernetes-sigs/kueue/issues/8769"
state: closed
state_reason: completed
author: "PannagaRao"
author_association: MEMBER
created: 2026-01-23T17:35:07Z
updated: 2026-02-10T20:01:40Z
closed: 2026-02-10T20:01:39Z
labels: ["kind/bug"]
milestone: null
assignees: ["PannagaRao"]
participants: ["kannon92", "PannagaRao", "tenzen-y"]
mentioned: ["pannagarao"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 12
---

# Issue #8769: LeaderWorkerSet pods get stuck during rolling updates

## Description

**What happened**: 

During the rolling update, the surge/extra replica pods get stuck in Pending (SchedulingGated) and never transition to Running. As a result, the rolling update cannot make progress and does not complete.

**What you expected to happen**:

I expected the rolling update to complete successfully. Surge replica pods should be created as part of the update to allow progress, and once the update finishes, the extra replicas should be terminated so the system converges back to the desired replica count.

**How to reproduce it (as minimally and precisely as possible)**:

- Apply a LeaderWorkerSet manifest with a rolling update strategy, for example:

```
metadata:
  labels:
    kueue.x-k8s.io/queue-name: user-queue
spec:
  rolloutStrategy:
    type: RollingUpdate
    rollingUpdateConfiguration:
      maxUnavailable: 2
      maxSurge: 2
```

- Wait for the initial pods to be created successfully.

- Modify the LeaderWorkerSet template (for example, change a container command or sleep duration).

- Reapply the manifest and observe the rolling update getting stuck.

Kueue Version : v0.16.0-rc.0
LeaderWorkerSet (LWS): v0.7.0

## Timeline

- 2026-01-23T17:35:08Z · @PannagaRao labels: added `kind/bug`

### 2026-01-23T17:39:02Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8769#issuecomment-3791447917)

Could you provide more information on your Kueue setup and the LWS manifest?

Is the workload being gated because there isn't enough quota for the extra pods?

### 2026-01-23T17:42:10Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8769#issuecomment-3791461059)

One thing that could be useful is to see if you can reproduce this as a e2e test. That could make it easier to propose a fix.

### 2026-01-23T17:47:07Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8769#issuecomment-3791482131)

Could you also share LWS and Kueue versions?
Kueue LWS is moving very fast, so this might be a previous Kueue-specific one.

### 2026-01-23T19:42:16Z · @PannagaRao commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8769#issuecomment-3792043561)

> Could you provide more information on your Kueue setup and the LWS manifest?
> 
> Is the workload being gated because there isn't enough quota for the extra pods?

I don't think the issue here is quota. In the exmaples I created, there was still plenty of quota available and Kueue logs show "error":"prebuilt workload not found"

### 2026-01-23T19:43:06Z · @PannagaRao commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8769#issuecomment-3792048000)

> Could you also share LWS and Kueue versions? Kueue LWS is moving very fast, so this might be a previous Kueue-specific one.

I have added the versions. I was able to replicate the issue in the latest version of Kueue (even on main)

### 2026-01-26T17:11:11Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8769#issuecomment-3800704630)

https://github.com/kubernetes-sigs/kueue/issues/8440

- 2026-01-26T21:38:41Z · @PannagaRao referenced in PR [#8801](https://github.com/kubernetes-sigs/kueue/pull/8801)

### 2026-01-26T21:39:49Z · @PannagaRao commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8769#issuecomment-3801886569)

> One thing that could be useful is to see if you can reproduce this as a e2e test. That could make it easier to propose a fix.

I have added a PR with a possible fix and corresponding e2e in https://github.com/kubernetes-sigs/kueue/pull/8801. PTAL!

### 2026-01-27T19:43:27Z · @PannagaRao commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8769#issuecomment-3807172920)

/assign @PannagaRao

- 2026-01-27T19:43:30Z · @k8s-ci-robot assigned @PannagaRao

### 2026-02-10T19:38:40Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8769#issuecomment-3880296136)

@PannagaRao can we close this?

### 2026-02-10T19:51:51Z · @PannagaRao commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8769#issuecomment-3880356363)

Yes, the PR with related fix is merged. https://github.com/kubernetes-sigs/kueue/pull/8801

### 2026-02-10T20:01:33Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8769#issuecomment-3880400992)

/close

- 2026-02-10T20:01:39Z · @k8s-ci-robot (bot): @kannon92: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8769#issuecomment-3880401434)
- 2026-02-10T20:01:39Z · @k8s-ci-robot closed this (completed)
