---
kind: issue
number: 1317
title: "Update High-level Kueue operation diagram"
url: "https://github.com/kubernetes-sigs/kueue/issues/1317"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2023-11-09T16:07:08Z
updated: 2024-08-30T14:11:33Z
closed: 2024-08-30T14:11:33Z
labels: ["kind/documentation"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "tenzen-y"]
mentioned: ["moficodes"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2935]
reactions: 1
comments: 7
---

# Issue #1317: Update High-level Kueue operation diagram

## Description

We should update the diagram in https://kueue.sigs.k8s.io/docs/overview/#high-level-kueue-operation.

We should probably update admissionChecks and clusterAutoscaler integration.

/kind documentation

## Timeline

- 2023-11-09T16:07:10Z · @k8s-ci-robot labels: added `kind/documentation`

### 2023-11-09T16:08:41Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1317#issuecomment-1804121546)

xref: https://static.sched.com/hosted_files/colocatedeventsna2023/78/Batch%20systems%20in%20production%20with%20Kueue.pdf

- 2024-02-07T17:03:41Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1317#issuecomment-1932494042)
- 2024-02-07T17:03:44Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-02-07T17:42:09Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1317#issuecomment-1932560664)

/remove-lifecycle stale

- 2024-02-07T17:42:12Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-05-07T17:45:28Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1317#issuecomment-2098983394)
- 2024-05-07T17:45:29Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-06-06T18:24:31Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1317#issuecomment-2153141169)
- 2024-06-06T18:24:33Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2024-06-06T18:56:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1317#issuecomment-2153195928)

/remove-lifecycle rotten

- 2024-06-06T18:56:05Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2024-08-02T06:25:58Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1317#issuecomment-2264654263)

@moficodes Do you have the original diagram? That we can just update it.

- 2024-08-29T17:56:53Z · @mbobrovskyi referenced in PR [#2935](https://github.com/kubernetes-sigs/kueue/pull/2935)
- 2024-08-30T14:11:33Z · @k8s-ci-robot closed this (completed)
