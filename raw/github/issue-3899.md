---
kind: issue
number: 3899
title: "Finalizer patch on the pod may overwrite other changes to the finalizer"
url: "https://github.com/kubernetes-sigs/kueue/issues/3899"
state: closed
state_reason: completed
author: troychiu
author_association: MEMBER
created: 2024-12-20T23:33:55Z
updated: 2026-01-30T10:33:45Z
closed: 2026-01-30T10:33:45Z
labels: ["kind/bug"]
milestone: null
assignees: ["mykysha"]
participants: ["mbobrovskyi", "mimowo", "mykysha", "tenzen-y", "troychiu"]
mentioned: ["mimowo", "mykysha", "tenzen-y", "troychiu"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3912]
reactions: 1
comments: 11
---

# Issue #3899: Finalizer patch on the pod may overwrite other changes to the finalizer

## Description

**What happened**:
In our cluster, I noticed that a change to the pod's finalizer was reverted when Kueue attempted to remove its own finalizer. I found we are using non-strict mode patch https://github.com/kubernetes-sigs/kueue/blob/18874ed4af7cb6b591002baef0f10d737b2cacf6/pkg/controller/jobs/pod/pod_controller.go#L514, resulting in the race condition.

**What you expected to happen**:
Kueue should not overwrite other changes to the finalizer.

**How to reproduce it (as minimally and precisely as possible)**:
Create a pod with finalizers in addition to Kueue's finalizer. However, this issue doesn't always occur.

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-12-20T23:33:56Z · @troychiu labels: added `kind/bug`

### 2024-12-23T09:25:34Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3899#issuecomment-2559286282)

/assign @mykysha

- 2024-12-23T09:25:36Z · @k8s-ci-robot assigned @mykysha

### 2024-12-23T17:38:22Z · @troychiu commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3899#issuecomment-2560081125)

I can create a PR for this

- 2024-12-27T13:44:33Z · @mykysha referenced in PR [#3912](https://github.com/kubernetes-sigs/kueue/pull/3912)
- 2025-02-26T14:15:24Z · @mykysha referenced in PR [#4416](https://github.com/kubernetes-sigs/kueue/pull/4416)

### 2025-03-12T10:56:42Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3899#issuecomment-2717473093)

@troychiu as we are working on the fix it turns out it has some pros & cons. PTAL at the initial [PR](https://github.com/kubernetes-sigs/kueue/pull/3912), and the comment in particular: https://github.com/kubernetes-sigs/kueue/pull/3912#issuecomment-2717468503.

- 2025-06-10T11:01:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3899#issuecomment-2958711917)
- 2025-06-10T11:01:18Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-10T11:08:31Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3899#issuecomment-2958740257)

/remove-lifecycle stale

- 2025-06-10T11:08:33Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-09-08T11:29:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3899#issuecomment-3265865089)
- 2025-09-08T11:29:55Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-29T11:40:37Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3899#issuecomment-3346484237)

/remove-lifecycle stale

- 2025-09-29T11:40:40Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-09-29T12:06:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3899#issuecomment-3346576402)

@troychiu does it remain an issue for you? How do you workaround it in the meanwhile?

- 2025-12-28T12:52:45Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3899#issuecomment-3694725251)
- 2025-12-28T12:52:47Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-12-28T13:09:30Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3899#issuecomment-3694735951)

/remove-lifecycle stale

- 2025-12-28T13:09:33Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-12-28T13:10:18Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3899#issuecomment-3694736473)

This issue addressed on https://github.com/kubernetes-sigs/kueue/pull/3912. 

@mimowo @tenzen-y could you please take a look?

- 2026-01-28T15:49:51Z · @mimowo referenced in issue [#8829](https://github.com/kubernetes-sigs/kueue/issues/8829)
- 2026-01-30T10:33:45Z · @k8s-ci-robot closed this (completed)
- 2026-11-02T12:57:51Z · @JanKaczmarski referenced in PR [#18176](https://github.com/kubernetes-sigs/kueue/pull/18176)
