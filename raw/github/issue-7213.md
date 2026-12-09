---
kind: issue
number: 7213
title: "Graduate ManagedJobsNamespaceSelectorAlwaysRespected to Beta"
url: "https://github.com/kubernetes-sigs/kueue/issues/7213"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-09T07:23:23Z
updated: 2025-11-06T14:25:10Z
closed: 2025-11-06T14:25:10Z
labels: ["kind/feature"]
milestone: null
assignees: ["PannagaRao"]
participants: ["kannon92", "mimowo", "PannagaRao"]
mentioned: ["kannon92", "pannagarao", "singularity23x0", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #7213: Graduate ManagedJobsNamespaceSelectorAlwaysRespected to Beta

## Description

**What would you like to be added**:

I would like to move forward with ManagedJobsNamespaceSelectorAlwaysRespected to Beta. 

**Why is this needed**:

To improve the API as the new behavior under ManagedJobsNamespaceSelectorAlwaysRespected is more consistent.

## Timeline

- 2025-10-09T07:23:24Z · @mimowo labels: added `kind/feature`

### 2025-10-09T07:24:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7213#issuecomment-3384508103)

cc @tenzen-y @kannon92 @PannagaRao  @Singularity23x0

- 2025-10-09T07:25:10Z · @mimowo referenced in PR [#6852](https://github.com/kubernetes-sigs/kueue/pull/6852)

### 2025-10-09T14:54:21Z · @PannagaRao commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7213#issuecomment-3386209809)

I can work on this!

### 2025-10-09T15:34:46Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7213#issuecomment-3386331482)

/assign @PannagaRao

- 2025-10-09T15:34:49Z · @k8s-ci-robot assigned @PannagaRao
- 2025-10-13T12:34:52Z · @mimowo referenced in issue [#7245](https://github.com/kubernetes-sigs/kueue/issues/7245)

### 2025-10-22T11:06:15Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7213#issuecomment-3431833316)

@PannagaRao @kannon92 any progress on that?

### 2025-10-22T12:59:39Z · @PannagaRao commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7213#issuecomment-3432248969)

> [@PannagaRao](https://github.com/PannagaRao) [@kannon92](https://github.com/kannon92) any progress on that?

I was out last week so couldn't work on it. Will look into it soon. Thanks!

### 2025-10-31T08:51:54Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7213#issuecomment-3471949519)

@PannagaRao I think we can basically turn the feature gate to Beta in kube_features.go, open PR and see what breaks (potentially no failures).

- 2025-11-03T06:56:40Z · @PannagaRao referenced in PR [#7493](https://github.com/kubernetes-sigs/kueue/pull/7493)

### 2025-11-06T14:25:04Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7213#issuecomment-3497502094)

PR was merged.

/close

- 2025-11-06T14:25:10Z · @k8s-ci-robot (bot): @kannon92: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7213#issuecomment-3497502563)
- 2025-11-06T14:25:10Z · @k8s-ci-robot closed this (completed)
