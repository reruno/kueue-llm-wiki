---
kind: issue
number: 4049
title: "RFE: kueue-viz: Add some compiled historical observability metrics in kueue-viz"
url: "https://github.com/kubernetes-sigs/kueue/issues/4049"
state: closed
state_reason: not_planned
author: akram
author_association: MEMBER
created: 2025-01-24T03:56:00Z
updated: 2025-06-25T02:05:54Z
closed: 2025-06-25T02:05:54Z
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
comments: 5
---

# Issue #4049: RFE: kueue-viz: Add some compiled historical observability metrics in kueue-viz

## Description

**What would you like to be added**:
The current kueue-viz dashboard is more about having a live view on how kueue is behaving.
It could be interesting to have a few additional historical metrics:
- average wait time for jobs to get resources
- preemption rate per queue
- resource in contention per resource flavor
- most borrowed resource within cohort 

**Why is this needed**:
kueue admin or users may be interested in knowing how their kueue cluster is behaving with jobs and resources to anticipate peaks, loads or even provisioning of new resources.

**Completion requirements**:
The best way to store or compute these metrics could be with prometheus. But, if this is not not feasible, we may need to think about having a data storage beside the backend. 

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-01-24T03:56:00Z · @akram labels: added `kind/feature`
- 2025-01-24T07:33:24Z · @akram changed the title from "REF: kueue-viz: Add some compiled historical observability metrics in kueue-viz"

### 2025-01-24T11:33:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4049#issuecomment-2612307719)

/kind dashboard

- 2025-01-24T11:33:37Z · @k8s-ci-robot labels: added `area/dashboard`
- 2025-04-24T12:34:15Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4049#issuecomment-2827457480)
- 2025-04-24T12:34:17Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-05-24T12:39:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4049#issuecomment-2906812093)
- 2025-05-24T12:39:57Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-06-25T02:05:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4049#issuecomment-3002356175)
- 2025-06-25T02:05:54Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4049#issuecomment-3002356414)
- 2025-06-25T02:05:54Z · @k8s-ci-robot closed this (not_planned)
