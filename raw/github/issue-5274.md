---
kind: issue
number: 5274
title: "Dedicated preemption policy for cross-cohort reclamation"
url: "https://github.com/kubernetes-sigs/kueue/issues/5274"
state: closed
state_reason: not_planned
author: "qti-haeyoon"
author_association: CONTRIBUTOR
created: 2025-05-19T05:29:35Z
updated: 2025-10-16T07:14:52Z
closed: 2025-10-16T07:14:51Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["qti-haeyoon"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #5274: Dedicated preemption policy for cross-cohort reclamation

## Description

**What would you like to be added**:
It would be nice if we can specify separated preemption policy that should be applied for cross-cohort reclamation when using hierarchical cohort. Currently, as stated in [KEP](https://github.com/kubernetes-sigs/kueue/tree/main/keps/79-hierarchical-cohorts#proposal), reclamation happens among the whole cohort structure.

**Why is this needed**:
Users may need to specify different reclamation policy for cross-cohort reclamation when using hierarchical cohort to manage multiple teams. For example, within a team, users may want `reclaimWithinCohort: LowerPriority` so that reclamation happens based on priority. However, when it comes to reclaiming their resources used by other teams, they may want `reclaimWithinCohort: Any` to reclaim regardless of priority because they do not care about priority of other teams.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-05-19T05:29:37Z · @qti-haeyoon labels: added `kind/feature`
- 2025-08-17T05:54:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5274#issuecomment-3194152739)
- 2025-08-17T05:54:54Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-09-16T06:54:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5274#issuecomment-3295978386)
- 2025-09-16T06:54:41Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-10-16T07:14:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5274#issuecomment-3409498980)
- 2025-10-16T07:14:51Z · @k8s-ci-robot closed this (not_planned)
- 2025-10-16T07:14:52Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5274#issuecomment-3409499348)
