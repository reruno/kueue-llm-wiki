---
kind: issue
number: 2256
title: "Deprecate the `QueueVisibility` feature gate and corresponding API"
url: "https://github.com/kubernetes-sigs/kueue/issues/2256"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2024-05-22T13:10:45Z
updated: 2024-09-24T16:48:02Z
closed: 2024-09-24T16:48:02Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "PBundyra", "tenzen-y"]
mentioned: ["alculquicondor", "mbobrovskyi", "mimowo", "mwielgus", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3110]
reactions: 3
comments: 10
---

# Issue #2256: Deprecate the `QueueVisibility` feature gate and corresponding API

## Description

**What would you like to be cleaned**:
I suggest coming with a plan to deprecate [the `QueueVisibility` API](https://github.com/kubernetes-sigs/kueue/tree/main/keps/168-pending-workloads-visibility). I would start with deprecating the `QueueVisiblity` feature gate and deleting logic behind it, and then remove [the visibility field](https://github.com/kubernetes-sigs/kueue/blob/a7ca2acc2042b047137a769bfcb1e6b749eba469/apis/kueue/v1beta1/clusterqueue_types.go#L302) from ClusterQueue's Status when migrating to a next beta version of Kueue API.

**Why is this needed**:
There was [the visibility API](https://github.com/kubernetes-sigs/kueue/tree/main/keps/168-2-pending-workloads-visibility) introduced that covers all business needs that were cover by the `QueueVisibility` API and more. The visibility API resolves all drawback related to the `QueueVisibility` API and addresses its limitations. For now I don't see a rationale for maintaining the `QueueVisiblity` API. Additionally I believe having two different ways (and two feature gates) to monitor pending workloads may lead to a little confusion regarding their pros and cons.

## Timeline

- 2024-05-22T13:10:45Z · @PBundyra labels: added `kind/cleanup`

### 2024-05-22T13:11:44Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2256#issuecomment-2124765280)

@alculquicondor @mimowo @mwielgus @tenzen-y WDYT?

### 2024-05-22T13:12:52Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2256#issuecomment-2124767524)

If you agree with this idea I will add this to the v1beta2 wishlist.

### 2024-05-22T13:31:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2256#issuecomment-2124807672)

Yeah, I never liked the mechanism, but we may want to seek additional community feedback at the batch-wg meeting / slack.

### 2024-05-22T14:01:32Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2256#issuecomment-2124878830)

I agree with you, but let's keep it while v1beta1 for the backward compatibility.

- 2024-05-23T07:48:11Z · @PBundyra referenced in issue [#768](https://github.com/kubernetes-sigs/kueue/issues/768)
- 2024-08-20T14:39:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2256#issuecomment-2299027986)
- 2024-08-20T14:39:25Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-08-20T14:43:46Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2256#issuecomment-2299037697)

/remove-lifecycle stale

- 2024-08-20T14:43:48Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-09-11T17:25:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2256#issuecomment-2344270995)

> I agree with you, but let's keep it while v1beta1 for the backward compatibility.

Keeping for backwards compatibility makes sense, but I think we can already deprecate it, so:
1. update the kube_features to mention it is deprecated, like [here](https://github.com/kubernetes/kubernetes/blob/c3ebd95c837a21c0c79ab64721c28bba44331bf9/pkg/features/kube_features.go#L49)
2. and also mention it is deprecated in the docs.

### 2024-09-11T17:26:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2256#issuecomment-2344273020)

Just to x-reference the related effort of promoting the VisibilityOnDemand to beta: https://github.com/kubernetes-sigs/kueue/issues/2973

### 2024-09-20T09:49:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2256#issuecomment-2363320784)

@mbobrovskyi would you like to continue with this as a follow up to https://github.com/kubernetes-sigs/kueue/issues/2973?

### 2024-09-20T10:14:26Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2256#issuecomment-2363368305)

/assign

- 2024-09-20T10:14:28Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-09-23T07:29:48Z · @mbobrovskyi referenced in PR [#3110](https://github.com/kubernetes-sigs/kueue/pull/3110)
- 2024-09-23T07:35:03Z · @mbobrovskyi referenced in PR [#3111](https://github.com/kubernetes-sigs/kueue/pull/3111)
- 2024-09-23T08:31:59Z · @mbobrovskyi referenced in PR [#3112](https://github.com/kubernetes-sigs/kueue/pull/3112)
- 2024-09-24T16:48:02Z · @k8s-ci-robot closed this (completed)
- 2024-10-07T07:34:33Z · @mimowo referenced in issue [#3192](https://github.com/kubernetes-sigs/kueue/issues/3192)
- 2024-10-22T12:53:00Z · @mbobrovskyi referenced in PR [#3283](https://github.com/kubernetes-sigs/kueue/pull/3283)
