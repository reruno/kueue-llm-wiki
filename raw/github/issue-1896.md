---
kind: issue
number: 1896
title: "Use a released cluster-autoscaler/apis module"
url: "https://github.com/kubernetes-sigs/kueue/issues/1896"
state: closed
state_reason: not_planned
author: "tenzen-y"
author_association: MEMBER
created: 2024-03-25T14:53:06Z
updated: 2026-12-16T08:01:32Z
closed: 2026-12-16T08:01:31Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["alculquicondor", "tenzen-y", "trasc", "vladikkuzn"]
mentioned: ["bigdarkclown", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 24
---

# Issue #1896: Use a released cluster-autoscaler/apis module

## Description

**What would you like to be cleaned**:
We should use the released cluster-autoscaler/apis module.

related: #1872
**Why is this needed**:

This is needed to a guarantee of the stability.

## Timeline

- 2024-03-25T14:53:06Z · @tenzen-y labels: added `kind/cleanup`
- 2024-05-13T13:05:54Z · @tenzen-y referenced in issue [#1194](https://github.com/kubernetes-sigs/kueue/issues/1194)
- 2024-06-23T15:43:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1896#issuecomment-2185069934)
- 2024-06-23T15:43:59Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-06-25T15:41:29Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1896#issuecomment-2189297966)

/remove-lifecycle stale

- 2024-06-25T15:41:31Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-06-25T20:49:23Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1896#issuecomment-2189942946)

I think this can be done now.

/assign @vladikkuzn

- 2024-06-25T20:49:25Z · @k8s-ci-robot assigned @vladikkuzn

### 2024-06-28T09:40:26Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1896#issuecomment-2196517478)

> I think this can be done now.
> 
> /assign [@vladikkuzn](https://github.com/vladikkuzn)

Unfortunately not yet, the `apis` are a module but there are no apis specific tags (eg. `cluster-autoscaler/apis/v1.30.1`) published.

### 2024-06-28T14:29:57Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1896#issuecomment-2197076369)

@BigDarkClown could a tag/release be added?

- 2024-09-26T14:33:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1896#issuecomment-2377151553)
- 2024-09-26T14:33:27Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-09-26T14:43:24Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1896#issuecomment-2377176799)

/remove-lifecycle stale

- 2024-09-26T14:43:27Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-12-25T15:14:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1896#issuecomment-2561925457)
- 2024-12-25T15:14:58Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-12-28T19:44:12Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1896#issuecomment-2564416344)

/remove-lifecycle stale

- 2024-12-28T19:44:14Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-03-28T20:14:14Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1896#issuecomment-2762353676)
- 2025-03-28T20:14:16Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-03-29T09:04:15Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1896#issuecomment-2763243716)

/remove-lifecycle stale

- 2025-03-29T09:04:18Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-06-27T09:31:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1896#issuecomment-3012350809)
- 2025-06-27T09:31:52Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-07-01T14:46:54Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1896#issuecomment-3024360607)

/remove-lifecycle stale

- 2025-07-01T14:46:56Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-09-29T15:44:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1896#issuecomment-3347743253)
- 2025-09-29T15:44:58Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-30T06:09:55Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1896#issuecomment-3350115295)

/remove-lifecycle stale

- 2025-09-30T06:09:59Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-12-29T07:01:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1896#issuecomment-3695627822)
- 2025-12-29T07:01:49Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-28T07:54:42Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1896#issuecomment-3809602975)
- 2026-01-28T07:54:45Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-01-28T07:58:20Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1896#issuecomment-3809619006)

/remove-lifecycle rotten

- 2026-01-28T07:58:22Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-04-28T08:36:41Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1896#issuecomment-4333635434)
- 2026-04-28T08:36:44Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-28T08:41:04Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1896#issuecomment-4333669721)

/remove-lifecycle stale

- 2026-04-28T08:41:07Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-10-17T06:19:09Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1896#issuecomment-6230610380)
- 2026-10-17T06:19:12Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-11-16T07:01:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1896#issuecomment-6909751787)
- 2026-11-16T07:02:01Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-12-16T08:01:25Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/1896#issuecomment-7763484878)
- 2026-12-16T08:01:31Z · @kubernetes-prow closed this (not_planned)
- 2026-12-16T08:01:32Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/1896#issuecomment-7763487718)
