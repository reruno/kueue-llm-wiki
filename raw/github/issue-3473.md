---
kind: issue
number: 3473
title: "Add documentation for ProvisioningRequestConfig retryStrategy"
url: "https://github.com/kubernetes-sigs/kueue/issues/3473"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2024-11-06T10:03:38Z
updated: 2025-05-06T13:26:38Z
closed: 2025-05-06T13:26:37Z
labels: ["kind/documentation"]
milestone: null
assignees: []
participants: ["PBundyra", "tenzen-y"]
mentioned: ["pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #3473: Add documentation for ProvisioningRequestConfig retryStrategy

## Description

**What would you like to be cleaned**:
Add documentation for ProvisioningRequestConfig retryStrategy

**Why is this needed**:

## Timeline

- 2024-11-06T10:03:38Z · @PBundyra labels: added `kind/cleanup`

### 2024-11-06T18:19:05Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3473#issuecomment-2460473975)

/kind documentation
/remove-kind cleanup

- 2024-11-06T18:19:08Z · @k8s-ci-robot labels: added `kind/documentation`; removed `kind/cleanup`

### 2024-11-07T03:29:10Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3473#issuecomment-2461245320)

@PBundyra Could we refine this troubleshooting guide state transition diagram as well?

https://kueue.sigs.k8s.io/docs/tasks/troubleshooting/troubleshooting_provreq/

- 2025-02-05T04:05:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3473#issuecomment-2635654538)
- 2025-02-05T04:05:09Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-02-05T06:46:16Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3473#issuecomment-2635829931)

/remove-lifecycle stale

- 2025-02-05T06:46:18Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-05-06T07:19:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3473#issuecomment-2853518656)
- 2025-05-06T07:19:19Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-06T07:27:14Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3473#issuecomment-2853537440)

/remove-lifecycle stale

- 2025-05-06T07:27:16Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-05-06T09:28:55Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3473#issuecomment-2853875792)

It was basically fixed by this PR: https://github.com/kubernetes-sigs/kueue/pull/3774

> [@PBundyra](https://github.com/PBundyra) Could we refine this troubleshooting guide state transition diagram as well?
> 
> https://kueue.sigs.k8s.io/docs/tasks/troubleshooting/troubleshooting_provreq/

But will also need to work on this diagram

### 2025-05-06T09:30:57Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3473#issuecomment-2853881179)

Although the diagram is still valid, so I'll close this issue. I propose adding another diagram not to the troubleshooting page, but to concepts/provisioning controller page, that shows how the admission cycle, and retries work

### 2025-05-06T13:26:37Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3473#issuecomment-2854581821)

> Although the diagram is still valid, so I'll close this issue. I propose adding another diagram not to the troubleshooting page, but to concepts/provisioning controller page, that shows how the admission cycle, and retries work

Create a separate issue describing exactly that: https://github.com/kubernetes-sigs/kueue/issues/5172

- 2025-05-06T13:26:37Z · @PBundyra closed this (completed)
