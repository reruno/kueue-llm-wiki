---
kind: issue
number: 4041
title: "Drop the Pod TAS label in favor of an indexed field based on Workload"
url: "https://github.com/kubernetes-sigs/kueue/issues/4041"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-01-23T09:40:29Z
updated: 2025-09-25T14:15:24Z
closed: 2025-09-25T14:15:23Z
labels: ["kind/feature"]
milestone: null
assignees: ["mimowo"]
participants: ["Horiodino", "mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["horiodino", "mbobrovskyi", "mimowo", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 2
comments: 18
---

# Issue #4041: Drop the Pod TAS label in favor of an indexed field based on Workload

## Description

**What would you like to be added**:

We would drop the use of the Pod TAS label which is used for filtering out the pods managed by TAS: https://github.com/kubernetes-sigs/kueue/blob/fd2519a76bc4d51b3b464d1f27525136a69b080e/apis/kueue/v1alpha1/tas_types.go#L57-L61

This was requested as a cleanup in the comment: https://github.com/kubernetes-sigs/kueue/pull/3271#issuecomment-2426461284

However, if we hit roadblocks, we should revisit the proposal of dropping the label,

**Why is this needed**:

To avoid using labels which duplicate the information which is already present in the workload.

## Timeline

- 2025-01-23T09:40:30Z · @mimowo labels: added `kind/feature`

### 2025-01-23T09:40:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4041#issuecomment-2609331140)

cc @PBundyra @tenzen-y

### 2025-01-23T09:55:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4041#issuecomment-2609363288)

cc @mbobrovskyi

### 2025-02-10T13:14:35Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4041#issuecomment-2647954470)

@mimowo  OK i will look into that , if its breaking changes , will notify else i will implement the indexed field-based.

### 2025-02-10T13:31:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4041#issuecomment-2647997403)

Awesome!

### 2025-02-10T14:36:39Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4041#issuecomment-2648189922)

/assign

- 2025-02-10T14:36:41Z · @k8s-ci-robot assigned @Horiodino

### 2025-02-12T15:23:39Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4041#issuecomment-2654045068)

Switching to an indexed field instead of the TAS label requires careful consideration: Kubernetes field selectors don’t support arbitrary spec fields, so labels enable efficient API lookups via LabelSelector, while indexed fields though fast for controller-level filtering don’t provide the same external query efficiency. For existing Kubernetes resources, labels remain the better choice for dynamic querying. 

This statement is Based on  Tas Readme[[this](https://github.com/kubernetes-sigs/kueue/tree/main/keps/2724-topology-aware-scheduling#integration-support)]

- 2025-05-13T16:22:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4041#issuecomment-2877178930)
- 2025-05-13T16:22:26Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-06-12T17:15:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4041#issuecomment-2967629552)
- 2025-06-12T17:15:19Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-07-12T18:05:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4041#issuecomment-3065925761)
- 2025-07-12T18:05:53Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4041#issuecomment-3065925815)
- 2025-07-12T18:05:53Z · @k8s-ci-robot closed this (not_planned)

### 2025-07-13T22:04:15Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4041#issuecomment-3067327423)

/reopen
/remove-lifecycle rotten

- 2025-07-13T22:04:20Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4041#issuecomment-3067327455)
- 2025-07-13T22:04:20Z · @k8s-ci-robot reopened this
- 2025-07-13T22:04:21Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2025-08-22T08:04:02Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4041#issuecomment-3213466953)

@Horiodino are you still working on it?

### 2025-08-22T15:40:35Z · @Horiodino commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4041#issuecomment-3214810882)

> [@Horiodino](https://github.com/Horiodino) are you still working on it?

nope

### 2025-08-22T15:41:15Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4041#issuecomment-3214812576)

/unassign

- 2025-08-22T15:41:17Z · @k8s-ci-robot unassigned @Horiodino

### 2025-09-09T10:33:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4041#issuecomment-3270049504)

/assign
I will try to make it happen along with the TAS graduation to Beta

- 2025-09-09T10:33:04Z · @k8s-ci-robot assigned @mimowo
- 2025-09-15T08:43:17Z · @mimowo referenced in PR [#6828](https://github.com/kubernetes-sigs/kueue/pull/6828)
- 2025-09-15T14:46:50Z · @mimowo referenced in PR [#6830](https://github.com/kubernetes-sigs/kueue/pull/6830)
- 2025-09-15T14:56:17Z · @mimowo referenced in PR [#6843](https://github.com/kubernetes-sigs/kueue/pull/6843)

### 2025-09-25T14:15:18Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4041#issuecomment-3334377899)

This has been resolved by https://github.com/kubernetes-sigs/kueue/pull/6828
/close

- 2025-09-25T14:15:23Z · @k8s-ci-robot closed this (completed)
- 2025-09-25T14:15:24Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4041#issuecomment-3334378783)
