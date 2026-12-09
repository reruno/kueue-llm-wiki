---
kind: issue
number: 1004
title: "Compose a Workload object using PodTemplate objects"
url: "https://github.com/kubernetes-sigs/kueue/issues/1004"
state: closed
state_reason: not_planned
author: alculquicondor
author_association: MEMBER
created: 2023-07-20T18:47:37Z
updated: 2024-06-24T21:44:46Z
closed: 2024-06-24T21:44:45Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: ["stuton"]
participants: ["alculquicondor", "stuton", "tenzen-y"]
mentioned: ["ahg-g", "mwielgus"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #1004: Compose a Workload object using PodTemplate objects

## Description

**What would you like to be added**:

A field in the `PodSet` struct that references a Pod or [PodTemplate object](https://kubernetes.io/docs/reference/kubernetes-api/workload-resources/pod-template-v1/)

```golang
type PodSet struct {
  Name string
  Count int32
  Template *corev1.PodTemplateSpec // keep for backwards compatibility
  PodRef *TemplateReference
  PodTemplateRef *TemplateReference
}
```

Only one of (Template, PodRef or PodTemplateRef) can be set.

Caveats:
- A Workload wouldn't be ready for admission until Kueue has seen all the referenced PodTemplate objects.
- The PodTemplate objects should have a label that allows to:
    - reference the Job/MPIJob/etc object
    - filter from a webhook so that we can implement immutability checks.
 - The Job/MPIJob/etc should be the owner of the PodTemplate object so that it can be deleted in cascade when the job is deleted.

**Why is this needed**:

1. We can rely on the apiserver validation for the PodTemplate object.
2. Avoid duplication of the template on a ProvisioningRequest https://github.com/kubernetes/autoscaler/pull/5848 
3. Allow the Workload object to host more specs without worrying about etcd size limits
4. For #976, it feels overkill to have to duplicate the entire podspec just to represent one Pod

If JobSet were to implement a similar approach, we would also reuse the same PodTemplate objects created by users.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-07-20T18:47:37Z · @alculquicondor labels: added `kind/feature`

### 2023-07-20T18:49:38Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1004#issuecomment-1644427674)

cc @ahg-g

### 2023-07-21T15:02:17Z · @stuton commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1004#issuecomment-1645729929)

/assign

- 2023-07-21T15:02:19Z · @k8s-ci-robot assigned @stuton
- 2023-08-09T16:02:09Z · @stuton referenced in PR [#1052](https://github.com/kubernetes-sigs/kueue/pull/1052)

### 2023-08-10T15:53:25Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1004#issuecomment-1673492782)

I discussed this offline with @mwielgus and he suggested to drop the `PodRef` field, as it adds extra complication around watchers, while providing marginal benefit.

- 2023-08-11T15:09:06Z · @alculquicondor referenced in PR [#1031](https://github.com/kubernetes-sigs/kueue/pull/1031)
- 2023-09-29T09:26:08Z · @stuton referenced in PR [#1169](https://github.com/kubernetes-sigs/kueue/pull/1169)
- 2024-01-26T05:27:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1004#issuecomment-1911507578)
- 2024-01-26T05:27:59Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-01-26T20:23:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1004#issuecomment-1912650158)

/remove-lifecycle stale

- 2024-01-26T20:23:39Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-04-25T21:17:44Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1004#issuecomment-2078192142)
- 2024-04-25T21:17:46Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-05-25T21:26:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1004#issuecomment-2131470721)
- 2024-05-25T21:26:18Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2024-06-24T21:44:41Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/1004#issuecomment-2187462590)
- 2024-06-24T21:44:45Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/1004#issuecomment-2187462704)
- 2024-06-24T21:44:45Z · @k8s-ci-robot closed this (not_planned)
