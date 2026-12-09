---
kind: issue
number: 4050
title: "RFE: kueue-viz: Display blocking mis-configuration errors so users can unlock their jobs"
url: "https://github.com/kubernetes-sigs/kueue/issues/4050"
state: closed
state_reason: not_planned
author: akram
author_association: MEMBER
created: 2025-01-24T04:05:13Z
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
comments: 10
---

# Issue #4050: RFE: kueue-viz: Display blocking mis-configuration errors so users can unlock their jobs

## Description

**What would you like to be added**:
Sometimes, misconfiguration issues are blocking jobs to be processed/admitted. Misconfiguration errors, like referencing a local queue that does not exist.
It could be interesting to have a view or notification or "mailbox like" view that shows the jobs or workloads that cannot be processed by kueue because of missing or incoherent configuration.

**Why is this needed**:
Sometimes users get stuck without seeing immediately why their workload is not processed. Having such a view will improve user experience.

**Completion requirements**:
This may require to grab statuses conditions for the different type of objects that participates to the admission of a job and if one in the chain is not satisfied, display it in the mis-configuration view.
That would be also interesting to ensure that statuses and conditions are consistent accros all kueue objects.
example of misconfiguration that can be tracked:
- job targeting non existing local queue
- local queue referencing non existing cluster queue
- no default resource flavour defined

This enhancement requires the following artifacts:

- [x] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-01-24T04:05:13Z · @akram labels: added `kind/feature`

### 2025-01-24T11:33:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4050#issuecomment-2612307319)

/kind dashboard

- 2025-01-24T11:33:24Z · @k8s-ci-robot labels: added `area/dashboard`
- 2025-04-24T11:33:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4050#issuecomment-2827297735)
- 2025-04-24T11:33:36Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-04-24T11:53:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4050#issuecomment-2827346405)

/remove-lifecycle stale

- 2025-04-24T11:53:16Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-07-23T12:03:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4050#issuecomment-3107596126)
- 2025-07-23T12:03:51Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-07-23T12:31:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4050#issuecomment-3107835198)

/remove-lifecycle stale

- 2025-07-23T12:31:56Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-07-23T12:32:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4050#issuecomment-3107838557)

/remove-lifecycle stale

- 2025-10-21T13:07:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4050#issuecomment-3426545359)
- 2025-10-21T13:07:58Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-11-20T14:03:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4050#issuecomment-3558230836)
- 2025-11-20T14:03:19Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-12-20T14:10:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4050#issuecomment-3677850220)
- 2025-12-20T14:10:10Z · @k8s-ci-robot closed this (not_planned)
- 2025-12-20T14:10:11Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4050#issuecomment-3677850266)
