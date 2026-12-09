---
kind: issue
number: 993
title: "Introduce a plugin mechanism for arbitrary checks during workload admission."
url: "https://github.com/kubernetes-sigs/kueue/issues/993"
state: closed
state_reason: completed
author: mwielgus
author_association: MEMBER
created: 2023-07-17T22:13:20Z
updated: 2024-01-31T17:48:36Z
closed: 2024-01-30T23:37:41Z
labels: ["kind/feature"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "mwielgus", "tenzen-y", "trasc"]
mentioned: ["alculquicondor"]
issue_type: null
parent: null
sub_issues: []
closed_by: [994]
reactions: 0
comments: 9
---

# Issue #993: Introduce a plugin mechanism for arbitrary checks during workload admission.

## Description

**What would you like to be added**:

A mechanism to admit workloads based on both ClusterQueue quota and checks made by an external controller. 

**Why is this needed**:

The current admission process only checks queue resources and doesn't allow to use some cloud provider API or prometheus database query.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-07-17T22:13:20Z · @mwielgus labels: added `kind/feature`
- 2023-07-17T22:29:36Z · @mwielgus referenced in PR [#994](https://github.com/kubernetes-sigs/kueue/pull/994)
- 2023-07-18T16:59:21Z · @alculquicondor referenced in issue [#999](https://github.com/kubernetes-sigs/kueue/issues/999)
- 2023-08-21T10:34:02Z · @trasc referenced in PR [#1045](https://github.com/kubernetes-sigs/kueue/pull/1045)
- 2023-08-22T14:12:29Z · @trasc referenced in PR [#1075](https://github.com/kubernetes-sigs/kueue/pull/1075)
- 2023-08-25T09:03:39Z · @trasc referenced in PR [#1079](https://github.com/kubernetes-sigs/kueue/pull/1079)
- 2023-08-25T12:16:54Z · @k8s-ci-robot closed this (completed)

### 2023-08-25T13:34:19Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/993#issuecomment-1693371355)

/reopen
Implementation is still ongoing

- 2023-08-25T13:34:23Z · @k8s-ci-robot (bot): @alculquicondor: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/993#issuecomment-1693371456)
- 2023-08-25T13:34:23Z · @k8s-ci-robot reopened this
- 2023-08-25T15:29:00Z · @alculquicondor referenced in issue [#974](https://github.com/kubernetes-sigs/kueue/issues/974)

### 2023-09-13T14:52:54Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/993#issuecomment-1717791955)

/assign

- 2023-09-13T14:52:55Z · @k8s-ci-robot assigned @trasc
- 2023-09-15T12:13:32Z · @trasc referenced in PR [#1113](https://github.com/kubernetes-sigs/kueue/pull/1113)
- 2023-10-04T11:03:17Z · @trasc referenced in PR [#1178](https://github.com/kubernetes-sigs/kueue/pull/1178)
- 2023-10-23T07:13:48Z · @trasc referenced in PR [#1181](https://github.com/kubernetes-sigs/kueue/pull/1181)
- 2024-01-28T06:59:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/993#issuecomment-1913478564)
- 2024-01-28T06:59:55Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-01-29T13:16:01Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/993#issuecomment-1914676372)

/remove-lifecycle stale

- 2024-01-29T13:16:03Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-01-30T23:37:36Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/993#issuecomment-1918094726)

/close

This was implemented in 0.5

- 2024-01-30T23:37:41Z · @k8s-ci-robot closed this (completed)
- 2024-01-30T23:37:42Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/993#issuecomment-1918094841)

### 2024-01-31T07:15:18Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/993#issuecomment-1918520134)

@alculquicondor IIRC, we're still working on #1178. Or, we should open a separate issue?

### 2024-01-31T17:48:35Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/993#issuecomment-1919608795)

Good point, opened #1677.
