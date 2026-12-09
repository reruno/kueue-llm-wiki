---
kind: issue
number: 8860
title: "TAS: support ResourceTransformations"
url: "https://github.com/kubernetes-sigs/kueue/issues/8860"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-01-28T15:34:55Z
updated: 2026-03-05T10:28:21Z
closed: 2026-03-05T10:28:21Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["mbobrovskyi", "sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8963]
reactions: 0
comments: 4
---

# Issue #8860: TAS: support ResourceTransformations

## Description

**What would you like to be added**:

I would like to be able to configure ResourceTransformations with custom "credits" resource, using ResourceGroups.

Currently, the credits approach, as detailed in https://github.com/kubernetes-sigs/kueue/issues/5877#issuecomment-3150075310 does not work with TAS.

This is because we assume TAS always has only one flavor: https://github.com/kubernetes-sigs/kueue/blob/51c7da0b46d40871677098cb3000630f0e3b39bb/pkg/scheduler/flavorassigner/tas_flavorassigner.go#L77

**Why is this needed**:

To enable putting one limit on all TPUs/GPUs across all flavors. For example, I may have 3 models of GPU, each with 50 quota, but I want to have a common cap that 100 GPUs might be used total.

## Timeline

- 2026-01-28T15:34:57Z · @mimowo labels: added `kind/feature`

### 2026-01-28T15:35:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8860#issuecomment-3812003512)

/assign 
tentatively

- 2026-01-28T15:35:12Z · @k8s-ci-robot assigned @mimowo

### 2026-01-28T16:55:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8860#issuecomment-3812537216)

Strongly +1!

- 2026-01-29T07:54:29Z · @mimowo referenced in issue [#8829](https://github.com/kubernetes-sigs/kueue/issues/8829)

### 2026-01-29T10:45:26Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8860#issuecomment-3816877273)

/assign @mbobrovskyi 
transferring assignment to Mike who agreed to take it
/unassign

- 2026-01-29T10:45:27Z · @k8s-ci-robot unassigned @mimowo
- 2026-01-29T10:45:29Z · @k8s-ci-robot assigned @mbobrovskyi

### 2026-01-29T10:47:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8860#issuecomment-3816885649)

I have done some initial investigation and I think we don't need new API. The most important assumption we need to relax is in the function `onlyFlavor`, because now we may have multiple flavors. I think we should have a function like `onlyTASFlavor`. 
We may also need to tweak a couple of other places, but I would like to suggest starting with integration tests (TDD way) to identify the places and adjust one-by-one. Happy to drive the process.

I hope maybe @sohankunkerkar could also help reviewing here.

- 2026-02-03T06:47:55Z · @mimowo referenced in PR [#8945](https://github.com/kubernetes-sigs/kueue/pull/8945)
- 2026-02-03T13:59:52Z · @mbobrovskyi referenced in PR [#8963](https://github.com/kubernetes-sigs/kueue/pull/8963)
- 2026-02-11T08:25:04Z · @mimowo referenced in issue [#8881](https://github.com/kubernetes-sigs/kueue/issues/8881)
- 2026-03-05T10:28:21Z · @k8s-ci-robot closed this (completed)
