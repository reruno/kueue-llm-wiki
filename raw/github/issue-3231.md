---
kind: issue
number: 3231
title: "Extend waitForPodsReady config to account for AdmissionChecks"
url: "https://github.com/kubernetes-sigs/kueue/issues/3231"
state: closed
state_reason: not_planned
author: "PBundyra"
author_association: MEMBER
created: 2024-10-14T15:03:38Z
updated: 2026-03-12T09:56:37Z
closed: 2026-03-12T09:56:36Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: ["PBundyra"]
participants: ["PBundyra", "tenzen-y"]
mentioned: ["pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 14
---

# Issue #3231: Extend waitForPodsReady config to account for AdmissionChecks

## Description

**What would you like to be added**:
I would like to extend `waitForPodsReady` API to account for AdmissionChecks, so Kueue could timeout AdmissionChecks and requeue the Workload after some backoff.

**Why is this needed**:
Let's assume an AdmissionCheck is a [ProvisioningRequest](https://github.com/kubernetes/autoscaler/blob/master/cluster-autoscaler/proposals/provisioning-request.md) that takes extended amount of time to provision. Kueue wastefully allocates capacity which is not consumed. I would like to improve this mechanism and add configurable timeout, that allows to evict and requeue Workload, similarly to the current `WaitForPodsReady` mechanism.  

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-10-14T15:03:38Z · @PBundyra labels: added `kind/feature`

### 2024-10-14T15:03:43Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3231#issuecomment-2411535552)

/assign

- 2024-10-14T15:03:46Z · @k8s-ci-robot assigned @PBundyra
- 2024-10-14T15:04:00Z · @PBundyra referenced in PR [#3229](https://github.com/kubernetes-sigs/kueue/pull/3229)
- 2024-10-15T06:31:28Z · @mimowo referenced in issue [#3192](https://github.com/kubernetes-sigs/kueue/issues/3192)
- 2024-10-29T12:32:15Z · @tenzen-y referenced in issue [#3359](https://github.com/kubernetes-sigs/kueue/issues/3359)
- 2025-01-12T15:17:08Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3231#issuecomment-2585773914)
- 2025-01-12T15:17:10Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-01-13T10:23:21Z · @PBundyra closed this (completed)
- 2025-01-13T11:00:42Z · @PBundyra reopened this

### 2025-01-13T11:01:21Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3231#issuecomment-2586796388)

/remove-lifecycle stale

- 2025-01-13T11:01:23Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-04-13T11:10:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3231#issuecomment-2799909126)
- 2025-04-13T11:10:38Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-04-14T08:37:23Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3231#issuecomment-2800890280)

/remove-lifecycle stale

- 2025-04-14T08:37:26Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-07-13T09:15:40Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3231#issuecomment-3066746728)
- 2025-07-13T09:15:42Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-07-13T21:53:30Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3231#issuecomment-3067321726)

/remove-lifecycle stale

- 2025-07-13T21:53:33Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-10-11T22:27:42Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3231#issuecomment-3393703753)
- 2025-10-11T22:27:44Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-10-13T07:29:06Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3231#issuecomment-3396209217)

/remove-lifecycle stale

- 2025-10-13T07:29:09Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-01-11T07:38:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3231#issuecomment-3734180934)
- 2026-01-11T07:38:58Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-01-11T09:26:26Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3231#issuecomment-3734296082)

@PBundyra Do you still see the use case for that?

- 2026-02-10T09:41:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3231#issuecomment-3876486297)
- 2026-02-10T09:41:05Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-03-12T09:56:30Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3231#issuecomment-4045407022)
- 2026-03-12T09:56:36Z · @k8s-ci-robot closed this (not_planned)
- 2026-03-12T09:56:37Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3231#issuecomment-4045407800)
