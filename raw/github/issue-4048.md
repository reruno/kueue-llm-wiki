---
kind: issue
number: 4048
title: "RFE: kueue-viz: Support ray jobs in workloads view"
url: "https://github.com/kubernetes-sigs/kueue/issues/4048"
state: closed
state_reason: not_planned
author: akram
author_association: MEMBER
created: 2025-01-24T03:41:54Z
updated: 2025-12-20T14:10:11Z
closed: 2025-12-20T14:10:10Z
labels: ["kind/feature", "lifecycle/rotten", "area/dashboard"]
milestone: null
assignees: []
participants: ["akram", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #4048: RFE: kueue-viz: Support ray jobs in workloads view

## Description

**What would you like to be added**:
Currently, kueue-viz dashboard and workload views displays workloads and their attached pods. The link between the workload and the pod is determined by using `controller-uid` label on the pod and make it match with the workload's jobUid label.
See https://github.com/kubernetes-sigs/kueue/blob/release-0.10/cmd/experimental/kueue-viz/backend/handlers/workloads_dashboard.go#L80-L89

For RayJobs it is a bit different causing RayJobs that has not been admitted yet as jobs to no be displayed.
It could be interesting to have a better support of RayJobs or other type of custom integration.

**Why is this needed**:
User of kueue who uses something else than "standard" jobs may want to have information about their jobs admission.

**Completion requirements**:
Determine which labels and values have to be reconcilied to display RayJobs in the dashboard view.
Optionally, if a generic way can be implemented for any custom integration, that would be great.

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-01-24T03:41:54Z · @akram labels: added `kind/feature`

### 2025-01-24T11:33:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4048#issuecomment-2612307548)

/kind dashboard

- 2025-01-24T11:33:32Z · @k8s-ci-robot labels: added `area/dashboard`
- 2025-04-24T11:33:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4048#issuecomment-2827297756)
- 2025-04-24T11:33:37Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-04-24T11:53:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4048#issuecomment-2827347090)

/remove-lifecycle stale

- 2025-04-24T11:53:33Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-07-23T12:03:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4048#issuecomment-3107596293)
- 2025-07-23T12:03:52Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-07-23T12:31:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4048#issuecomment-3107835756)

/remove-lifecycle stale

- 2025-07-23T12:32:00Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-10-21T13:07:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4048#issuecomment-3426545319)
- 2025-10-21T13:07:57Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-11-20T14:03:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4048#issuecomment-3558230781)
- 2025-11-20T14:03:18Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-12-20T14:10:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4048#issuecomment-3677850210)
- 2025-12-20T14:10:10Z · @k8s-ci-robot closed this (not_planned)
- 2025-12-20T14:10:11Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4048#issuecomment-3677850271)
