---
kind: issue
number: 3759
title: "Support Hierarchical Cohorts with FairSharing"
url: "https://github.com/kubernetes-sigs/kueue/issues/3759"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-12-06T15:56:12Z
updated: 2025-03-21T09:36:33Z
closed: 2025-03-21T09:36:33Z
labels: ["kind/feature"]
milestone: null
assignees: ["gabesaba"]
participants: ["gabesaba", "mimowo"]
mentioned: ["gabesaba", "mwielgus", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4702]
reactions: 0
comments: 3
---

# Issue #3759: Support Hierarchical Cohorts with FairSharing

## Description

**What would you like to be added**:

Proper support for Hierarchical Cohorts with Fair Sharing. Determine what are the gaps to make it officially supported and implement the support.

**Why is this needed**:

Currently the behavior for combining Hierarchical Cohorts with FairSharing is undefined. See: https://github.com/kubernetes-sigs/kueue/blob/3edad2589255cb14a8ce3d69424f38edd8319876/apis/kueue/v1alpha1/cohort_types.go#L68-L70

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] Implementation
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-12-06T15:56:12Z · @mimowo labels: added `kind/feature`

### 2024-12-06T15:56:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3759#issuecomment-2523563267)

/assign @gabesaba 
tentatively
cc @mwielgus @mwysokin @tenzen-y

- 2024-12-06T15:56:39Z · @k8s-ci-robot assigned @gabesaba
- 2025-01-29T15:55:19Z · @gabesaba referenced in PR [#4097](https://github.com/kubernetes-sigs/kueue/pull/4097)
- 2025-01-30T10:47:19Z · @gabesaba referenced in issue [#3948](https://github.com/kubernetes-sigs/kueue/issues/3948)
- 2025-02-17T14:02:29Z · @gabesaba referenced in PR [#4288](https://github.com/kubernetes-sigs/kueue/pull/4288)
- 2025-02-19T10:37:42Z · @gabesaba referenced in PR [#4313](https://github.com/kubernetes-sigs/kueue/pull/4313)
- 2025-03-05T08:00:36Z · @gabesaba referenced in PR [#4493](https://github.com/kubernetes-sigs/kueue/pull/4493)
- 2025-03-05T08:29:04Z · @gabesaba referenced in PR [#4496](https://github.com/kubernetes-sigs/kueue/pull/4496)
- 2025-03-05T11:59:57Z · @gabesaba referenced in PR [#4503](https://github.com/kubernetes-sigs/kueue/pull/4503)
- 2025-03-06T16:01:59Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3759#issuecomment-2704272624)
- 2025-03-06T16:02:02Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-03-06T16:09:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3759#issuecomment-2704294471)

/remove-lifecycle stale

- 2025-03-06T16:09:42Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-03-11T11:06:15Z · @gabesaba referenced in issue [#4554](https://github.com/kubernetes-sigs/kueue/issues/4554)
- 2025-03-12T10:21:13Z · @gabesaba referenced in PR [#4564](https://github.com/kubernetes-sigs/kueue/pull/4564)
- 2025-03-12T15:09:52Z · @gabesaba referenced in PR [#4572](https://github.com/kubernetes-sigs/kueue/pull/4572)
- 2025-03-14T07:20:00Z · @gabesaba referenced in PR [#4602](https://github.com/kubernetes-sigs/kueue/pull/4602)
- 2025-03-14T08:00:15Z · @gabesaba referenced in PR [#4603](https://github.com/kubernetes-sigs/kueue/pull/4603)
- 2025-03-17T11:17:11Z · @gabesaba referenced in PR [#4647](https://github.com/kubernetes-sigs/kueue/pull/4647)
- 2025-03-19T17:26:58Z · @gabesaba referenced in PR [#4695](https://github.com/kubernetes-sigs/kueue/pull/4695)
- 2025-03-20T10:09:19Z · @gabesaba referenced in PR [#4702](https://github.com/kubernetes-sigs/kueue/pull/4702)
- 2025-03-21T09:36:33Z · @k8s-ci-robot closed this (completed)
- 2025-08-12T14:56:07Z · @gabesaba referenced in PR [#6555](https://github.com/kubernetes-sigs/kueue/pull/6555)
