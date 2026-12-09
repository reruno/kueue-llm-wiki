---
kind: issue
number: 4104
title: "Account for new workload usage in queueUnderNominalInResourcesNeedingPreemption"
url: "https://github.com/kubernetes-sigs/kueue/issues/4104"
state: closed
state_reason: not_planned
author: gabesaba
author_association: MEMBER
created: 2025-01-30T13:33:41Z
updated: 2025-10-05T13:42:28Z
closed: 2025-10-05T13:42:27Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["gabesaba", "tenzen-y"]
mentioned: ["gabesaba"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #4104: Account for new workload usage in queueUnderNominalInResourcesNeedingPreemption

## Description

**What would you like to be cleaned**:
As noted https://github.com/kubernetes-sigs/kueue/pull/2595#discussion_r1676386670, this function should take into account incoming workload's requests. cq usage + wl requests <= nominal

**Why is this needed**:
Current check is inaccurate. Also add unit tests to demonstrate faulty current behavior

## Timeline

- 2025-01-30T13:33:41Z · @gabesaba labels: added `kind/cleanup`

### 2025-02-05T15:41:56Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4104#issuecomment-2637282582)

/assign

- 2025-02-05T15:41:59Z · @k8s-ci-robot assigned @gabesaba
- 2025-05-06T16:19:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4104#issuecomment-2855186260)
- 2025-05-06T16:19:19Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-07T15:27:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4104#issuecomment-2859045000)

/remove-lifecycle stale

@gabesaba Are you still working on this?

- 2025-05-07T15:27:05Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-05-08T12:27:17Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4104#issuecomment-2862881493)

not currently

/unassign

- 2025-05-08T12:27:19Z · @k8s-ci-robot unassigned @gabesaba
- 2025-08-06T13:20:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4104#issuecomment-3160154771)
- 2025-08-06T13:20:40Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-09-05T13:23:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4104#issuecomment-3258346503)
- 2025-09-05T13:23:50Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-10-05T13:42:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4104#issuecomment-3369067526)
- 2025-10-05T13:42:27Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4104#issuecomment-3369067582)
- 2025-10-05T13:42:27Z · @k8s-ci-robot closed this (not_planned)
