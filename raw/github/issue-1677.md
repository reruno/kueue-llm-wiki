---
kind: issue
number: 1677
title: "Ability to defer preemption when using admission checks"
url: "https://github.com/kubernetes-sigs/kueue/issues/1677"
state: closed
state_reason: not_planned
author: alculquicondor
author_association: MEMBER
created: 2024-01-31T17:48:21Z
updated: 2025-03-28T09:25:20Z
closed: 2025-03-28T09:25:18Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["alculquicondor", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 11
---

# Issue #1677: Ability to defer preemption when using admission checks

## Description

**What would you like to be added**:

The ability for an admission check to influence when preemptions happen (anytime vs after the check has passed).

**Why is this needed**:

It might be useful if an admission check could take a long time to be satisfied, so that preempting early is not very useful.
However, it's unclear whether the usefulness of this feature outweights the complexity of moving the preemption logic outside of the admission loop. Especially as we start thinking of #62 and #998. 

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-01-31T17:48:21Z · @alculquicondor labels: added `kind/feature`
- 2024-01-31T17:48:35Z · @alculquicondor referenced in issue [#993](https://github.com/kubernetes-sigs/kueue/issues/993)
- 2024-01-31T17:49:34Z · @alculquicondor referenced in PR [#1178](https://github.com/kubernetes-sigs/kueue/pull/1178)
- 2024-02-05T10:09:21Z · @trasc referenced in PR [#1113](https://github.com/kubernetes-sigs/kueue/pull/1113)
- 2024-04-30T18:23:42Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1677#issuecomment-2086427280)
- 2024-04-30T18:23:44Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-05-01T04:10:49Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1677#issuecomment-2087947585)

/remove-lifecycle stale

- 2024-05-01T04:10:51Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-07-30T04:39:10Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1677#issuecomment-2257446854)
- 2024-07-30T04:39:13Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-07-31T04:45:12Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1677#issuecomment-2259633986)

/remove-lifecycle stale

- 2024-07-31T04:45:13Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-10-29T05:46:12Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1677#issuecomment-2443270409)
- 2024-10-29T05:46:14Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-10-29T07:41:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1677#issuecomment-2443470504)

/remove-lifecycle stale

- 2024-10-29T07:41:52Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-01-27T08:02:49Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1677#issuecomment-2615065231)
- 2025-01-27T08:02:52Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-02-26T08:44:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1677#issuecomment-2684301009)
- 2025-02-26T08:44:17Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-02-26T08:50:40Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1677#issuecomment-2684314931)

/remove-lifecycle stale

- 2025-03-28T09:25:13Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/1677#issuecomment-2760686555)
- 2025-03-28T09:25:18Z · @k8s-ci-robot closed this (not_planned)
- 2025-03-28T09:25:19Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/1677#issuecomment-2760686817)
