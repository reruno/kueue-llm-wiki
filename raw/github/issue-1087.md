---
kind: issue
number: 1087
title: "A sample for out-of-tree integrations and a directory for experimental integrations"
url: "https://github.com/kubernetes-sigs/kueue/issues/1087"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-08-29T18:52:06Z
updated: 2024-03-27T14:40:21Z
closed: 2024-03-27T14:40:19Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["alculquicondor", "kerthcet", "tenzen-y"]
mentioned: ["alculquicondor", "kerthcet", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 13
---

# Issue #1087: A sample for out-of-tree integrations and a directory for experimental integrations

## Description

**What would you like to be added**:

A directory structure that allow us to host code for integrations with Kueue that are not part of the main binary.

**Why is this needed**:

This would allow:

- a sample for how to write out-of-tree integrations
- experimental integrations: integrations without long term support or that might otherwise have some caveats

A useful sample could be pod support using taints and tolerations. This is not a good candidate for long term support, as we already have a better mechanism using scheduling gates. But otherwise, the sample could be useful for users who can't upgrade to 1.27 yet.

## Timeline

- 2023-08-29T18:52:06Z · @alculquicondor labels: added `kind/feature`

### 2023-08-29T18:52:26Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1087#issuecomment-1697965429)

cc @tenzen-y @kerthcet 
Any concerns or ideas for interesting samples?

### 2023-08-29T19:21:13Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1087#issuecomment-1698002754)

Basically, this idea sounds good to me. However, I would suggest using a separate go module and establishing policies for maintenance. This means:

1. Using separate go module: I would like to avoid the experimental integrations as an obstacle to upgrading the main binary dependencies. In my experience, experimental codes are prone to abandonment, which can block improvement for the major features.
2. Establishing policies for maintenance: I would like to define the duration (maybe a year or 3 minor releases?) that we maintain the experimental integrations to avoid holding many non-maintained integrations. If the experimental integrations are used by many users, we can consolidate the experimental one with the main binary.

@alculquicondor WDYT?

- 2023-08-29T19:23:46Z · @alculquicondor referenced in PR [#1088](https://github.com/kubernetes-sigs/kueue/pull/1088)

### 2023-08-29T19:38:42Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1087#issuecomment-1698024148)

That's great feedback. I included it in the README in #1088

### 2023-08-30T03:58:31Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1087#issuecomment-1698451403)

Make sense to me to reduce the maintenance cost, also the stability. A general question is how to determine a job is in-tree or out-of-tree then, based on the popularity? 

And I think we may have to provide some test libraries for integration/e2e tests with kueue.

### 2023-08-30T12:32:32Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1087#issuecomment-1699082915)

> A general question is how to determine a job is in-tree or out-of-tree then, based on the popularity?

That could be one criteria. The other could be how long the contributor that is proposing it has been in the project. There should be some idea that they will help maintain the integration long term, for it to be in-tree.

> And I think we may have to provide some test libraries for integration/e2e tests with kueue.

I think they might be able to reuse the existing packages. But overall, we could allow code in the experimental directory to merge with much less testing. Maybe we can have a README for each folder similar to https://github.com/kubernetes-sigs/scheduler-plugins/blob/master/pkg/capacityscheduling/README.md

- 2023-08-31T19:57:00Z · @alculquicondor referenced in issue [#1092](https://github.com/kubernetes-sigs/kueue/issues/1092)
- 2024-01-27T07:43:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1087#issuecomment-1913057353)
- 2024-01-27T07:43:52Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-02-26T08:36:27Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1087#issuecomment-1963577103)
- 2024-02-26T08:36:29Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2024-03-27T09:24:18Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/1087#issuecomment-2022293926)
- 2024-03-27T09:24:21Z · @k8s-ci-robot closed this (not_planned)
- 2024-03-27T09:24:22Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/1087#issuecomment-2022294040)

### 2024-03-27T14:39:46Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1087#issuecomment-2022943760)

/reopen

- 2024-03-27T14:39:49Z · @k8s-ci-robot (bot): @alculquicondor: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1087#issuecomment-2022943909)
- 2024-03-27T14:39:49Z · @k8s-ci-robot reopened this

### 2024-03-27T14:40:14Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1087#issuecomment-2022944845)

We can consider this as completed by #1092.

/close

- 2024-03-27T14:40:19Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1087#issuecomment-2022945053)
- 2024-03-27T14:40:19Z · @k8s-ci-robot closed this (completed)
- 2025-03-21T14:12:30Z · @tenzen-y referenced in PR [#4727](https://github.com/kubernetes-sigs/kueue/pull/4727)
