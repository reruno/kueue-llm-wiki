---
kind: issue
number: 9021
title: "Eliminate the global state from TrainJob reconciler"
url: "https://github.com/kubernetes-sigs/kueue/issues/9021"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-06T08:40:24Z
updated: 2026-05-19T07:01:07Z
closed: 2026-05-19T07:01:07Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["kaisoz"]
participants: ["kaisoz", "mimowo"]
mentioned: ["hiboyang", "kaisoz", "sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: [11310]
reactions: 0
comments: 6
---

# Issue #9021: Eliminate the global state from TrainJob reconciler

## Description

**What would you like to be cleaned**:

I would like to eliminate the global state from the TrainJob reconciler https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/jobs/trainjob/trainjob_controller.go#L87

**Why is this needed**:

This is causing non-obvious problems in the MultiKueue integration tests, as we encountered in the PR: https://github.com/kubernetes-sigs/kueue/pull/8341/changes#r2766310790

## Timeline

- 2026-02-06T08:40:25Z · @mimowo labels: added `kind/cleanup`

### 2026-02-06T08:42:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9021#issuecomment-3858837210)

cc @kaisoz @sohankunkerkar @hiboyang

- 2026-02-06T08:44:37Z · @mimowo referenced in issue [#9022](https://github.com/kubernetes-sigs/kueue/issues/9022)
- 2026-02-06T08:45:13Z · @mimowo referenced in PR [#8341](https://github.com/kubernetes-sigs/kueue/pull/8341)

### 2026-02-12T11:19:13Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9021#issuecomment-3890305455)

This global state was a way to bypass a bug in one of the Trainer helper functions

In order to build the Trainer info object [here](https://github.com/kubernetes-sigs/kueue/blob/20bc130fc47d85ce8eea5e7b4dd943935aad52df/pkg/controller/jobs/trainjob/trainjob_controller.go#L177) We need to get all the available runtimes. The initial idea was to get them on demand, but that's not possible because the [Trainer runtime helper function](https://github.com/kubeflow/trainer/blob/72474fb6d8e29ddb8005efd50e9fd1c955723778/pkg/runtime/core/core.go#L31) that returns the runtimes has a bug:

1. The function first creates a [runtime registry](https://github.com/kubeflow/trainer/blob/72474fb6d8e29ddb8005efd50e9fd1c955723778/pkg/runtime/core/core.go#L32) which contains the available runtimes and its factory methods ([here's the definition](https://github.com/kubeflow/trainer/blob/ca9abf57425f87e2870abbd72c3c0f1bf4711672/pkg/runtime/core/registry.go#L33))
2. Then for each available runtime [calls the corresponding factory method](https://github.com/kubeflow/trainer/blob/72474fb6d8e29ddb8005efd50e9fd1c955723778/pkg/runtime/core/core.go#L39) (the one for the ClusterTrainingRuntime just calls the TrainingRuntime one)
3. Which ends up indexing the field in the indexer ([here](https://github.com/kubeflow/trainer/blob/ca9abf57425f87e2870abbd72c3c0f1bf4711672/pkg/runtime/core/trainingruntime.go#L66))

and you can only register the same index key for the same object type, so the second call would fail. This is the reason why I initialise it once in the reconciler and reuse it. 

I remember having a conversation about this with the maintainers, they said that there was a fix on the way but I can see the code is still there. Let me look for a bug issue and if not I'll create it

### 2026-02-12T11:22:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9021#issuecomment-3890323183)

> I remember having a conversation about this with the maintainers, they said that there was a fix on the way but I can see the code is still there. Let me look for a bug issue and if not I'll create it

Thank you for driving that 👍

### 2026-02-16T22:48:45Z · @kaisoz commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9021#issuecomment-3910823289)

/assign

since I'm on top of this

- 2026-02-16T22:48:47Z · @k8s-ci-robot assigned @kaisoz
- 2026-05-17T23:27:59Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9021#issuecomment-4472840214)
- 2026-05-17T23:28:01Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-05-18T14:57:37Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9021#issuecomment-4478915534)

/remove-lifecycle stale

will have a PR shortly 👍🏻

- 2026-05-18T14:57:39Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-05-19T05:18:25Z · @kaisoz referenced in PR [#11310](https://github.com/kubernetes-sigs/kueue/pull/11310)
- 2026-05-19T07:01:07Z · @k8s-ci-robot closed this (completed)
