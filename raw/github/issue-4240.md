---
kind: issue
number: 4240
title: "Drop the QueueVisibility feature"
url: "https://github.com/kubernetes-sigs/kueue/issues/4240"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-02-12T09:36:25Z
updated: 2025-09-02T14:33:16Z
closed: 2025-09-02T14:33:16Z
labels: ["kind/feature"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["mimowo", "tenzen-y", "vladikkuzn"]
mentioned: ["dgrove-oss", "mwielgus", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6631]
reactions: 0
comments: 9
---

# Issue #4240: Drop the QueueVisibility feature

## Description

**What would you like to be added**:

Drop the code related to the deprecated feature.

The feature is deprecated already since 0.9 and I don't know about any users using it.

We don't remove the API fields yet, but we can update the user documentation that the field is no-op (no-longer supported).

**Why is this needed**:

To clean up the code, and related testing.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-02-12T09:36:25Z · @mimowo labels: added `kind/feature`

### 2025-02-12T09:36:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4240#issuecomment-2653133786)

cc @tenzen-y @mwielgus @mwysokin @dgrove-oss wdyt?

### 2025-02-12T13:22:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4240#issuecomment-2653701229)

I think after we reorganize the relationship and corresponding between classic preemption and fairSharing, we can bump API CQ version to v1beta2, then remove the QueueVisibility fields.

### 2025-02-12T13:45:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4240#issuecomment-2653757805)

Any reason to make this dependant on fairSharing? I think this feature is already replaced by `QueueVisibilityOnDemand`.

My idea is to drop the `QueueVisibility` feature even now (all the related code), just keep the fields for backwards compatibility of the API. Then drop the fields in `v1beta2`.

### 2025-02-12T13:48:01Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4240#issuecomment-2653764114)

> My idea is to drop the QueueVisibility feature even now (all the related code), just keep the fields for backwards compatibility of the API. Then drop the fields in v1beta2.

If we drop actual logic during v1beta1, could we add validations for KueueConfiguration so that users do not specify it, accidentally.

- 2025-05-13T14:22:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4240#issuecomment-2876735299)
- 2025-05-13T14:22:26Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-13T14:23:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4240#issuecomment-2876737857)

/remove-lifecycle stale

- 2025-05-13T14:23:06Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-08-11T15:03:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4240#issuecomment-3175273489)
- 2025-08-11T15:03:49Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-08-11T15:05:36Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4240#issuecomment-3175280259)

/remove-lifecycle stale

- 2025-08-11T15:05:39Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-08-21T11:30:57Z · @vladikkuzn referenced in PR [#6631](https://github.com/kubernetes-sigs/kueue/pull/6631)

### 2025-08-21T11:34:02Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4240#issuecomment-3210149111)

/assign

- 2025-08-21T11:34:04Z · @k8s-ci-robot assigned @vladikkuzn
- 2025-09-02T14:33:16Z · @k8s-ci-robot closed this (completed)
