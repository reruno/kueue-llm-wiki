---
kind: issue
number: 4046
title: "RFE: kueue-viz: Display \"Position in queue\" for workloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/4046"
state: closed
state_reason: not_planned
author: akram
author_association: MEMBER
created: 2025-01-24T03:24:26Z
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
reactions: 2
comments: 5
---

# Issue #4046: RFE: kueue-viz: Display "Position in queue" for workloads

## Description

**What would you like to be added**:
The `[kueuectl](https://kueue.sigs.k8s.io/docs/reference/kubectl-kueue/commands/kueuectl_list/kueuectl_list_workload/)` command has the ability to determine the `POSITION IN QUEUE` for workloads. It can be useful for user of kueue-viz to have this information.  

**Why is this needed**:
It can be useful for user of kueue-viz to have this information to have an approximation or vision of how long will it take for their workload to be run.

**Completion requirements**:
This requires to see how the `kueuectl list workload` works and get how it retrieves the information. If there is a inner API of kueue having the information, it should be used to avoid recoding it.

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-01-24T03:24:26Z · @akram labels: added `kind/feature`

### 2025-01-24T11:33:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4046#issuecomment-2612307722)

/kind dashboard

- 2025-01-24T11:33:37Z · @k8s-ci-robot labels: added `area/dashboard`
- 2025-04-24T12:34:15Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4046#issuecomment-2827457505)
- 2025-04-24T12:34:17Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-05-24T12:39:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4046#issuecomment-2906812090)
- 2025-05-24T12:39:56Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-06-25T02:05:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4046#issuecomment-3002356070)
- 2025-06-25T02:05:53Z · @k8s-ci-robot closed this (not_planned)
- 2025-06-25T02:05:54Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4046#issuecomment-3002356381)
