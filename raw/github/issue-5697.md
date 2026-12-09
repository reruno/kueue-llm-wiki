---
kind: issue
number: 5697
title: "Doc: Add schedulingStats"
url: "https://github.com/kubernetes-sigs/kueue/issues/5697"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-06-20T13:02:03Z
updated: 2026-08-31T08:32:11Z
closed: 2026-08-31T08:32:11Z
labels: ["kind/documentation"]
milestone: null
assignees: []
participants: ["krabiswabbie", "mimowo", "tenzen-y"]
mentioned: ["mbobrovskyi", "mimowo", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [11930]
reactions: 0
comments: 16
---

# Issue #5697: Doc: Add schedulingStats

## Description

**What would you like to be added**:

I would like to add the documentation for `schedulingStats` Workload Status: https://github.com/kubernetes-sigs/kueue/blob/f49944e3eda5e43dafb9ac6db6bfec458a2be05d/apis/kueue/v1beta1/workload_types.go#L410

I think a better place is https://kueue.sigs.k8s.io/docs/concepts/workload/

**Why is this needed**:

All features must be described in the documentation.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-06-20T13:02:04Z · @tenzen-y labels: added `kind/feature`

### 2025-06-20T13:02:24Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5697#issuecomment-2991533786)

/remove-kind feature
/kind documentation

- 2025-06-20T13:02:27Z · @k8s-ci-robot labels: added `kind/documentation`; removed `kind/feature`

### 2025-06-20T13:02:39Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5697#issuecomment-2991534517)

cc @mimowo @mszadkow @mbobrovskyi

### 2025-06-20T13:05:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5697#issuecomment-2991548828)

Do we need to document Workload fields? I would prefer not need to do it. Documenting every workload API field is a lot of work.

I think some API comments to the fields should be enough for knowledgeable admins.

### 2025-06-20T13:12:00Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5697#issuecomment-2991580111)

> Do we need to document Workload fields? I would prefer not need to do it. Documenting every workload API field is a lot of work.
> 
> I think some API comments to the fields should be enough for knowledgeable admins.

I would like to offer to add documentation for this.
Indeed, we already have doc to describe for how to observe the requeueState.

This `schedulingStats` has a bit of complicated features. So, we can describe the mechanism.
The API comment will not reveal the mechanism depending on the `schedulingStats` field.

### 2025-06-20T13:16:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5697#issuecomment-2991604062)

Ok, I don't have a strong view but I would prefer to keep the docs user oriented and mostly focused on the user facing APIs. 

Workload officially is not a user facing API, but I agree some users need to know it to operate Kueue. So maybe we need some section in the docs like "Internal Workload API". 

The field was added to be able to track the information needed for the metrics, so I think the main thing is to make sure the metrics are documented.

### 2025-06-20T14:50:45Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5697#issuecomment-2991919540)

> Ok, I don't have a strong view but I would prefer to keep the docs user oriented and mostly focused on the user facing APIs.
> 
> Workload officially is not a user facing API, but I agree some users need to know it to operate Kueue. So maybe we need some section in the docs like "Internal Workload API".
> 
> The field was added to be able to track the information needed for the metrics, so I think the main thing is to make sure the metrics are documented.

I think that Workload is also user facing. We have 2 type of users, admins and batch users.
And, admins should know Workload API concept and functionalities to leverage all Kueue features.

Additionally, we already have https://kueue.sigs.k8s.io/docs/concepts/workload/ page which allows us to describe the Workload description. So, I think we can keep using this page.

### 2025-06-20T15:09:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5697#issuecomment-2991974265)

I see, ok let's add a section in  https://kueue.sigs.k8s.io/docs/concepts/workload/

### 2025-06-20T15:17:12Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5697#issuecomment-2992003664)

> I see, ok let's add a section in https://kueue.sigs.k8s.io/docs/concepts/workload/

SGTM, thanks

- 2025-09-18T15:53:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5697#issuecomment-3308263690)
- 2025-09-18T15:53:50Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-18T15:58:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5697#issuecomment-3308284765)

/remove-lifecycle stale

- 2025-09-18T15:58:16Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-12-17T16:43:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5697#issuecomment-3666209799)
- 2025-12-17T16:43:07Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-16T17:38:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5697#issuecomment-3761108365)
- 2026-01-16T17:38:19Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-01-16T17:42:29Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5697#issuecomment-3761121325)

/remove-lifecycle rotten

- 2026-01-16T17:42:32Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-04-16T17:52:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5697#issuecomment-4262271789)
- 2026-04-16T17:52:55Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-16T18:18:55Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5697#issuecomment-4262425144)

/remove-lifecycle stale

- 2026-04-16T18:18:57Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-06-03T09:43:00Z · @krabiswabbie commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5697#issuecomment-4611020290)

/assign
  
  Picking this up - will add a section to the Workload concepts page per the discussion above.

- 2026-06-04T06:13:12Z · @krabiswabbie referenced in PR [#11930](https://github.com/kubernetes-sigs/kueue/pull/11930)
- 2026-08-31T08:32:12Z · @kubernetes-prow closed this (completed)
