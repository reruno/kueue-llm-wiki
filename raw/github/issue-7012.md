---
kind: issue
number: 7012
title: "Enable KAI linter for api review"
url: "https://github.com/kubernetes-sigs/kueue/issues/7012"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-09-25T15:15:02Z
updated: 2025-09-29T17:00:19Z
closed: 2025-09-29T17:00:19Z
labels: []
milestone: null
assignees: ["kannon92"]
participants: ["everettraven", "kannon92", "tenzen-y"]
mentioned: ["everettraven", "joelspeed"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7017]
reactions: 0
comments: 6
---

# Issue #7012: Enable KAI linter for api review

## Description

https://github.com/kubernetes-sigs/kube-api-linter

Kubernetes has added a golangci-lint plugin to check on API reviews.

It would be great to add this in our lint pipeline and see what it says about our API.

## Timeline

### 2025-09-25T15:15:51Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7012#issuecomment-3334679575)

cc @JoelSpeed @everettraven 

We also discussed having an API-review for Kueue as we transition the APIs from v1beta1 -> v1beta2 -> v1.

My goal is to enable this linter check on the Kueue API and fix these as we promote.

### 2025-09-25T15:17:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7012#issuecomment-3334686948)

AFAIK, all lint rules do not align with the API convention, which means some rules align with the API convention, but some rules are recommendations.

So, I would like to select the rules to align with the API convention ones.

### 2025-09-25T15:25:54Z · @everettraven commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7012#issuecomment-3334719067)

We are making a conscious effort to have the default set of lint rules to be ones that align with Kubernetes API conventions and apply to Kubernetes built-in types, but there are some differences when it comes to core Kube built-ins/aggregated APIs and CRDs that should be considered.

The current list of all linters and their possible configurations are documented in https://github.com/kubernetes-sigs/kube-api-linter/blob/main/docs/linters.md

### 2025-09-25T15:32:07Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7012#issuecomment-3334746463)

I followed up with @everettraven offline for some examples on how ones enable kai in their CI.

- https://github.com/openshift/api/pull/2321 
- https://github.com/kubernetes-sigs/cluster-api/pull/11733 

Just listing some examples of how other projects have started using it.

### 2025-09-25T15:32:24Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7012#issuecomment-3334747398)

I believe its also being integrated into k/k.

### 2025-09-25T16:48:18Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7012#issuecomment-3335055662)

/assign

- 2025-09-25T16:48:20Z · @k8s-ci-robot assigned @kannon92
- 2025-09-25T19:58:14Z · @kannon92 referenced in PR [#7017](https://github.com/kubernetes-sigs/kueue/pull/7017)
- 2025-09-29T17:00:19Z · @k8s-ci-robot closed this (completed)
