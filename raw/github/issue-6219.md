---
kind: issue
number: 6219
title: "Reclamation disappeared as a preemption reason after turning on fairshare"
url: "https://github.com/kubernetes-sigs/kueue/issues/6219"
state: closed
state_reason: not_planned
author: amy
author_association: MEMBER
created: 2025-07-28T20:59:48Z
updated: 2026-03-26T22:23:31Z
closed: 2026-03-26T22:23:30Z
labels: ["kind/bug", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["amy"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #6219: Reclamation disappeared as a preemption reason after turning on fairshare

## Description

**What happened**:
We noticed that Reclamation disappeared as a preemption reason after we turned on fairsharing. 

Here are the preemption reasons we see emitted from very active clusters and about 5 days of data (3 business days and 2 non-business days):
```
InClusterQueue
InCohortFairSharing
None
Preempted
QuotaReserved
```

**What you expected to happen**:
Reclamation should still exist as a preemption reason. Because these clusters are fairly active and frequently hit max utilization, we're pretty confident that we should see Reclamation at least once in the last 5 days.

**How to reproduce it (as minimally and precisely as possible)**:
Will try to create a minimal reproduction. I just see this in production from multiple days of data.

Will fill this part out >
**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`): 0.12.2

## Timeline

- 2025-07-28T20:59:49Z · @amy labels: added `kind/bug`
- 2025-08-13T23:54:03Z · @amy referenced in issue [#6577](https://github.com/kubernetes-sigs/kueue/issues/6577)
- 2025-10-27T18:01:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6219#issuecomment-3452628496)
- 2025-10-27T18:01:35Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-10-27T20:25:42Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6219#issuecomment-3453168550)

/remove-lifecycle stale

- 2025-10-27T20:25:45Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-01-25T20:31:40Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6219#issuecomment-3797200371)
- 2026-01-25T20:31:43Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-02-24T20:42:18Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6219#issuecomment-3954621105)
- 2026-02-24T20:42:26Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-02-24T22:02:29Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6219#issuecomment-3954977261)

/reopen

- 2026-03-26T22:23:25Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/6219#issuecomment-4138715709)
- 2026-03-26T22:23:30Z · @k8s-ci-robot closed this (not_planned)
- 2026-03-26T22:23:31Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/6219#issuecomment-4138716157)
- 2026-07-28T00:20:51Z · @amy referenced in PR [#13556](https://github.com/kubernetes-sigs/kueue/pull/13556)
