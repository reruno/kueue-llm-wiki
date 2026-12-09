---
kind: issue
number: 8855
title: "☂️ Review the state of feature gates and drop those no longer needed for 0.17"
url: "https://github.com/kubernetes-sigs/kueue/issues/8855"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-01-28T12:59:30Z
updated: 2026-03-05T13:57:40Z
closed: 2026-03-05T13:57:39Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["kannon92"]
participants: ["kannon92", "mbobrovskyi", "mimowo", "mykysha", "tenzen-y"]
mentioned: ["amy", "gabesaba", "kannon92", "mimowo", "mwysokin", "mykysha", "pannagarao", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 22
---

# Issue #8855: ☂️ Review the state of feature gates and drop those no longer needed for 0.17

## Description

**What would you like to be cleaned**:

We have quite a few feature gates which accumulated over time, some could already be graduated or dropped.

Probably (let's see if there is a veto)
- drop TASProfileLeastFreeCapacity
- GA LendingLimit
- GA PrioritySortingWithinCohort
- GA SanitizePodSets 
- GA PropagateBatchJobLabelsToWorkload 
- drop MultiKueueAllowInsecureKubeconfigs (or at least mark as deprecated clearly)

Let me know if you see other candidates for 0.17 or 0.18

**Why is this needed**:

To keep the code as simple as possible, but no more. so let me know if you are using some of the feature gates, then we can defer the graduation / drop in time.

## Timeline

- 2026-01-28T12:59:31Z · @mimowo labels: added `kind/cleanup`
- 2026-01-28T12:59:47Z · @mimowo changed the title from "Review the state of feature gates and drop those no longer needed for 0.17"
- 2026-01-28T13:00:03Z · @mimowo referenced in issue [#8829](https://github.com/kubernetes-sigs/kueue/issues/8829)

### 2026-01-28T13:07:27Z · @mykysha commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8855#issuecomment-3811209242)

/assign

- 2026-01-28T13:07:30Z · @k8s-ci-robot assigned @mykysha

### 2026-01-28T13:11:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8855#issuecomment-3811225649)

cc @kannon92 @mwysokin

### 2026-01-28T13:12:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8855#issuecomment-3811230612)

cc @amy

### 2026-01-28T13:12:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8855#issuecomment-3811232086)

cc @tenzen-y @gabesaba

### 2026-01-28T14:03:14Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8855#issuecomment-3811499174)

For our operator we don't allow people to set feature gates because we realized that eventually they would be removed.

I have no issues with removing any of these features gates.

### 2026-01-28T16:49:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8855#issuecomment-3812483101)

@mimowo what about promoting `MultiKueueBatchJobWithManagedBy` to GA? The JobManagedBy K8s feature has already enabled by default in all Kueue supporting K8s versions (v1.32 - v1.35).

https://kubernetes.io/docs/reference/command-line-tools-reference/feature-gates/#:~:text=1.31-,JobManagedBy,%E2%80%93,-JobPodReplacementPolicy

### 2026-01-29T13:27:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8855#issuecomment-3817695963)

+1, I think we are ready, cc @kannon92

- 2026-01-29T15:14:01Z · @mimowo referenced in issue [#4255](https://github.com/kubernetes-sigs/kueue/issues/4255)
- 2026-01-29T21:43:00Z · @kannon92 referenced in PR [#8876](https://github.com/kubernetes-sigs/kueue/pull/8876)
- 2026-01-29T22:10:53Z · @kannon92 referenced in PR [#8877](https://github.com/kubernetes-sigs/kueue/pull/8877)

### 2026-02-12T21:08:39Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8855#issuecomment-3893400550)

- [x] drop TASProfileLeastFreeCapacity: https://github.com/kubernetes-sigs/kueue/pull/9298
- [x] GA LendingLimit: https://github.com/kubernetes-sigs/kueue/pull/9258
- [x] GA SanitizePodSets: https://github.com/kubernetes-sigs/kueue/pull/9260
- [x] GA PropagateBatchJobLabelsToWorkload
- [x] GA MultiKueueBatchJobWithManagedBy
- [x] GA HierarchicalCohorts: https://github.com/kubernetes-sigs/kueue/pull/9618
- [x] GA LocalQueueDefaulting: https://github.com/kubernetes-sigs/kueue/pull/9299
- [x] GA ObjectRetentionPolicies: https://github.com/kubernetes-sigs/kueue/pull/9300
- 2026-02-15T20:12:41Z · @kannon92 referenced in PR [#9258](https://github.com/kubernetes-sigs/kueue/pull/9258)
- 2026-02-15T20:23:30Z · @kannon92 referenced in PR [#9259](https://github.com/kubernetes-sigs/kueue/pull/9259)

### 2026-02-16T11:20:00Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8855#issuecomment-3907914673)

@mimowo @gabesaba I'd like to propose HierarchicalCohorts, LocalQueueDefaulting, and ObjectRetentionPolicies GA graduations as well.
Any thoughts?

### 2026-02-16T11:40:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8855#issuecomment-3908009251)

sgtm, I see no concerns about graduating these features as well

### 2026-02-16T13:52:32Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8855#issuecomment-3908615251)

> [@mimowo](https://github.com/mimowo) [@gabesaba](https://github.com/gabesaba) I'd like to propose HierarchicalCohorts, LocalQueueDefaulting, and ObjectRetentionPolicies GA graduations as well. Any thoughts?

Let's do that as dedicated issues for each feature.

I'd like to leave this issue as dropping feature gates or deprecations.

### 2026-02-16T13:53:07Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8855#issuecomment-3908617873)

Based on https://github.com/kubernetes-sigs/kueue/issues/9289, I think we will not drop MultiKueueAllowInsecureKubeconfigs.

- 2026-02-16T13:56:12Z · @kannon92 referenced in PR [#9260](https://github.com/kubernetes-sigs/kueue/pull/9260)

### 2026-02-16T14:02:10Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8855#issuecomment-3908659995)

> > [@mimowo](https://github.com/mimowo) [@gabesaba](https://github.com/gabesaba) I'd like to propose HierarchicalCohorts, LocalQueueDefaulting, and ObjectRetentionPolicies GA graduations as well. Any thoughts?
> 
> Let's do that as dedicated issues for each feature.
> 
> I'd like to leave this issue as dropping feature gates or deprecations.

This is an umbrella issue for 0.17 and 0.18. So, if anyone take each graduation, they can open a dedicated issue.

- 2026-02-16T16:28:39Z · @kannon92 referenced in PR [#9297](https://github.com/kubernetes-sigs/kueue/pull/9297)

### 2026-02-16T16:29:04Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8855#issuecomment-3909423661)

> Based on [#9289](https://github.com/kubernetes-sigs/kueue/issues/9289), I think we will not drop MultiKueueAllowInsecureKubeconfigs.

On second thought the main ask is to mark the feature gate as deprecated. https://github.com/kubernetes-sigs/kueue/pull/9297

### 2026-02-16T16:36:30Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8855#issuecomment-3909477224)

> On second thought the main ask is to mark the feature gate as deprecated. https://github.com/kubernetes-sigs/kueue/pull/9297

Yes, let's start here as we don't fully know if this is needed for dev envs or not https://github.com/kubernetes-sigs/kueue/issues/9289. We don't need to rush, deprecating for now is enough, and we will drop when we can have the dev setup working without it.

### 2026-02-16T16:47:40Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8855#issuecomment-3909526090)

> > Based on [#9289](https://github.com/kubernetes-sigs/kueue/issues/9289), I think we will not drop MultiKueueAllowInsecureKubeconfigs.
> 
> On second thought the main ask is to mark the feature gate as deprecated. https://github.com/kubernetes-sigs/kueue/pull/9297

+1 on deprecation as starting point.

- 2026-02-16T20:59:21Z · @kannon92 referenced in PR [#9298](https://github.com/kubernetes-sigs/kueue/pull/9298)
- 2026-02-16T21:30:01Z · @kannon92 referenced in PR [#9299](https://github.com/kubernetes-sigs/kueue/pull/9299)

### 2026-03-04T11:56:29Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8855#issuecomment-3997080453)

@kannon92 can I assign this issue to you?

### 2026-03-04T18:14:27Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8855#issuecomment-3999282231)

Once https://github.com/kubernetes-sigs/kueue/pull/9618 merges, we should be good to close this one out.

### 2026-03-05T06:08:14Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8855#issuecomment-4002481746)

/unassign @mykysha

- 2026-03-05T06:08:16Z · @k8s-ci-robot unassigned @mykysha

### 2026-03-05T06:08:36Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8855#issuecomment-4002483616)

/assign @kannon92

- 2026-03-05T06:08:38Z · @k8s-ci-robot assigned @kannon92

### 2026-03-05T13:57:33Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8855#issuecomment-4005243839)

Thank you @PannagaRao for finishing this off.

/close

- 2026-03-05T13:57:39Z · @k8s-ci-robot closed this (completed)
- 2026-03-05T13:57:40Z · @k8s-ci-robot (bot): @kannon92: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8855#issuecomment-4005244575)
