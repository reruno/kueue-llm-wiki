---
kind: issue
number: 486
title: "Add pprof endpoint"
url: "https://github.com/kubernetes-sigs/kueue/issues/486"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-12-21T16:56:27Z
updated: 2023-07-13T16:58:40Z
closed: 2023-07-13T16:58:40Z
labels: ["kind/feature"]
milestone: null
assignees: ["stuton"]
participants: ["alculquicondor", "stuton", "tenzen-y", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [978]
reactions: 1
comments: 8
---

# Issue #486: Add pprof endpoint

## Description

**What would you like to be added**:

Add an endpoint that allows to capture a profile.

Core Kuberentes components have this:
https://github.com/kubernetes/kubernetes/blob/407bd6a4afa5f7d7cb2a596dda09cacc30828f09/cmd/kube-scheduler/app/server.go#L282

Not sure if there is a way to do this via controller runtime https://github.com/kubernetes-sigs/controller-runtime/issues/1779

**Why is this needed**:

To inform performance improvements

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-12-21T16:56:27Z · @alculquicondor labels: added `kind/feature`

### 2022-12-21T20:37:05Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/486#issuecomment-1362065853)

There is WIP https://github.com/kubernetes-sigs/controller-runtime/pull/1943

- 2023-03-21T21:25:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/486#issuecomment-1478599840)
- 2023-03-21T21:25:07Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2023-03-22T05:28:10Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/486#issuecomment-1478937430)

/remove-lifecycle stale

- 2023-03-22T05:28:11Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2023-04-12T19:43:42Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/486#issuecomment-1505828151)

The next release of controller-runtime should include this https://github.com/kubernetes-sigs/controller-runtime/pull/1943

- 2023-07-11T20:40:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/486#issuecomment-1631480567)
- 2023-07-11T20:40:49Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2023-07-12T12:09:53Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/486#issuecomment-1632413887)

/remove-lifecycle stale

- 2023-07-12T12:09:54Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2023-07-12T12:22:26Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/486#issuecomment-1632432494)

It should be doable with kubernetes-sigs/controller-runtime#1779 , we just need to add support for this in the config.

### 2023-07-12T12:55:53Z · @stuton commented · [link](https://github.com/kubernetes-sigs/kueue/issues/486#issuecomment-1632480525)

/assign

- 2023-07-12T12:55:55Z · @k8s-ci-robot assigned @stuton
- 2023-07-12T15:27:11Z · @stuton referenced in PR [#978](https://github.com/kubernetes-sigs/kueue/pull/978)
- 2023-07-13T16:58:40Z · @k8s-ci-robot closed this (completed)
