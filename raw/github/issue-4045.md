---
kind: issue
number: 4045
title: "RFE: kueue-viz: non cluster role requirement for kueue-viz"
url: "https://github.com/kubernetes-sigs/kueue/issues/4045"
state: closed
state_reason: not_planned
author: akram
author_association: MEMBER
created: 2025-01-24T03:18:07Z
updated: 2025-06-25T02:05:54Z
closed: 2025-06-25T02:05:53Z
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

# Issue #4045: RFE: kueue-viz: non cluster role requirement for kueue-viz

## Description

**What would you like to be added**:
Currently, kueue-viz [requires some cluster role level ](https://github.com/kubernetes-sigs/kueue/tree/main/cmd/experimental/kueue-viz#authorize) for the backed to retrieve objects statuses.

**Why is this needed**:
In some cases, users may want to install kueue-viz when they don't have cluster role privileges even if it is in a restricted view. For example, having the status only of their workloads and their local queue usage. 

**Completion requirements**:
This requires in the dynamic client to use non cluster calls, but namespaced calls instead and passing the current namespace of the user. Another way to explore, is for users having access to multiple namespaces but who does not have cluster role. This kind of situation is always problematic in terms of performances and it is preferable to have a user with cluster level privileges at this point. So, the propose solution must be discussed within and KEP.

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-01-24T03:18:07Z · @akram labels: added `kind/feature`

### 2025-01-24T11:33:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4045#issuecomment-2612308152)

/kind dashboard

- 2025-01-24T11:33:50Z · @k8s-ci-robot labels: added `area/dashboard`
- 2025-04-24T12:34:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4045#issuecomment-2827457567)
- 2025-04-24T12:34:19Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-05-24T12:39:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4045#issuecomment-2906812101)
- 2025-05-24T12:39:58Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-06-25T02:05:49Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4045#issuecomment-3002356105)
- 2025-06-25T02:05:53Z · @k8s-ci-robot closed this (not_planned)
- 2025-06-25T02:05:54Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4045#issuecomment-3002356398)
