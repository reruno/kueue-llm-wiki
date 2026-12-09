---
kind: issue
number: 3106
title: "Support declarative API for validation rules for external admission checks"
url: "https://github.com/kubernetes-sigs/kueue/issues/3106"
state: closed
state_reason: not_planned
author: mimowo
author_association: MEMBER
created: 2024-09-20T13:17:12Z
updated: 2025-06-19T07:14:28Z
closed: 2025-06-19T07:14:27Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #3106: Support declarative API for validation rules for external admission checks

## Description

**What would you like to be added**:

We already have two validation rules for admission checks, used for the built-in ones:
- SingleInstance - means that only one instance of the AdmissionCheck can be specified for CQ
- FlavorIndependent - meaning that the AdmissionCheck can only be specified at the CQ level

Both of them are used currently for MultiKueue only.

**Why is this needed**:

To provide declarative validation of the AdmissionCheck configuration for the external AdmissionChecks.

This is a spin off from the discussion under https://github.com/kubernetes-sigs/kueue/issues/3094.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-09-20T13:17:12Z · @mimowo labels: added `kind/feature`
- 2024-09-20T13:17:40Z · @mimowo referenced in issue [#3094](https://github.com/kubernetes-sigs/kueue/issues/3094)
- 2024-10-28T17:13:52Z · @mimowo referenced in PR [#3320](https://github.com/kubernetes-sigs/kueue/pull/3320)
- 2024-12-19T13:29:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3106#issuecomment-2553985170)
- 2024-12-19T13:29:54Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-01-18T14:01:08Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3106#issuecomment-2599728214)
- 2025-01-18T14:01:10Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-01-20T06:15:12Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3106#issuecomment-2601455740)

This is still under discussions.
/remove-lifecycle rotten

- 2025-01-20T06:15:13Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2025-04-20T07:05:40Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3106#issuecomment-2817033516)
- 2025-04-20T07:05:42Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-05-20T07:07:38Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3106#issuecomment-2893208588)
- 2025-05-20T07:07:40Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-06-19T07:14:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3106#issuecomment-2986956441)
- 2025-06-19T07:14:27Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3106#issuecomment-2986957225)
- 2025-06-19T07:14:27Z · @k8s-ci-robot closed this (not_planned)
