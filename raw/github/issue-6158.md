---
kind: issue
number: 6158
title: "Replace using SSA with Patch for all Workload requests"
url: "https://github.com/kubernetes-sigs/kueue/issues/6158"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-07-24T07:51:11Z
updated: 2025-10-02T08:50:57Z
closed: 2025-10-02T08:50:57Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mszadkow"]
participants: ["mbobrovskyi", "mimowo", "mszadkow", "tenzen-y"]
mentioned: ["mbobrovskyi", "mimowo", "mszadkow", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7053]
reactions: 1
comments: 5
---

# Issue #6158: Replace using SSA with Patch for all Workload requests

## Description

**What would you like to be cleaned**:

Replace SSA with Patch for all modifications on the Workload objects.

**Why is this needed**:

1. It causes this bug: https://github.com/kubernetes-sigs/kueue/issues/3540 (the upstream [issue](https://github.com/kubernetes/kubernetes/issues/113482) is unsolved for 3 years and unlikely to be solved any time soon)
2. It makes some features harder than expected, for example MultiKueue clearing of nominatedClusterNames field. This field is expected to be set by external controller, and so Kueue cannot clear it on eviction, or when setting clusterName using SSA. Ticketed under: https://github.com/kubernetes-sigs/kueue/issues/6185

## Timeline

- 2025-07-24T07:51:12Z · @mimowo labels: added `kind/cleanup`

### 2025-07-24T07:54:58Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6158#issuecomment-3112448262)

cc @tenzen-y wdyt? Maybe it would even be an option for 0.13, maybe behind a feature gate?

Patch is a very stable k8s mechanism, so I don't expect issues. We just need to make sure to pass the fieldManager, but it is possible. For admission we also currently use strict=true, so I don't think it will matter for performance or correctness.

@mbobrovskyi @mszadkow

- 2025-07-24T08:30:56Z · @mimowo referenced in issue [#3540](https://github.com/kubernetes-sigs/kueue/issues/3540)
- 2025-07-24T17:48:02Z · @mimowo referenced in PR [#5782](https://github.com/kubernetes-sigs/kueue/pull/5782)

### 2025-07-29T08:41:19Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6158#issuecomment-3131315848)

/assign @mszadkow

- 2025-07-29T08:41:22Z · @k8s-ci-robot assigned @mszadkow
- 2025-07-31T15:04:11Z · @mimowo referenced in PR [#6322](https://github.com/kubernetes-sigs/kueue/pull/6322)
- 2025-08-11T11:54:19Z · @mimowo referenced in issue [#6498](https://github.com/kubernetes-sigs/kueue/issues/6498)
- 2025-08-25T07:53:30Z · @mszadkow referenced in PR [#6162](https://github.com/kubernetes-sigs/kueue/pull/6162)
- 2025-09-08T06:40:25Z · @mszadkow referenced in PR [#6739](https://github.com/kubernetes-sigs/kueue/pull/6739)
- 2025-09-09T08:19:48Z · @mszadkow referenced in PR [#6765](https://github.com/kubernetes-sigs/kueue/pull/6765)
- 2025-09-10T10:27:28Z · @mszadkow referenced in PR [#6778](https://github.com/kubernetes-sigs/kueue/pull/6778)
- 2025-09-10T19:11:37Z · @mszadkow referenced in PR [#6787](https://github.com/kubernetes-sigs/kueue/pull/6787)
- 2025-09-11T09:22:22Z · @mszadkow referenced in PR [#6792](https://github.com/kubernetes-sigs/kueue/pull/6792)
- 2025-09-12T12:10:43Z · @mszadkow referenced in PR [#6805](https://github.com/kubernetes-sigs/kueue/pull/6805)
- 2025-09-15T11:24:04Z · @mszadkow referenced in PR [#6842](https://github.com/kubernetes-sigs/kueue/pull/6842)
- 2025-09-17T05:27:07Z · @mbobrovskyi referenced in PR [#6823](https://github.com/kubernetes-sigs/kueue/pull/6823)
- 2025-09-18T11:00:44Z · @mszadkow referenced in PR [#6910](https://github.com/kubernetes-sigs/kueue/pull/6910)
- 2025-09-23T09:30:04Z · @mszadkow referenced in PR [#6954](https://github.com/kubernetes-sigs/kueue/pull/6954)
- 2025-09-23T09:44:53Z · @mszadkow referenced in PR [#6955](https://github.com/kubernetes-sigs/kueue/pull/6955)

### 2025-09-23T12:11:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6158#issuecomment-3323745216)

> Patch is a very stable k8s mechanism, so I don't expect issues. We just need to make sure to pass the fieldManager, but it is possible. For admission we also currently use strict=true, so I don't think it will matter for performance or correctness.

Thank you for moving this forward > @mimowo @mbobrovskyi @mszadkow 
I'm ok with introducing the switch for PATCH operation.

But, recently, k/k tries to improve SSA mechanism. So, if the operation seems to improve and resolve our problems, let's revisit the SSA status updates. I guess that the core problem is that we don't use ApplyConfiguration, then use the typed Object.

### 2025-09-23T12:20:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6158#issuecomment-3323778673)

> But, recently, k/k tries to improve SSA mechanism. 

Do you have some issue tracking the effort? This upstream [issue](https://github.com/kubernetes/kubernetes/issues/113482) was open in 2022 and has not comments for a year, but maybe there is another issue tracking the recent efforts.

### 2025-09-23T12:25:16Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6158#issuecomment-3323795602)

> > But, recently, k/k tries to improve SSA mechanism.
> 
> Do you have some issue tracking the effort? This upstream [issue](https://github.com/kubernetes/kubernetes/issues/113482) was open in 2022 and has not comments for a year, but maybe there is another issue tracking the recent efforts.

I didn't point the specific one. For example, k/k introduced the interface for ApplyConfiguration in v1.34 so that the external library (e.g., controller-runtime) can correctly handle Apply operation.
So, I am expecting that the improvement will come in steps.

- 2025-09-23T13:51:57Z · @mszadkow referenced in PR [#6962](https://github.com/kubernetes-sigs/kueue/pull/6962)
- 2025-09-24T15:38:52Z · @mbobrovskyi referenced in PR [#6995](https://github.com/kubernetes-sigs/kueue/pull/6995)
- 2025-09-29T13:29:05Z · @mszadkow referenced in PR [#7053](https://github.com/kubernetes-sigs/kueue/pull/7053)
- 2025-10-01T15:24:47Z · @mimowo referenced in kubernetes/kubernetes issue [#113482](https://github.com/kubernetes/kubernetes/issues/113482)
- 2025-10-02T07:12:00Z · @mimowo referenced in issue [#7035](https://github.com/kubernetes-sigs/kueue/issues/7035)
- 2025-10-02T08:50:58Z · @k8s-ci-robot closed this (completed)
