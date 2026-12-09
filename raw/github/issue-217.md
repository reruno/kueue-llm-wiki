---
kind: issue
number: 217
title: "introduce golang generics to heap.go"
url: "https://github.com/kubernetes-sigs/kueue/issues/217"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2022-04-13T16:13:18Z
updated: 2024-03-08T21:24:44Z
closed: 2024-03-08T21:24:44Z
labels: ["kind/feature", "priority/backlog", "lifecycle/rotten"]
milestone: null
assignees: ["kerthcet"]
participants: ["alculquicondor", "kerthcet", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1815]
reactions: 0
comments: 15
---

# Issue #217: introduce golang generics to heap.go

## Description

**What would you like to be added**:
track comment here https://github.com/kubernetes-sigs/kueue/pull/202/files#r849474069

**Why is this needed**:

## Timeline

- 2022-04-13T16:13:18Z · @kerthcet labels: added `kind/feature`
- 2022-04-13T17:18:43Z · @kerthcet referenced in PR [#202](https://github.com/kubernetes-sigs/kueue/pull/202)

### 2022-04-15T09:33:57Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/217#issuecomment-1099997471)

/assign

- 2022-04-15T09:33:58Z · @k8s-ci-robot assigned @kerthcet
- 2022-07-14T09:42:08Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/217#issuecomment-1184228307)
- 2022-07-14T09:42:09Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2022-07-14T09:45:13Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/217#issuecomment-1184231576)

/remove-lifecycle stale

- 2022-07-14T09:45:14Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2022-08-11T20:59:04Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/217#issuecomment-1212486457)

/priority backlog

- 2022-08-11T20:59:05Z · @k8s-ci-robot labels: added `priority/backlog`
- 2022-11-09T21:33:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/217#issuecomment-1309403391)
- 2022-11-09T21:33:56Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2022-11-10T02:36:12Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/217#issuecomment-1309688267)

/remove-lifecycle stale

- 2022-11-10T02:36:13Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2023-02-08T03:22:49Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/217#issuecomment-1421934970)
- 2023-02-08T03:22:51Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2023-02-08T03:24:45Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/217#issuecomment-1421936951)

/remove-lifecycle stale

- 2023-02-08T03:24:46Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2023-05-09T04:05:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/217#issuecomment-1539364990)
- 2023-05-09T04:05:47Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2023-05-09T09:05:18Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/217#issuecomment-1539740944)

/remove-lifecycle stale

- 2023-05-09T09:05:19Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2023-05-09T10:45:43Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/217#issuecomment-1539940195)

/assign

### 2023-05-09T15:00:54Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/217#issuecomment-1540314568)

I think there's no need to use generics here because there's no need to write similar logics for different types.

### 2023-05-09T15:08:33Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/217#issuecomment-1540337614)

We can defer this until we see the need.

- 2024-01-19T23:06:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/217#issuecomment-1901271750)
- 2024-01-19T23:07:00Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-02-19T00:03:12Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/217#issuecomment-1951492556)
- 2024-02-19T00:03:13Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2024-03-08T20:36:05Z · @alculquicondor referenced in PR [#1815](https://github.com/kubernetes-sigs/kueue/pull/1815)
- 2024-03-08T21:24:44Z · @k8s-ci-robot closed this (completed)
