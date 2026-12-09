---
kind: issue
number: 1336
title: "Provide conformance suite for custom jobs"
url: "https://github.com/kubernetes-sigs/kueue/issues/1336"
state: closed
state_reason: not_planned
author: "tenzen-y"
author_association: MEMBER
created: 2023-11-15T16:43:54Z
updated: 2026-02-20T14:31:22Z
closed: 2026-02-20T14:31:21Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["tenzen-y"]
mentioned: ["alculquicondor", "dgrove-oss"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 21
---

# Issue #1336: Provide conformance suite for custom jobs

## Description

**What would you like to be added**:

Provide conformance suite mechanism for custom jobs. 
We want to verify if job controllers (https://github.com/kubernetes-sigs/kueue/tree/main/pkg/controller/jobs) meet the jobframework reconciler specifications like startJob/stopJob and so on.

**Why is this needed**:
Kueue has the extensibility to support custom jobs, and users can implement kueue's job controller following the GenericJob interface. 

https://kueue.sigs.k8s.io/docs/tasks/integrate_a_custom_job/

However, it isn't easy to verify the custom job kueue controller for the platform developer if the controllers meet the specifications as the actual reconciler is covered up as libraries.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-11-15T16:43:54Z · @tenzen-y labels: added `kind/feature`

### 2023-11-15T16:44:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1336#issuecomment-1812890563)

cc: @alculquicondor

- 2024-02-13T17:17:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1336#issuecomment-1942041319)
- 2024-02-13T17:17:23Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-02-13T17:19:12Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1336#issuecomment-1942044315)

/remove-lifecycle stale

- 2024-02-13T17:19:15Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-05-13T17:40:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1336#issuecomment-2108390697)
- 2024-05-13T17:40:41Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-05-14T05:27:24Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1336#issuecomment-2109314150)

/remove-lifecycle stale

- 2024-05-14T05:27:26Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-08-12T06:17:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1336#issuecomment-2283183418)
- 2024-08-12T06:17:52Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-08-12T11:44:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1336#issuecomment-2283748468)

/remove-lifecycle stale

- 2024-08-12T11:44:04Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-11-10T12:38:59Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1336#issuecomment-2466719335)
- 2024-11-10T12:39:01Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-11-26T13:45:32Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1336#issuecomment-2500844939)

/remove-lifecycle stale

- 2024-11-26T13:45:35Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-11-26T13:46:48Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1336#issuecomment-2500847805)

@dgrove-oss might be interested in this issue.

- 2025-02-24T14:37:14Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1336#issuecomment-2678623609)
- 2025-02-24T14:37:18Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-02-24T14:38:22Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1336#issuecomment-2678628413)

/remove-lifecycle stale

- 2025-02-24T14:38:24Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-05-25T14:53:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1336#issuecomment-2907872265)
- 2025-05-25T14:53:58Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-06-25T01:05:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1336#issuecomment-3002281328)
- 2025-06-25T01:05:53Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-06-25T05:49:35Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1336#issuecomment-3003420294)

/remove-lifecycle rotten

- 2025-06-25T05:49:37Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2025-09-23T06:36:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1336#issuecomment-3322619267)
- 2025-09-23T06:36:53Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-23T11:53:49Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1336#issuecomment-3323684043)

/remove-lifecycle stale

- 2025-09-23T11:53:51Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-12-22T12:44:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1336#issuecomment-3681960199)
- 2025-12-22T12:44:10Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-21T13:33:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1336#issuecomment-3778165004)
- 2026-01-21T13:33:36Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-02-20T14:31:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/1336#issuecomment-3935222230)
- 2026-02-20T14:31:21Z · @k8s-ci-robot closed this (not_planned)
- 2026-02-20T14:31:22Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/1336#issuecomment-3935223231)
- 2026-11-24T10:59:05Z · @zhouyou9505 referenced in issue [#19516](https://github.com/kubernetes-sigs/kueue/issues/19516)
