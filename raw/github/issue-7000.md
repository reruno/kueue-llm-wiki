---
kind: issue
number: 7000
title: "TrainJob integration: determine the mechanism for identifying the PodSetOverride"
url: "https://github.com/kubernetes-sigs/kueue/issues/7000"
state: closed
state_reason: not_planned
author: mimowo
author_association: MEMBER
created: 2025-09-25T08:36:04Z
updated: 2026-11-16T10:20:03Z
closed: 2026-11-16T10:20:02Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: ["kaisoz"]
participants: ["kaisoz", "mimowo"]
mentioned: ["andreyvelich", "kaisoz", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 10
---

# Issue #7000: TrainJob integration: determine the mechanism for identifying the PodSetOverride

## Description

**What would you like to be cleaned**:

Currently the integration relies on the  "kueue.x-k8s.io/override-idx" annotation

Alternatives to consider:
1. A dedicated "manager" field in the PodSpecOverrides, issue opened in https://github.com/kubeflow/trainer/issues/2856
2. Introspect the manager recorded by Kubertenes in the "ManagedFields" structure

**Why is this needed**:

Relying on the annotation is not ideal, because the API is hard to reason about.

A clear API field "manager" would nicely indicate. OTOH, it might be duplicating the responsibility of the ManagedFields structure, so we should also consider this as an option.

## Timeline

- 2025-09-25T08:36:06Z · @mimowo labels: added `kind/cleanup`
- 2025-09-25T08:36:26Z · @mimowo referenced in kubeflow/trainer issue [#2856](https://github.com/kubeflow/trainer/issues/2856)

### 2025-09-25T08:36:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7000#issuecomment-3332863326)

cc @tenzen-y @andreyvelich @kaisoz

### 2025-09-30T08:22:36Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7000#issuecomment-3350626956)

/assign

- 2025-09-30T08:22:39Z · @k8s-ci-robot assigned @kaisoz

### 2025-10-08T13:13:19Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7000#issuecomment-3381488352)

I checked if we can use the `ManagedFields` structure and unfortunately we can't. `ManagedFields` only shows that Kueue modified the `podSpecOverrides`, it doesn't specify what values it added:

```
- apiVersion: trainer.kubeflow.org/v1alpha1
    fieldsType: FieldsV1
    fieldsV1:
      f:metadata:
        f:annotations:
          f:kueue.x-k8s.io/trainjob-override-idx: {}
      f:spec:
        f:podSpecOverrides: {}
        f:suspend: {}
    manager: kueue
    operation: Update
    time: "2025-10-02T13:34:49Z"
```

I'll be following up the use a dedicated "manager" field in the `PodSpecOverrides`

- 2025-10-24T14:54:25Z · @kaisoz referenced in PR [#7389](https://github.com/kubernetes-sigs/kueue/pull/7389)

### 2025-12-28T22:49:22Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7000#issuecomment-3695110786)

PR in the trainer project adding the 'manager' field: https://github.com/kubeflow/trainer/pull/3020

- 2026-03-28T22:53:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7000#issuecomment-4148961930)
- 2026-03-28T22:53:56Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-07T21:11:43Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7000#issuecomment-4202232942)

/remove-lifecycle stale

- 2026-04-07T21:11:45Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-07-06T21:32:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7000#issuecomment-4897808759)
- 2026-07-06T21:33:00Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-10-17T10:17:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7000#issuecomment-6232727806)
- 2026-10-17T10:17:56Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-11-16T10:19:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/7000#issuecomment-6913683851)
- 2026-11-16T10:20:02Z · @kubernetes-prow closed this (not_planned)
- 2026-11-16T10:20:03Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/7000#issuecomment-6913686662)
