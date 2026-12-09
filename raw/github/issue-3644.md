---
kind: issue
number: 3644
title: "HierarchicalCohort: Support validations to avoid accidentaly Parent Cohort removal"
url: "https://github.com/kubernetes-sigs/kueue/issues/3644"
state: closed
state_reason: not_planned
author: "tenzen-y"
author_association: MEMBER
created: 2024-11-26T07:54:08Z
updated: 2026-02-20T14:31:23Z
closed: 2026-02-20T14:31:22Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["tenzen-y"]
mentioned: ["gabesaba", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 12
---

# Issue #3644: HierarchicalCohort: Support validations to avoid accidentaly Parent Cohort removal

## Description

**What would you like to be added**:
We would like to add a validation webhook for the Cohort deletion operation.
The validations verify if the Cohort is not referred to by other Cohorts as a parent.

**Why is this needed**:
Currently, cluster admins can remove the Cohort even if the Cohort is referred to in other Cohorts `.spec.parent` field.
However, the deletion operation is not appropriate. 
Ideally, the cluster admin should change the parent in the child Cohorts first before they remove the parent Cohort.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-11-26T07:54:08Z · @tenzen-y labels: added `kind/feature`

### 2024-11-26T07:54:24Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3644#issuecomment-2499908285)

/cc @mimowo @gabesaba

- 2025-02-24T08:32:14Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3644#issuecomment-2677725910)
- 2025-02-24T08:32:17Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-02-24T14:39:12Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3644#issuecomment-2678632765)

/remove-lifecycle stale

- 2025-02-24T14:39:14Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-05-25T14:53:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3644#issuecomment-2907872271)
- 2025-05-25T14:53:57Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-06-25T01:05:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3644#issuecomment-3002281299)
- 2025-06-25T01:05:52Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-06-25T05:51:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3644#issuecomment-3003423699)

/remove-lifecycle rotten

- 2025-06-25T05:51:46Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2025-09-23T06:36:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3644#issuecomment-3322619295)
- 2025-09-23T06:36:54Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-23T11:54:07Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3644#issuecomment-3323685148)

/remove-lifecycle stale

- 2025-09-23T11:54:09Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-12-22T12:44:08Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3644#issuecomment-3681960235)
- 2025-12-22T12:44:10Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-21T13:33:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3644#issuecomment-3778165051)
- 2026-01-21T13:33:37Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-02-20T14:31:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3644#issuecomment-3935222317)
- 2026-02-20T14:31:22Z · @k8s-ci-robot closed this (not_planned)
- 2026-02-20T14:31:23Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3644#issuecomment-3935223369)
