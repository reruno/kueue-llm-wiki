---
kind: issue
number: 7764
title: "Document MultiKueue support authentication to worker clusters using ClusterProfile"
url: "https://github.com/kubernetes-sigs/kueue/issues/7764"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-19T15:34:07Z
updated: 2025-11-25T18:14:42Z
closed: 2025-11-25T18:14:42Z
labels: ["kind/documentation"]
milestone: null
assignees: ["hdp617"]
participants: ["hdp617", "mimowo"]
mentioned: ["hdp617", "kannon92", "knee-berts", "mwysokin", "tenzen-y", "zhang-xuebin"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7868]
reactions: 0
comments: 10
---

# Issue #7764: Document MultiKueue support authentication to worker clusters using ClusterProfile

## Description

Follow up to https://github.com/kubernetes-sigs/kueue/issues/6714

## Timeline

### 2025-11-19T15:34:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7764#issuecomment-3553370000)

/assign hdp617
Tentatively as the feature owner

cc @tenzen-y

- 2025-11-19T15:34:44Z · @k8s-ci-robot (bot): @mimowo: GitHub didn't allow me to assign the following users: hdp617. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have commented on this… · [link](https://github.com/kubernetes-sigs/kueue/issues/7764#issuecomment-3553370184)

### 2025-11-19T15:35:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7764#issuecomment-3553371937)

cc @hdp617

### 2025-11-19T15:36:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7764#issuecomment-3553376496)

cc @kannon92 @mwysokin

### 2025-11-19T17:04:17Z · @hdp617 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7764#issuecomment-3553782339)

/assign @hdp617

- 2025-11-19T17:04:19Z · @k8s-ci-robot assigned @hdp617

### 2025-11-19T17:19:38Z · @hdp617 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7764#issuecomment-3553844198)

I'm planning to add a section e.g. "Setup MultiKueue with the ClusterProfile API" to this [doc](https://kueue.sigs.k8s.io/docs/tasks/manage/setup_multikueue/). WDYT?

### 2025-11-19T17:34:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7764#issuecomment-3553903470)

sgtm, the only hesitation I have is where to put the cloud provider specific bits

### 2025-11-19T17:48:58Z · @hdp617 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7764#issuecomment-3553958207)

> sgtm, the only hesitation I have is where to put the cloud provider specific bits

That's a good callout. I'll keep the documentation cloud provider neutral and add links to the cloud provider specific bits (e.g. plugins), similar to the section for Open Cluster Management (OCM).

### 2025-11-24T18:57:32Z · @hdp617 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7764#issuecomment-3572262088)

cc @knee-berts @zhang-xuebin.

- 2025-11-25T04:20:37Z · @hdp617 referenced in PR [#7868](https://github.com/kubernetes-sigs/kueue/pull/7868)

### 2025-11-25T08:16:37Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7764#issuecomment-3574284909)

/kind documentation

- 2025-11-25T08:16:40Z · @k8s-ci-robot labels: added `kind/documentation`
- 2025-11-25T10:06:12Z · @mimowo referenced in issue [#7873](https://github.com/kubernetes-sigs/kueue/issues/7873)
- 2025-11-25T18:14:42Z · @k8s-ci-robot closed this (completed)
