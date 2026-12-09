---
kind: issue
number: 4135
title: "Preemption during flavor assignment ambiguous"
url: "https://github.com/kubernetes-sigs/kueue/issues/4135"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2025-02-03T14:20:08Z
updated: 2025-06-23T12:56:40Z
closed: 2025-06-23T12:56:39Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["gabesaba"]
participants: ["gabesaba", "mimowo", "tenzen-y"]
mentioned: ["gabesaba", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 7
---

# Issue #4135: Preemption during flavor assignment ambiguous

## Description

**What would you like to be cleaned**:
It is possible that we assign mode `Preempt`, even when preemption is never possible. E.g. imagine the case that the CQ never allows preemption, and yet the workload's requests are below nominal quota.

https://github.com/kubernetes-sigs/kueue/blob/14e2ca76af24ac576bb21808dd2538971de6ced3/pkg/scheduler/flavorassigner/flavorassigner.go#L622-L631

However, the fact that we chose `Preempt` and not `NoFit` is later used to reserve resources that belong to the CQ - see https://github.com/kubernetes-sigs/kueue/issues/4105.

Nevertheless, this is confusing. Something _like_ the following categories may make more sense:

```
NeverFit - current NoFit, where workload is too big even if cluster is empty
NoFit - workload can fit if no workloads are running, but it has to wait, as preemption is not an option
Preemption
Fit
```

/cc @mimowo

## Timeline

- 2025-02-03T14:20:08Z · @gabesaba labels: added `kind/cleanup`

### 2025-02-03T14:21:05Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4135#issuecomment-2631139362)

/assign @gabesaba

- 2025-02-03T14:21:08Z · @k8s-ci-robot assigned @gabesaba

### 2025-02-03T14:26:14Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4135#issuecomment-2631153571)

The fact that NeverFit workloads are handled as NoFit might be even considered a bug currently, because such a workload blocks indefinitely other "valid" workloads without a clear response saying "why".

- 2025-05-04T15:06:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4135#issuecomment-2849267698)
- 2025-05-04T15:06:53Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-07T22:09:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4135#issuecomment-2860532027)

/remove-lifecycle stale

- 2025-05-07T22:09:22Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-06-11T12:06:30Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4135#issuecomment-2962431019)

Will be solved by #5428

- 2025-06-20T08:47:37Z · @gabesaba referenced in PR [#5694](https://github.com/kubernetes-sigs/kueue/pull/5694)
- 2025-06-20T13:01:15Z · @gabesaba referenced in PR [#5696](https://github.com/kubernetes-sigs/kueue/pull/5696)
- 2025-06-20T14:29:30Z · @gabesaba referenced in PR [#5698](https://github.com/kubernetes-sigs/kueue/pull/5698)

### 2025-06-23T12:56:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4135#issuecomment-2996394367)

> Will be solved by https://github.com/kubernetes-sigs/kueue/issues/5428

Closing as the issue is closed. Also, the 4-level result discussed in the issue is already introduced in https://github.com/kubernetes-sigs/kueue/pull/5698.

/close

- 2025-06-23T12:56:39Z · @k8s-ci-robot closed this (completed)
- 2025-06-23T12:56:40Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4135#issuecomment-2996394661)
