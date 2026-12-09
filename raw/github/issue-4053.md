---
kind: issue
number: 4053
title: "Create structs for ui objects in kueue-viz instead of ad-hoc objects"
url: "https://github.com/kubernetes-sigs/kueue/issues/4053"
state: closed
state_reason: not_planned
author: akram
author_association: MEMBER
created: 2025-01-24T09:54:03Z
updated: 2025-11-23T20:21:24Z
closed: 2025-11-23T20:21:24Z
labels: ["kind/cleanup", "lifecycle/rotten", "area/dashboard"]
milestone: null
assignees: []
participants: ["akram", "tenzen-y"]
mentioned: ["tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #4053: Create structs for ui objects in kueue-viz instead of ad-hoc objects

## Description

**What would you like to be cleaned**:
In most backend functions, ad-hoc objects are created to convey data from the kube api to the websocket layer. This was done for several reasons:
- forwarding directly the kubernetes objects would have been too heavy as most of the fields are not used on the ui side
- the dashboard is, currently, a read-only view of aggregated data from the kubernetes api, so, it would not have been necessary to convey kubernetes data back for saving (for example)
- the sake of quick development

**Why is this needed**:
It could be interesting to have dedicated objects for this usage for better debuggability, especially on the client side, and to ensure data consistency.

As a first pass, we can create structs manually based on the existing ad-hoc objects. But, if we can find a way to generate them later it could be more efficient.

## Timeline

- 2025-01-24T09:54:03Z · @akram labels: added `kind/cleanup`
- 2025-01-24T13:24:34Z · @akram changed the title from "Create structs for ui objects instead of ad-hoc objects"

### 2025-01-24T13:24:44Z · @akram commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4053#issuecomment-2612525220)

/kind dashboard

- 2025-01-24T13:24:47Z · @k8s-ci-robot labels: added `area/dashboard`

### 2025-03-25T05:59:01Z · @akram commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4053#issuecomment-2750172327)

@tenzen-y we have discussed privately yesterday the requirement to have a protobuf API for `keueviz-backend`. Do you think you can elaborate here on the requirement?
Maybe we can rename this issue also if it the same permimeter. wdyt ?

- 2025-06-25T00:07:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4053#issuecomment-3002204033)
- 2025-06-25T00:07:54Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-26T16:31:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4053#issuecomment-3009075044)

/remove-lifecycle stale

- 2025-06-26T16:31:53Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-06-26T17:55:30Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4053#issuecomment-3009326056)

> [@tenzen-y](https://github.com/tenzen-y) we have discussed privately yesterday the requirement to have a protobuf API for `keueviz-backend`. Do you think you can elaborate here on the requirement? Maybe we can rename this issue also if it the same permimeter. wdyt ?

Thank you for raising this issue based on our discussion.
My recommendation is to have a dashboard server-side dedicated protocol-buffers to avoid dependencies for Kueue CRD.
In the first dashboard implementation step, depending on Kueue CRD makes sense since it could realize the rapid implementation and deliver dashboard features to users.

However, in the long term, I assume that the dashboard wants to have a dedicated API to avoid server-side response construction every time, and we want to avoid expanding CRD only for the dashboard.

- 2025-09-24T18:49:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4053#issuecomment-3330230580)
- 2025-09-24T18:49:54Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-10-24T19:46:30Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4053#issuecomment-3444680035)
- 2025-10-24T19:46:32Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-11-23T20:21:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4053#issuecomment-3568301531)
- 2025-11-23T20:21:24Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4053#issuecomment-3568301609)
- 2025-11-23T20:21:24Z · @k8s-ci-robot closed this (not_planned)
