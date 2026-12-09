---
kind: issue
number: 4238
title: "Prepare the FlavorFungibility feature to graduate to GA"
url: "https://github.com/kubernetes-sigs/kueue/issues/4238"
state: closed
state_reason: not_planned
author: mimowo
author_association: MEMBER
created: 2025-02-12T09:32:32Z
updated: 2026-11-21T14:03:30Z
closed: 2026-01-16T20:18:21Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: ["YevheniiOrlovEngineering"]
participants: ["gabesaba", "mimowo", "tenzen-y", "YevheniiOrlovEngineering"]
mentioned: ["gabesaba", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 14
---

# Issue #4238: Prepare the FlavorFungibility feature to graduate to GA

## Description

**What would you like to be added**:

To prepare the feature graduation to GA, and potentially move on with the graduation.

KEP for reference: https://github.com/kubernetes-sigs/kueue/blob/main/keps/582-preempt-based-on-flavor-order/README.md

I'm not aware of blockers for the graduation, but let's start with KEP refresh.  Unfortunately there are no clear graduation criteria. 

**Why is this needed**:

- to eliminate the code complication related to maintaining two paths in code
- to build trust to users of the feature that it can be relied on
- to build trust to the users of Kueue by showing that features graduate to GA eventually
  

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-02-12T09:32:32Z · @mimowo labels: added `kind/feature`

### 2025-02-12T13:23:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4238#issuecomment-2653703841)

+1

### 2025-02-18T13:30:26Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4238#issuecomment-2665725687)

Should we wait until the dust settles in #3948 before promoting this to GA? FlavorFungibility will be impacted by its fix, as borrowing/preemption will no longer be a binary signal, but perhaps an integer - e.g. at how many levels in the CohortTree do we have to borrow; from which level is reclaim possible (more distant reclaim better, as it is not impacting more local Cohort Subtrees)

OTOH, the semantics are still the same - we _may_ try to find a better flavor if FlavorFungibility defines this policy. Though the definition of "better" is more complicated

### 2025-02-18T14:22:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4238#issuecomment-2665862632)

> Should we wait until the dust settles in [#3948](https://github.com/kubernetes-sigs/kueue/issues/3948) before promoting this to GA? FlavorFungibility will be impacted by its fix, as borrowing/preemption will no longer be a binary signal, but perhaps an integer - e.g. at how many levels in the CohortTree do we have to borrow; from which level is reclaim possible (more distant reclaim better, as it is not impacting more local Cohort Subtrees)
> 
> OTOH, the semantics are still the same - we _may_ try to find a better flavor if FlavorFungibility defines this policy. Though the definition of "better" is more complicated

Does that mean we keep holding with the Beta stage until https://github.com/kubernetes-sigs/kueue/pull/4165 is merged?
In that case, that sounds reasonable.

### 2025-02-18T14:42:32Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4238#issuecomment-2665918454)

> > Should we wait until the dust settles in [#3948](https://github.com/kubernetes-sigs/kueue/issues/3948) before promoting this to GA? FlavorFungibility will be impacted by its fix, as borrowing/preemption will no longer be a binary signal, but perhaps an integer - e.g. at how many levels in the CohortTree do we have to borrow; from which level is reclaim possible (more distant reclaim better, as it is not impacting more local Cohort Subtrees)
> > OTOH, the semantics are still the same - we _may_ try to find a better flavor if FlavorFungibility defines this policy. Though the definition of "better" is more complicated
> 
> Does that mean we keep holding with the Beta stage until [#4165](https://github.com/kubernetes-sigs/kueue/pull/4165) is merged? In that case, that sounds reasonable.

Until #3948 is fixed, as it is slightly different issue - though related

### 2025-02-18T15:19:22Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4238#issuecomment-2666025487)

> > > Should we wait until the dust settles in [#3948](https://github.com/kubernetes-sigs/kueue/issues/3948) before promoting this to GA? FlavorFungibility will be impacted by its fix, as borrowing/preemption will no longer be a binary signal, but perhaps an integer - e.g. at how many levels in the CohortTree do we have to borrow; from which level is reclaim possible (more distant reclaim better, as it is not impacting more local Cohort Subtrees)
> > > OTOH, the semantics are still the same - we _may_ try to find a better flavor if FlavorFungibility defines this policy. Though the definition of "better" is more complicated
> > 
> > 
> > Does that mean we keep holding with the Beta stage until [#4165](https://github.com/kubernetes-sigs/kueue/pull/4165) is merged? In that case, that sounds reasonable.
> 
> Until [#3948](https://github.com/kubernetes-sigs/kueue/issues/3948) is fixed, as it is slightly different issue - though related

Oh, that's right. Thank you for pointing it out. I guess that we can graduate FlavorFungibility once HierarchyCohort to Beta. Because we can assume to graduate HierarchyCohort to Beta once we support combinations between HierarchyCohort and other Beta or GA features.

- 2025-05-19T16:09:37Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4238#issuecomment-2891569533)
- 2025-05-19T16:09:40Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-20T08:53:27Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4238#issuecomment-2893529472)

/remove-lifecycle stale

> Should we wait until the dust settles in [#3948](https://github.com/kubernetes-sigs/kueue/issues/3948) before promoting this to GA? FlavorFungibility will be impacted by its fix, as borrowing/preemption will no longer be a binary signal, but perhaps an integer - e.g. at how many levels in the CohortTree do we have to borrow; from which level is reclaim possible (more distant reclaim better, as it is not impacting more local Cohort Subtrees)

This still needs some thought, about how we will handle FlavorFungibility in the hierarchical case, after fixing #3948

- 2025-05-20T08:53:29Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-08-18T09:02:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4238#issuecomment-3195784787)
- 2025-08-18T09:02:56Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-08-19T18:55:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4238#issuecomment-3201871024)

/remove-lifecycle stale

- 2025-08-19T18:55:08Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-11-17T19:35:13Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4238#issuecomment-3543543936)
- 2025-11-17T19:35:15Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-12-17T19:45:04Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4238#issuecomment-3666885705)
- 2025-12-17T19:45:06Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-01-16T20:18:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4238#issuecomment-3761655237)
- 2026-01-16T20:18:21Z · @k8s-ci-robot closed this (not_planned)
- 2026-01-16T20:18:22Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4238#issuecomment-3761655557)

### 2026-11-21T14:03:28Z · @YevheniiOrlovEngineering commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4238#issuecomment-7063787354)

@mimowo @tenzen-y @gabesaba I'd like to pick this up. The two blockers above look resolved: #3948 is fixed, and HierarchicalCohorts has graduated.

I'd do it in two PRs: first fill in the KEP's graduation criteria and history, then lock the gate and remove the old code path.

Could one of you reopen this? Happy to start with the KEP update if that works for you.

/assign

- 2026-11-21T14:03:30Z · @kubernetes-prow assigned @YevheniiOrlovEngineering
