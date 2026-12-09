---
kind: issue
number: 1353
title: "Support for configurable ProvisioningRequest retries"
url: "https://github.com/kubernetes-sigs/kueue/issues/1353"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2023-11-20T15:10:37Z
updated: 2024-11-05T13:47:30Z
closed: 2024-11-05T13:47:30Z
labels: ["kind/feature"]
milestone: null
assignees: ["PBundyra"]
participants: ["mimowo", "PBundyra", "tenzen-y"]
mentioned: ["alculquicondor", "mimowo", "mwielgus", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3375]
reactions: 0
comments: 10
---

# Issue #1353: Support for configurable ProvisioningRequest retries

## Description

**What would you like to be added**:

**Why is this needed**:

In order to account for errors with a ProvisioningRequest. 

Note: with https://github.com/kubernetes-sigs/kueue/pull/1351 merged we have the mechanism in place. Still, some configuration for MaxRetries and MinBackoffSeconds would be useful.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-11-20T15:10:37Z · @mimowo labels: added `kind/feature`

### 2023-11-20T15:10:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1353#issuecomment-1819249369)

cc @mwielgus @alculquicondor

- 2023-11-20T15:11:03Z · @mimowo referenced in PR [#1351](https://github.com/kubernetes-sigs/kueue/pull/1351)

### 2023-11-21T11:32:45Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1353#issuecomment-1820744568)

/assign @mimowo

- 2023-11-21T11:32:47Z · @k8s-ci-robot assigned @mimowo
- 2023-11-21T12:19:38Z · @mimowo referenced in PR [#1355](https://github.com/kubernetes-sigs/kueue/pull/1355)

### 2023-11-23T10:07:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1353#issuecomment-1824113365)

With https://github.com/kubernetes-sigs/kueue/pull/1351 merged we have the mechanism in place. Still, the issue remains valid to make the mechanism configurable (MaxRetries and intervals between attempts).

- 2023-12-04T08:57:42Z · @mimowo changed the title from "Support for ProvisioningRequest retries"
- 2024-03-03T09:15:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1353#issuecomment-1975096633)
- 2024-03-03T09:15:22Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-03-03T10:21:56Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1353#issuecomment-1975113361)

/remove-lifecycle stale

- 2024-03-03T10:21:58Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-06-01T11:09:41Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1353#issuecomment-2143408922)
- 2024-06-01T11:09:44Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-06-03T15:49:10Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1353#issuecomment-2145558083)

/remove-lifecycle stale

- 2024-06-03T15:49:11Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-09-01T16:27:29Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1353#issuecomment-2323416049)
- 2024-09-01T16:27:31Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-09-02T19:00:27Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1353#issuecomment-2325209792)

/remove-lifecycle stale

- 2024-09-02T19:00:30Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-10-18T09:02:59Z · @mimowo referenced in PR [#3261](https://github.com/kubernetes-sigs/kueue/pull/3261)
- 2024-10-21T10:48:55Z · @PBundyra referenced in PR [#3278](https://github.com/kubernetes-sigs/kueue/pull/3278)
- 2024-10-22T08:34:22Z · @mimowo referenced in issue [#3192](https://github.com/kubernetes-sigs/kueue/issues/3192)

### 2024-10-22T20:49:10Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1353#issuecomment-2430236705)

/unassign @mimowo 
/assign @PBundyra

- 2024-10-22T20:49:12Z · @k8s-ci-robot unassigned @mimowo
- 2024-10-22T20:49:12Z · @k8s-ci-robot assigned @PBundyra
- 2024-10-23T06:22:11Z · @tenzen-y referenced in PR [#3133](https://github.com/kubernetes-sigs/kueue/pull/3133)
- 2024-10-28T08:03:48Z · @tenzen-y referenced in issue [#3331](https://github.com/kubernetes-sigs/kueue/issues/3331)
- 2024-10-30T09:04:55Z · @PBundyra referenced in PR [#3375](https://github.com/kubernetes-sigs/kueue/pull/3375)
- 2024-11-05T13:47:30Z · @k8s-ci-robot closed this (completed)
- 2025-01-23T13:58:58Z · @mimowo referenced in issue [#3258](https://github.com/kubernetes-sigs/kueue/issues/3258)
