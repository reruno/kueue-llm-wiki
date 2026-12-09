---
kind: issue
number: 3874
title: "Create mechanism for ResourceFlavors upgrades"
url: "https://github.com/kubernetes-sigs/kueue/issues/3874"
state: closed
state_reason: not_planned
author: "PBundyra"
author_association: MEMBER
created: 2024-12-17T11:28:53Z
updated: 2026-05-01T12:22:43Z
closed: 2026-05-01T12:22:42Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: ["PBundyra"]
participants: ["KunWuLuan", "PBundyra", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 15
---

# Issue #3874: Create mechanism for ResourceFlavors upgrades

## Description

**What would you like to be added**:
If a Workload is scheduled on a less desired RF, and sufficient quota becomes available in the more desired ResourceFlavor, I would like to move the Workload to the more desirable ResourceFlavor.

**Why is this needed**:

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Set of code changes
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-12-17T11:28:54Z · @PBundyra labels: added `kind/feature`

### 2024-12-17T11:29:03Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3874#issuecomment-2548210321)

/assign

- 2024-12-17T11:29:05Z · @k8s-ci-robot assigned @PBundyra
- 2024-12-17T11:32:04Z · @PBundyra changed the title from "Create mechanism for ResourceFlavors fallbacks and upgrades"

### 2025-01-03T19:24:36Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3874#issuecomment-2569709533)

Do you indicate something like a descheduler?

### 2025-01-07T10:00:23Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3874#issuecomment-2574866250)

> Do you indicate something like a descheduler?

I'm currently working on a KEP that will describe the changes in more details. To give you heads-up my initial idea is to create copies of workload, assigned to a specific flavor that can be activated/deactivated based on some events/timeouts

### 2025-02-07T11:15:12Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3874#issuecomment-2642623737)

Will you delete the existing pods?

### 2025-02-07T11:36:47Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3874#issuecomment-2642690409)

> I'm currently working on a KEP that will describe the changes in more details. To give you heads-up my initial idea is to create copies of workload, assigned to a specific flavor that can be activated/deactivated based on some events/timeouts

Interesting. I'm looking forward to seeing your KEP!

- 2025-05-08T11:42:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3874#issuecomment-2862746073)
- 2025-05-08T11:42:21Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-08T11:58:51Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3874#issuecomment-2862784613)

/remove-lifecycle stale

- 2025-05-08T11:58:53Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-08-06T12:20:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3874#issuecomment-3159938114)
- 2025-08-06T12:20:42Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-08-06T13:24:59Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3874#issuecomment-3160170537)

/remove-lifecycle stale

- 2025-08-06T13:25:01Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-11-04T14:24:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3874#issuecomment-3486265378)
- 2025-11-04T14:24:38Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-12-02T10:13:39Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3874#issuecomment-3601253166)

/remove-lifecycle stale

- 2025-12-02T10:13:41Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-03-02T11:03:41Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3874#issuecomment-3983680800)
- 2026-03-02T11:03:43Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-01T11:32:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3874#issuecomment-4169427736)
- 2026-04-01T11:33:00Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-05-01T12:22:37Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3874#issuecomment-4359240948)
- 2026-05-01T12:22:42Z · @k8s-ci-robot closed this (not_planned)
- 2026-05-01T12:22:43Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3874#issuecomment-4359241291)
