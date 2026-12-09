---
kind: issue
number: 2523
title: "Import ProvReq annotations from API package"
url: "https://github.com/kubernetes-sigs/kueue/issues/2523"
state: closed
state_reason: completed
author: "yaroslava-serdiuk"
author_association: MEMBER
created: 2024-07-03T09:14:54Z
updated: 2025-10-06T15:55:34Z
closed: 2025-10-06T15:55:33Z
labels: ["lifecycle/stale", "kind/cleanup"]
milestone: null
assignees: ["PBundyra"]
participants: ["mimowo", "PBundyra", "tenzen-y", "yaroslava-serdiuk"]
mentioned: ["tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 12
---

# Issue #2523: Import ProvReq annotations from API package

## Description

ProvReq annotations were recently added to clusterautoscaler api package: https://github.com/kubernetes/autoscaler/blob/master/cluster-autoscaler/apis/provisioningrequest/autoscaling.x-k8s.io/v1beta1/types.go#L204

Note: Since those annotations uses a new(correct) suffix, kueue needs to support both annotations, the new from API package and the old const (https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/admissionchecks/provisioning/constants.go#L22) and mark old annotations as deprecated.

## Timeline

- 2024-07-03T09:14:54Z · @yaroslava-serdiuk labels: added `kind/cleanup`

### 2024-07-08T07:18:13Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2523#issuecomment-2213220167)

/assign

- 2024-07-08T07:18:15Z · @k8s-ci-robot assigned @PBundyra
- 2024-10-06T07:42:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2523#issuecomment-2395333884)
- 2024-10-06T07:42:24Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-10-07T14:19:18Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2523#issuecomment-2397068265)

/remove-lifecycle stale

- 2024-10-07T14:19:20Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-01-05T14:26:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2523#issuecomment-2571644809)
- 2025-01-05T14:26:08Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-01-07T10:00:44Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2523#issuecomment-2574866996)

/remove-lifecycle stale

- 2025-01-07T10:00:47Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-04-07T10:23:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2523#issuecomment-2782836164)
- 2025-04-07T10:23:24Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-04-07T10:35:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2523#issuecomment-2782868223)

/remove-lifecycle stale

- 2025-04-07T10:35:45Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-07-06T10:59:43Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2523#issuecomment-3041319438)
- 2025-07-06T10:59:45Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-07-08T15:05:54Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2523#issuecomment-3049324869)

/remove-lifecycle stale

- 2025-07-08T15:05:57Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-10-06T15:46:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2523#issuecomment-3372402566)
- 2025-10-06T15:46:25Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-10-06T15:55:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2523#issuecomment-3372450115)

/close 
done in https://github.com/kubernetes-sigs/kueue/pull/6566
cc @tenzen-y

- 2025-10-06T15:55:33Z · @k8s-ci-robot closed this (completed)
- 2025-10-06T15:55:34Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2523#issuecomment-3372450838)
