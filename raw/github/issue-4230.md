---
kind: issue
number: 4230
title: "Feature gate GA Policy is not clear in the documentation"
url: "https://github.com/kubernetes-sigs/kueue/issues/4230"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-02-11T16:47:21Z
updated: 2025-02-12T16:38:12Z
closed: 2025-02-12T16:38:12Z
labels: ["kind/documentation"]
milestone: null
assignees: []
participants: ["kannon92", "mimowo", "tenzen-y"]
mentioned: ["mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4234]
reactions: 0
comments: 8
---

# Issue #4230: Feature gate GA Policy is not clear in the documentation

## Description

https://kueue.sigs.k8s.io/docs/installation/#change-the-feature-gates-configuration

Reading this table, it reads to me that we don't promote features to GA but leave them as permanent beta.

If a production user relies on a feature gate, when does Kueue drop the ability to set this feature gate?

## Timeline

### 2025-02-11T17:07:35Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4230#issuecomment-2651485971)

Basically, we follow the k/k graduation policy. Actually, we promoted 2 features to GA: https://github.com/kubernetes-sigs/kueue/blob/2738e8b05c03fe5dcf38beba1f4769fe2e1888c9/pkg/features/kube_features.go#L187

The same as k/k documentation, we do not mention the GA status in our documentation.
https://kubernetes.io/docs/reference/command-line-tools-reference/feature-gates/

### 2025-02-11T17:07:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4230#issuecomment-2651486297)

/kind support

- 2025-02-11T17:07:44Z · @k8s-ci-robot labels: added `kind/support`

### 2025-02-11T17:23:32Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4230#issuecomment-2651527227)

https://kubernetes.io/docs/reference/command-line-tools-reference/feature-gates/#feature-gates-for-graduated-or-deprecated-features

They have a section for GA or deprecated features also.

### 2025-02-11T17:25:08Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4230#issuecomment-2651530966)

> https://kubernetes.io/docs/reference/command-line-tools-reference/feature-gates/#feature-gates-for-graduated-or-deprecated-features

Oh, I see. Great catch! In that case, we might be able to add a similar section to our documentation.
@mimowo WDYT?

- 2025-02-11T21:02:31Z · @kannon92 referenced in PR [#4234](https://github.com/kubernetes-sigs/kueue/pull/4234)

### 2025-02-11T21:04:36Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4230#issuecomment-2652064929)

/remove-kind feature
/kind documentation

Opened up https://github.com/kubernetes-sigs/kueue/pull/4234 for discussion.

- 2025-02-11T21:04:40Z · @k8s-ci-robot (bot): @kannon92: Those labels are not set on the issue: `kind/feature` · [link](https://github.com/kubernetes-sigs/kueue/issues/4230#issuecomment-2652065060)
- 2025-02-11T21:04:40Z · @k8s-ci-robot labels: added `kind/documentation`; removed `kind/support`

### 2025-02-11T21:04:51Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4230#issuecomment-2652065396)

/remove-kind support

### 2025-02-12T07:45:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4230#issuecomment-2652896586)

> Oh, I see. Great catch! In that case, we might be able to add a similar section to our documentation.
> [@mimowo](https://github.com/mimowo) WDYT?

+1, thanks for the suggestion

- 2025-02-12T16:38:12Z · @k8s-ci-robot closed this (completed)
