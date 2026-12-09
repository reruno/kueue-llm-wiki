---
kind: issue
number: 3758
title: "Delay preemptions for two-phase admission"
url: "https://github.com/kubernetes-sigs/kueue/issues/3758"
state: closed
state_reason: not_planned
author: mimowo
author_association: MEMBER
created: 2024-12-06T15:32:13Z
updated: 2026-11-16T22:26:08Z
closed: 2026-11-16T22:26:07Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["Horiodino", "mimowo", "tenzen-y"]
mentioned: ["horiodino", "mimowo", "mwielgus", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 2
comments: 18
---

# Issue #3758: Delay preemptions for two-phase admission

## Description

**What would you like to be added**:

An ability to delay preemptions in case of 2-phase admission. 

**Why is this needed**:

Currently preemptions happen when reserving the quota, before additional admission checks. However, some admission checks may take a long time, and maybe over this time the workloads would complete on their own.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-12-06T15:32:14Z · @mimowo labels: added `kind/feature`

### 2024-12-06T15:32:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3758#issuecomment-2523504549)

cc @mwielgus @mwysokin @tenzen-y

- 2024-12-06T15:44:29Z · @mimowo changed the title from "Delay preemptions for 2-phase admission"

### 2025-01-20T19:09:14Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3758#issuecomment-2603094728)

/assign
Hi @mimowo, could you please provide more context about this? I'm not very familiar with the codebase.

- 2025-01-20T19:09:15Z · @k8s-ci-robot assigned @Horiodino

### 2025-01-21T08:21:48Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3758#issuecomment-2603941154)

Hi @Horiodino, it is nice to see you are looking for contributions to the project, however, it is hard to indicate a specific place in code at this point. This is actually a complex task and will require some design as a KEP and very likely some API changes to control the behavior. So, I would not recommend it as a "warm up" task.

### 2025-01-21T10:59:10Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3758#issuecomment-2604399226)

/unassign

- 2025-01-21T10:59:15Z · @k8s-ci-robot unassigned @Horiodino
- 2025-04-21T11:12:41Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3758#issuecomment-2818200894)
- 2025-04-21T11:12:44Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-04-22T06:30:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3758#issuecomment-2820203054)

/remove-lifecycle stale

- 2025-04-22T06:30:04Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-07-21T06:37:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3758#issuecomment-3095429946)
- 2025-07-21T06:37:50Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-07-22T13:27:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3758#issuecomment-3102717919)

/remove-lifecycle stale

- 2025-07-22T13:27:46Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-10-20T13:58:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3758#issuecomment-3422183904)
- 2025-10-20T13:58:56Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-10-20T14:06:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3758#issuecomment-3422235764)

/remove-lifecycle stale

- 2025-10-20T14:06:19Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-01-18T15:03:18Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3758#issuecomment-3765385527)
- 2026-01-18T15:03:21Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-01-18T15:05:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3758#issuecomment-3765387630)

/remove-lifecycle stale

- 2026-01-18T15:05:24Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-04-12T03:59:48Z · @sohankunkerkar referenced in issue [#477](https://github.com/kubernetes-sigs/kueue/issues/477)
- 2026-04-18T15:20:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3758#issuecomment-4273987854)
- 2026-04-18T15:20:56Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-20T06:59:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3758#issuecomment-4278497299)

/remove-lifecycle stale

- 2026-04-20T06:59:22Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-07-19T07:16:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3758#issuecomment-5014833293)
- 2026-07-19T07:16:49Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-10-17T21:28:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3758#issuecomment-6241364526)
- 2026-10-17T21:28:08Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-11-16T22:26:00Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3758#issuecomment-6931239550)
- 2026-11-16T22:26:07Z · @kubernetes-prow closed this (not_planned)
- 2026-11-16T22:26:08Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3758#issuecomment-6931242528)
