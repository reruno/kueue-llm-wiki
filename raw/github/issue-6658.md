---
kind: issue
number: 6658
title: "Graduate MultiKueueBatchJobWithManagedBy to beta"
url: "https://github.com/kubernetes-sigs/kueue/issues/6658"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-08-24T16:02:13Z
updated: 2025-10-29T18:22:06Z
closed: 2025-10-29T18:22:06Z
labels: []
milestone: null
assignees: ["kannon92"]
participants: ["kannon92", "mimowo", "tenzen-y"]
mentioned: ["gabesaba", "kannon92", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7341]
reactions: 0
comments: 4
---

# Issue #6658: Graduate MultiKueueBatchJobWithManagedBy to beta

## Description

https://github.com/kubernetes-sigs/kueue/blob/834c71daa68ee95a3b89b87d473793e0929645bd/pkg/features/kube_features.go#L84

Looking at our feature gates, I see this MultiKueue feature is still alpha.

Should we graduate this feature to beta?

I think we still want to graduate this feature to beta but it relies on ManagedBy being enabled in all supported versions of Kubernetes.

Looking at [ManagedBy KEP](https://github.com/kubernetes/enhancements/issues/4368), I think we can promote this to beta when 1.31 is out of support. Looking at the Kubernetes release scheduler, that should be around the 0.15 timeframe of Kueue.

1.31 will be out of support by end of October so we can graduate this feature to beta once that happens.

WDYT @tenzen-y @gabesaba?

## Timeline

### 2025-08-26T09:05:38Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6658#issuecomment-3223285345)

> Looking at https://github.com/kubernetes/enhancements/issues/4368, I think we can promote this to beta when 1.31 is out of support. Looking at the Kubernetes release scheduler, that should be around the 0.15 timeframe of Kueue.

Yes, we can work on that in the v0.15 release cycle.

### 2025-10-22T11:05:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6658#issuecomment-3431828961)

This is ready to be taken in 0.15 I think

- 2025-10-22T11:05:44Z · @mimowo referenced in issue [#7245](https://github.com/kubernetes-sigs/kueue/issues/7245)

### 2025-10-22T11:06:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6658#issuecomment-3431834445)

@kannon92 would you like to work on it?

- 2025-10-22T13:48:39Z · @kannon92 referenced in PR [#7341](https://github.com/kubernetes-sigs/kueue/pull/7341)

### 2025-10-23T11:43:47Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6658#issuecomment-3436496034)

/assign

- 2025-10-23T11:43:49Z · @k8s-ci-robot assigned @kannon92
- 2025-10-29T18:22:06Z · @k8s-ci-robot closed this (completed)
