---
kind: issue
number: 1481
title: "Switch to the new event recorder in Kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/1481"
state: closed
state_reason: completed
author: achernevskii
author_association: NONE
created: 2023-12-18T15:19:48Z
updated: 2026-05-13T17:47:50Z
closed: 2026-05-13T17:47:50Z
labels: ["kind/feature"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["achernevskii", "mimowo", "tenzen-y", "vladikkuzn"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [10971]
reactions: 0
comments: 11
---

# Issue #1481: Switch to the new event recorder in Kueue

## Description

**What would you like to be added**:

https://github.com/kubernetes-sigs/kueue/issues/1387#issuecomment-1834067535

Switch from `record.EventRecorder` to `events.EventRecorder`, which has extra machine-readable fields.

https://github.com/kubernetes/client-go/blob/84a6fe7e4032ae1b8bc03b5208e771c5f7103549/tools/events/interfaces.go#L29

**Why is this needed**:

It will be useful to distinguish between a "regular"  workload finish (when the job ends) versus another kind of failure, in a machine readable way.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-12-18T15:19:48Z · @achernevskii labels: added `kind/feature`
- 2024-03-17T15:38:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1481#issuecomment-2002512517)
- 2024-03-17T15:38:59Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-03-28T18:37:33Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1481#issuecomment-2025871955)

/remove-lifecycle stale

- 2024-03-28T18:37:35Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-06-26T19:26:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1481#issuecomment-2192474920)
- 2024-06-26T19:26:36Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-07-08T15:05:40Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1481#issuecomment-2214380248)

/remove-lifecycle stale

- 2024-07-08T15:05:42Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-07-18T14:17:22Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1481#issuecomment-2236654976)

/assign

- 2024-07-18T14:17:24Z · @k8s-ci-robot assigned @vladikkuzn
- 2024-07-22T22:57:02Z · @vladikkuzn referenced in PR [#2675](https://github.com/kubernetes-sigs/kueue/pull/2675)

### 2024-07-30T13:18:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1481#issuecomment-2258333706)

> It will be useful to distinguish between a "regular" workload finish (when the job ends) versus another kind of failure, in a machine readable way.

It is not clear to me if this motivation is still valid since we have the `reason` field indicating Failed / Succeeded since https://github.com/kubernetes-sigs/kueue/pull/2026. I would suggest to wait for a proper support of the new interface from the controller-runtime, re-opened the discussion in https://github.com/kubernetes-sigs/controller-runtime/issues/2141.

- 2024-10-28T13:35:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1481#issuecomment-2441611330)
- 2024-10-28T13:35:55Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-10-28T15:59:40Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1481#issuecomment-2441992740)

/remove-lifecycle stale

- 2024-10-28T15:59:44Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-01-26T16:55:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1481#issuecomment-2614504397)
- 2025-01-26T16:55:50Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-02-05T13:25:04Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1481#issuecomment-2636849465)

/lifecycle frozen

- 2025-02-05T13:25:07Z · @k8s-ci-robot labels: added `lifecycle/frozen`; removed `lifecycle/stale`

### 2026-05-05T07:20:50Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1481#issuecomment-4377252392)

/remove-lifecycle stale
/remove-lifecycle frozen
I would like to move this forward. Looks like this PR attempted https://github.com/kubernetes-sigs/kueue/pull/9599 recently, but is stopped.

- 2026-05-05T07:20:53Z · @k8s-ci-robot labels: removed `lifecycle/frozen`
- 2026-05-05T07:21:52Z · @mimowo referenced in PR [#9599](https://github.com/kubernetes-sigs/kueue/pull/9599)
- 2026-05-05T20:08:56Z · @vladikkuzn referenced in PR [#10971](https://github.com/kubernetes-sigs/kueue/pull/10971)
- 2026-05-13T17:47:50Z · @k8s-ci-robot closed this (completed)
