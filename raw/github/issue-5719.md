---
kind: issue
number: 5719
title: "Alpha integration with prerelease of Kubeflow Trainer v2"
url: "https://github.com/kubernetes-sigs/kueue/issues/5719"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-06-23T10:56:39Z
updated: 2025-09-16T20:11:54Z
closed: 2025-09-16T19:12:12Z
labels: ["kind/feature"]
milestone: null
assignees: ["kaisoz"]
participants: ["andreyvelich", "kaisoz", "kannon92", "mimowo", "tenzen-y"]
mentioned: ["andreyvelich", "kaisoz", "kannon92", "mimowo", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6597]
reactions: 0
comments: 16
---

# Issue #5719: Alpha integration with prerelease of Kubeflow Trainer v2

## Description

**What would you like to be added**:

Currently, [Kubeflow Trainer v2 has prerelease](https://github.com/kubeflow/trainer/releases/tag/v2.0.0-rc.0), so it would be good to have an "alpha" integration to detect possible issues.

**Why is this needed**:

Short term to provide early feedback and make sure there are no roadblocks for the full integration in https://github.com/kubernetes-sigs/kueue/issues/3884

## Timeline

- 2025-06-23T10:56:40Z · @mimowo labels: added `kind/feature`

### 2025-06-23T10:57:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5719#issuecomment-2995960646)

cc @tenzen-y @andreyvelich @mwysokin

### 2025-06-23T10:58:13Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5719#issuecomment-2995962431)

This is duplicated with https://github.com/kubernetes-sigs/kueue/issues/3884

- 2025-06-23T10:59:22Z · @mimowo referenced in issue [#5713](https://github.com/kubernetes-sigs/kueue/issues/5713)

### 2025-06-23T11:01:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5719#issuecomment-2995971108)

> This is duplicated with https://github.com/kubernetes-sigs/kueue/issues/3884

I see, I'm ok to close then, but maybe we can rename as "Alpha integration with Kubeflow Trainer v2" using the pre-release for early feedback?

### 2025-06-23T11:01:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5719#issuecomment-2995971940)

/retitle Alpha integration with prerelease of Kubeflow Trainer v2

- 2025-06-23T11:01:37Z · @k8s-ci-robot changed the title from "Integration with Kubeflow Trainer v2"

### 2025-06-23T11:10:11Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5719#issuecomment-2995996540)

One big problem is that the TrainJob nodeSelector (`.spec.podSpecOverrides[*].nodeSelector`) and tolerarations (`.spec.podSpecOverrides[*].tolerations`) are immutable fields: https://github.com/kubeflow/trainer/blob/b71a69064fa033c2ca51f6a24dbe199b552cada9/pkg/apis/trainer/v1alpha1/trainjob_types.go#L113-L116

We need to relax this validation when TrainJob is suspended.

### 2025-06-23T11:19:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5719#issuecomment-2996024995)

Yes, so doing the Alpha integration may uncover more issues.

### 2025-06-23T11:22:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5719#issuecomment-2996036656)

> Yes, so doing the Alpha integration may uncover more issues.

Opened: https://github.com/kubeflow/trainer/issues/2679

### 2025-07-04T07:07:34Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5719#issuecomment-3034769940)

The v2.0.0-rc.1 has already been released which is Kueue compatible version.
Additonally, I confirmed that both Trainer v1 and v2 versions could be imported to the Kueue repository, together.

### 2025-07-04T08:41:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5719#issuecomment-3035004020)

Awesome, thank you!

### 2025-07-04T09:18:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5719#issuecomment-3035127630)

Are there any volunteers in the community to prototype the integration? The goal would be not necessarily to squeeze it into 0.13, but rather to discover any potential blockers for the integration.

### 2025-07-04T10:50:51Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5719#issuecomment-3035560865)

/assign

This one sounds interesting so I volunteer to work on it :)

- 2025-07-04T10:50:53Z · @k8s-ci-robot assigned @kaisoz

### 2025-07-04T17:25:23Z · @andreyvelich commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5719#issuecomment-3036927408)

Thank you for your help @kaisoz! FYI, the integration for TrainJob might look similar as for JobSet given that we use similar job conditions: https://github.com/kubernetes-sigs/kueue/tree/main/pkg/controller/jobs/jobset

### 2025-08-03T18:50:03Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5719#issuecomment-3148629313)

Is it not sufficient to use JobSet integration?

### 2025-08-04T06:08:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5719#issuecomment-3149246008)

First, to hide the technical detail of using JobSet by Trainer. 

However, there are also more pragmatic issues: 
1. MultiKueue support needs to create also other resources on the worker clusters which JobSet woudn't create 
2. There are issues synchronizing suspend on trainer and JobSet, which seems to go Trainer -> Jobset, but here we would need JobSet-> Trainer.

Actually I think @kaisoz performed already some experiments and hit issues due to (2.).

### 2025-08-04T15:38:37Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5719#issuecomment-3151276994)

@mimowo @kannon92 

Yes! The main problem is that the child Jobset is created by the TrainJob controller, so when the Jobset integration suspends the Jobset, the Trainer reconciles it back to align its suspend state with the TrainJob. This is effectively a blocker, so I started implementing a native TrainJob integration.

- 2025-08-10T03:04:05Z · @amy referenced in issue [#3884](https://github.com/kubernetes-sigs/kueue/issues/3884)
- 2025-08-17T22:34:18Z · @kaisoz referenced in PR [#6597](https://github.com/kubernetes-sigs/kueue/pull/6597)
- 2025-09-16T19:12:12Z · @k8s-ci-robot closed this (completed)

### 2025-09-16T20:11:54Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5719#issuecomment-3300203989)

Follow ups are tracked here: https://github.com/kubernetes-sigs/kueue/issues/6865
