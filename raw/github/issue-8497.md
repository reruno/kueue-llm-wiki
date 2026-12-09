---
kind: issue
number: 8497
title: "Don't use Kueue finalizers for StatefulSets' Pods"
url: "https://github.com/kubernetes-sigs/kueue/issues/8497"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-01-09T14:40:12Z
updated: 2026-01-13T15:07:40Z
closed: 2026-01-13T15:07:40Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "sohankunkerkar"]
mentioned: ["j-skiba", "mbobrovskyi", "sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8530]
reactions: 0
comments: 2
---

# Issue #8497: Don't use Kueue finalizers for StatefulSets' Pods

## Description

**What would you like to be cleaned**:

Currently we are using finalizers for Pods managed by StatefulSet, because we are using Pod groups. However, 

**Why is this needed**:

- to improve performance
- to reduce confusion : is it needed or not?
- to eliminate code complication related to removal of finalizers, see: https://github.com/kubernetes-sigs/kueue/pull/8268/

## Timeline

- 2026-01-09T14:40:14Z · @mimowo labels: added `kind/cleanup`
- 2026-01-09T14:40:58Z · @mimowo referenced in PR [#8268](https://github.com/kubernetes-sigs/kueue/pull/8268)

### 2026-01-09T14:44:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8497#issuecomment-3729200595)

cc @mbobrovskyi @sohankunkerkar @j-skiba 

"sibling issues": https://github.com/kubernetes-sigs/kueue/issues/8276 and https://github.com/kubernetes-sigs/kueue/issues/5298

- 2026-01-09T14:47:44Z · @mimowo referenced in issue [#5298](https://github.com/kubernetes-sigs/kueue/issues/5298)
- 2026-01-09T16:55:44Z · @mimowo referenced in issue [#8338](https://github.com/kubernetes-sigs/kueue/issues/8338)
- 2026-01-12T08:31:35Z · @mbobrovskyi referenced in PR [#8530](https://github.com/kubernetes-sigs/kueue/pull/8530)

### 2026-01-12T19:36:20Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8497#issuecomment-3740182151)

/assign @mbobrovskyi

- 2026-01-12T19:36:22Z · @k8s-ci-robot assigned @mbobrovskyi
- 2026-01-13T15:07:40Z · @k8s-ci-robot closed this (completed)
