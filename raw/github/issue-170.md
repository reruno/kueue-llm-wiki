---
kind: issue
number: 170
title: "Replicate ExtendedResourceToleration"
url: "https://github.com/kubernetes-sigs/kueue/issues/170"
state: closed
state_reason: not_planned
author: alculquicondor
author_association: MEMBER
created: 2022-04-01T17:34:21Z
updated: 2023-01-08T15:47:23Z
closed: 2023-01-08T15:47:22Z
labels: ["triage/needs-information", "lifecycle/rotten", "kind/documentation"]
milestone: null
assignees: []
participants: ["ahg-g", "alculquicondor"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 11
---

# Issue #170: Replicate ExtendedResourceToleration

## Description

**What would you like to be added**:

Through the [ExtendedResourceToleration admission controller](https://kubernetes.io/docs/reference/access-authn-authz/admission-controllers/#extendedresourcetoleration) kubernetes automatically adds tolerations to pods requesting custom resources.

If a workload uses extended resources that match the ones set by the admission controller and the ClusterQueue has a taint for it, the workloads would be inadmissible.

**Why is this needed**:

Not sure if we actually need it. Maybe it's not a good practice for users to use these taints in their ResourceFlavors?

## Timeline

- 2022-04-01T17:34:21Z · @alculquicondor labels: added `kind/feature`

### 2022-04-04T21:21:50Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/170#issuecomment-1088025525)

> If a user sets tolerations for extended resources that match the ones set by the admission controller, the workloads would be inadmissible.

Not sure I understand this, why it will be inadmissible?

### 2022-04-05T13:24:39Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/170#issuecomment-1088700391)

Because the toleration is only added at Pod creation, so it wouldn't be part of the QueuedWorkload. Then kueue wouldn't consider this toleration for flavor assignment.

### 2022-04-05T16:00:27Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/170#issuecomment-1088926746)

It doesn't seem like this would be a valid use case.

We just need to document it.

- 2022-04-13T02:06:04Z · @ahg-g labels: added `kind/documentation`; removed `kind/feature`
- 2022-07-12T02:12:10Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/170#issuecomment-1181233314)
- 2022-07-12T02:12:12Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2022-08-11T03:11:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - Afte… · [link](https://github.com/kubernetes-sigs/kueue/issues/170#issuecomment-1211509796)
- 2022-08-11T03:11:48Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2022-08-11T13:29:41Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/170#issuecomment-1211991741)

/remove-lifecycle rotten

- 2022-08-11T13:29:42Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2022-08-11T13:41:36Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/170#issuecomment-1212006532)

To clarify why this might not be a valid use case:

A flavor should have taints for a resource model, not the resource itself.

For example, in GKE, Pods can have the following nodeSelector to match a particular GPU model:

```yaml
cloud.google.com/gke-accelerator: nvidia-tesla-k80
```

Whereas the name of the resource itself is `nvidia.com/gpu`. Flavors shouldn't have a taint against this label.

But if someone has a use-case that I'm missing, we can probably add this feature as an option.

/triage needs-information

- 2022-08-11T13:41:37Z · @k8s-ci-robot labels: added `triage/needs-information`
- 2022-11-09T14:28:29Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/170#issuecomment-1308849566)
- 2022-11-09T14:28:30Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2022-12-09T15:01:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - Afte… · [link](https://github.com/kubernetes-sigs/kueue/issues/170#issuecomment-1344411744)
- 2022-12-09T15:01:23Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2023-01-08T15:47:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/170#issuecomment-1374866265)
- 2023-01-08T15:47:23Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/170#issuecomment-1374866282)
- 2023-01-08T15:47:23Z · @k8s-ci-robot closed this (not_planned)
