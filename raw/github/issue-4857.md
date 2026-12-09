---
kind: issue
number: 4857
title: "Weighted DRS"
url: "https://github.com/kubernetes-sigs/kueue/issues/4857"
state: closed
state_reason: not_planned
author: "KPostOffice"
author_association: CONTRIBUTOR
created: 2025-04-01T20:27:24Z
updated: 2026-07-03T10:14:58Z
closed: 2026-07-03T10:14:57Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["gabesaba", "KPostOffice", "mimowo"]
mentioned: ["mwielgus"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 13
---

# Issue #4857: Weighted DRS

## Description

**What would you like to be added**:
add configuration to ResourceFlavors or Cohort for weighting DRS calculation. This will allow cluster to be setup to favor fair sharing of certain resources

**Why is this needed**:
Users may put more weight on fairsharing of certain resources i.e. GPUs over CPUs

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-04-01T20:27:24Z · @KPostOffice labels: added `kind/feature`

### 2025-04-09T07:26:46Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4857#issuecomment-2788617726)

/cc

### 2025-04-09T07:43:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4857#issuecomment-2788663319)

cc @mwielgus

- 2025-07-08T08:21:45Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4857#issuecomment-3047862032)
- 2025-07-08T08:21:49Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-07-08T08:34:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4857#issuecomment-3047907963)

/remove-lifecycle stale

- 2025-07-08T08:34:59Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-10-06T08:39:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4857#issuecomment-3370511384)
- 2025-10-06T08:39:25Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-10-06T08:43:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4857#issuecomment-3370526629)

/remove-lifecycle stale

- 2025-10-06T08:43:53Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-01-04T09:12:09Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4857#issuecomment-3707894318)
- 2026-01-04T09:12:11Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-02-02T09:17:02Z · @gabesaba referenced in issue [#8902](https://github.com/kubernetes-sigs/kueue/issues/8902)
- 2026-02-03T09:16:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4857#issuecomment-3840076848)
- 2026-02-03T09:16:42Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-02-03T09:21:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4857#issuecomment-3840101917)

/remove-lifecycle rotten

- 2026-02-03T09:21:11Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-05-04T10:04:38Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4857#issuecomment-4370152707)
- 2026-05-04T10:04:41Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-06-03T10:04:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4857#issuecomment-4611191569)
- 2026-06-03T10:04:59Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-06-03T10:05:00Z · @k8s-ci-robot labels: added `lifecycle/rotten`
- 2026-07-03T10:14:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4857#issuecomment-4875146173)
- 2026-07-03T10:14:57Z · @kubernetes-prow closed this (not_planned)
- 2026-07-03T10:14:58Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4857#issuecomment-4875146907)
