---
kind: issue
number: 497
title: "Send GenericEvents to the clusterqueue-controller only when ResourceFlavors are updated"
url: "https://github.com/kubernetes-sigs/kueue/issues/497"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2022-12-22T19:22:51Z
updated: 2023-06-30T12:26:45Z
closed: 2023-06-30T12:26:45Z
labels: ["kind/feature"]
milestone: null
assignees: ["stuton"]
participants: ["stuton", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [887]
reactions: 0
comments: 5
---

# Issue #497: Send GenericEvents to the clusterqueue-controller only when ResourceFlavors are updated

## Description

**What would you like to be added**:
Follow up https://github.com/kubernetes-sigs/kueue/pull/415#discussion_r1055748611.

**Why is this needed**:

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-12-22T19:22:51Z · @tenzen-y labels: added `kind/feature`
- 2022-12-22T19:23:18Z · @tenzen-y referenced in PR [#415](https://github.com/kubernetes-sigs/kueue/pull/415)
- 2022-12-22T20:16:29Z · @tenzen-y changed the title from "Send GenericEvents to the clusterqueue-controller when only ResourceFlavors are updated"
- 2023-03-22T20:37:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/497#issuecomment-1480228832)
- 2023-03-22T20:37:22Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2023-03-22T20:40:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/497#issuecomment-1480232240)

/remove-lifecycle stale

- 2023-03-22T20:40:43Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2023-06-20T21:03:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/497#issuecomment-1599498875)
- 2023-06-20T21:03:58Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2023-06-20T21:04:27Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/497#issuecomment-1599500797)

/remove-lifecycle stale

- 2023-06-20T21:04:28Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2023-06-21T12:49:36Z · @stuton commented · [link](https://github.com/kubernetes-sigs/kueue/issues/497#issuecomment-1600775488)

/assign

- 2023-06-21T12:49:38Z · @k8s-ci-robot assigned @stuton
- 2023-06-22T10:35:18Z · @stuton referenced in PR [#887](https://github.com/kubernetes-sigs/kueue/pull/887)
- 2023-06-30T12:26:45Z · @k8s-ci-robot closed this (completed)
