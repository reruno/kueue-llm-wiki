---
kind: issue
number: 2560
title: "Introduce ResourceFlavor fallback mechanism"
url: "https://github.com/kubernetes-sigs/kueue/issues/2560"
state: closed
state_reason: not_planned
author: "PBundyra"
author_association: MEMBER
created: 2024-07-09T11:46:34Z
updated: 2026-06-14T12:36:27Z
closed: 2026-06-14T12:36:26Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: ["PBundyra"]
participants: ["PBundyra", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 17
---

# Issue #2560: Introduce ResourceFlavor fallback mechanism

## Description

**What would you like to be added**:
A mechanism that would allow fallback to a different ResourceFlavor, if Kueue cannot start a job on assigned flavor.

**Why is this needed**:
Currently, there is no fallback mechanism to a different flavor in Kueue. It means that if there is a free capacity in Kueue, but there are stockouts on the cloud provider side, Kueue will assign the same flavor over and over to a given Workload. This results in wasteful assignments VMs to a Workload that will not start (e.g. Workload will get repeatedly 5 VMs, when it needs 10 of them to start)

Users would like to be able to configure Kueue in a way, so that in case there are stockouts, Kueue will try a different flavor.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-07-09T11:46:34Z · @PBundyra labels: added `kind/feature`
- 2024-07-09T12:25:22Z · @PBundyra referenced in PR [#2561](https://github.com/kubernetes-sigs/kueue/pull/2561)
- 2024-10-07T11:50:25Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2560#issuecomment-2396710353)
- 2024-10-07T11:50:27Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-10-07T14:19:53Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2560#issuecomment-2397069854)

/remove-lifecycle stale

- 2024-10-07T14:19:55Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-12-17T12:12:30Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2560#issuecomment-2548294568)

/assign

- 2024-12-17T12:12:31Z · @k8s-ci-robot assigned @PBundyra
- 2025-03-17T12:31:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2560#issuecomment-2729321610)
- 2025-03-17T12:31:49Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-03-17T14:50:32Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2560#issuecomment-2729809346)

/remove-lifecycle stale

- 2025-03-17T14:50:35Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-06-15T15:39:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2560#issuecomment-2974101899)
- 2025-06-15T15:39:21Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-16T13:36:10Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2560#issuecomment-2976692520)

/remove-lifecycle stale

- 2025-06-16T13:36:12Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-09-14T14:25:37Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2560#issuecomment-3289588965)
- 2025-09-14T14:25:40Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-15T02:27:10Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2560#issuecomment-3290262344)

/remove-lifecycle stale

- 2025-09-15T02:27:12Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-12-14T03:14:09Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2560#issuecomment-3650130179)
- 2025-12-14T03:14:11Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-12-16T08:43:00Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2560#issuecomment-3659421446)

/remove-lifecycle-stale

- 2026-01-15T09:22:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/2560#issuecomment-3753726816)
- 2026-01-15T09:22:50Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-01-15T11:14:26Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2560#issuecomment-3754230121)

/remove-lifecycle rotten

- 2026-01-15T11:14:29Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-04-15T11:36:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2560#issuecomment-4251647985)
- 2026-04-15T11:36:53Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-05-15T11:44:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/2560#issuecomment-4459456753)
- 2026-05-15T11:44:18Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-06-14T12:36:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/2560#issuecomment-4701763667)
- 2026-06-14T12:36:26Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/2560#issuecomment-4701763911)
- 2026-06-14T12:36:26Z · @k8s-ci-robot closed this (not_planned)
