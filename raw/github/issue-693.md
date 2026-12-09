---
kind: issue
number: 693
title: "MVP Multi-cluster support"
url: "https://github.com/kubernetes-sigs/kueue/issues/693"
state: closed
state_reason: completed
author: mwielgus
author_association: MEMBER
created: 2023-04-12T19:31:08Z
updated: 2024-04-16T14:45:17Z
closed: 2024-04-16T13:34:15Z
labels: ["kind/feature"]
milestone: null
assignees: ["mwielgus"]
participants: ["alculquicondor", "kerthcet", "mimowo", "mwielgus", "tenzen-y"]
mentioned: ["alculquicondor", "mimowo", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1380, 1870]
reactions: 4
comments: 11
---

# Issue #693: MVP Multi-cluster support

## Description

**What would you like to be added**:

Define and implement multi-cluster story for Kueue.

**Why is this needed**:

Many customers are asking how to configure and run Kueue with multiple batch clusters.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-04-12T19:31:08Z · @mwielgus labels: added `kind/feature`

### 2023-04-12T19:31:17Z · @mwielgus commented · [link](https://github.com/kubernetes-sigs/kueue/issues/693#issuecomment-1505814213)

/assign

- 2023-04-12T19:31:19Z · @k8s-ci-robot assigned @mwielgus
- 2023-07-11T19:39:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/693#issuecomment-1631409921)
- 2023-07-11T19:39:49Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2023-07-17T07:57:48Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/693#issuecomment-1637552721)

/remove-lifecycle stale

- 2023-07-17T07:57:49Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2023-10-27T20:20:17Z · @alculquicondor referenced in issue [#1269](https://github.com/kubernetes-sigs/kueue/issues/1269)
- 2023-11-21T07:28:13Z · @trasc referenced in PR [#1354](https://github.com/kubernetes-sigs/kueue/pull/1354)
- 2023-11-22T11:05:09Z · @trasc referenced in PR [#1358](https://github.com/kubernetes-sigs/kueue/pull/1358)
- 2023-11-23T08:02:59Z · @trasc referenced in PR [#1360](https://github.com/kubernetes-sigs/kueue/pull/1360)
- 2023-11-29T11:49:54Z · @mwielgus referenced in PR [#1380](https://github.com/kubernetes-sigs/kueue/pull/1380)
- 2023-12-22T12:28:58Z · @trasc referenced in PR [#1313](https://github.com/kubernetes-sigs/kueue/pull/1313)
- 2023-12-28T22:12:06Z · @k8s-ci-robot closed this (completed)

### 2023-12-28T22:13:53Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/693#issuecomment-1871539928)

/reopen

- 2023-12-28T22:13:57Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/693#issuecomment-1871540168)
- 2023-12-28T22:13:57Z · @k8s-ci-robot reopened this
- 2024-01-12T12:49:15Z · @trasc referenced in PR [#1575](https://github.com/kubernetes-sigs/kueue/pull/1575)
- 2024-01-18T09:17:28Z · @trasc referenced in PR [#1606](https://github.com/kubernetes-sigs/kueue/pull/1606)
- 2024-01-19T17:12:30Z · @mimowo referenced in PR [#1621](https://github.com/kubernetes-sigs/kueue/pull/1621)
- 2024-01-22T14:23:32Z · @trasc referenced in PR [#1631](https://github.com/kubernetes-sigs/kueue/pull/1631)
- 2024-01-23T10:17:41Z · @trasc referenced in PR [#1635](https://github.com/kubernetes-sigs/kueue/pull/1635)
- 2024-01-25T10:37:55Z · @trasc referenced in PR [#1640](https://github.com/kubernetes-sigs/kueue/pull/1640)
- 2024-01-25T13:03:57Z · @trasc referenced in PR [#1643](https://github.com/kubernetes-sigs/kueue/pull/1643)
- 2024-01-26T17:54:05Z · @alculquicondor changed the title from "Multi-cluster support"
- 2024-01-29T14:20:07Z · @trasc referenced in PR [#1668](https://github.com/kubernetes-sigs/kueue/pull/1668)
- 2024-01-30T09:00:39Z · @trasc referenced in PR [#1671](https://github.com/kubernetes-sigs/kueue/pull/1671)
- 2024-01-30T12:08:01Z · @trasc referenced in PR [#1673](https://github.com/kubernetes-sigs/kueue/pull/1673)

### 2024-01-31T18:54:43Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/693#issuecomment-1919734810)

@trasc Which PRs do we need to merge by v0.6?

@alculquicondor @mimowo Did you discuss which MultiKueue features we should include in the v0.6?

### 2024-02-01T08:55:23Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/693#issuecomment-1920811487)

> @alculquicondor @mimowo Did you discuss which MultiKueue features we should include in the v0.6?

I believe we already have the basic MVP with the API, controller, and the JobSet support.

The nice-to-haves (close the the MPV status), in the order of importance:
1. label for Workloads and Jobs indicating they are created by multikueue (currently called origin)
2. https://github.com/kubernetes-sigs/kueue/pull/1643
3. https://github.com/kubernetes-sigs/kueue/pull/1668

(1.) is currently coupled with (2.) and (3.). Maybe we could decouple it as a preparatory PR to do not put it at risk? WDYT @trasc @alculquicondor ?

### 2024-02-01T19:33:56Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/693#issuecomment-1922082376)

I would just focus on #1643 at this point.

### 2024-02-01T20:24:10Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/693#issuecomment-1922175275)

I'm ok with only #1643.

- 2024-02-02T14:31:41Z · @trasc referenced in PR [#1681](https://github.com/kubernetes-sigs/kueue/pull/1681)
- 2024-02-08T12:58:38Z · @trasc referenced in PR [#1705](https://github.com/kubernetes-sigs/kueue/pull/1705)
- 2024-02-27T11:32:36Z · @trasc referenced in PR [#1772](https://github.com/kubernetes-sigs/kueue/pull/1772)
- 2024-02-29T14:36:23Z · @trasc referenced in PR [#1779](https://github.com/kubernetes-sigs/kueue/pull/1779)
- 2024-03-05T15:18:08Z · @trasc referenced in PR [#1806](https://github.com/kubernetes-sigs/kueue/pull/1806)
- 2024-03-13T08:43:18Z · @trasc referenced in PR [#1827](https://github.com/kubernetes-sigs/kueue/pull/1827)
- 2024-03-20T13:44:16Z · @trasc referenced in PR [#1870](https://github.com/kubernetes-sigs/kueue/pull/1870)
- 2024-04-16T13:34:15Z · @k8s-ci-robot closed this (completed)

### 2024-04-16T14:29:43Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/693#issuecomment-2059236389)

@mimowo was there anything else pending for the MVP?

### 2024-04-16T14:44:46Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/693#issuecomment-2059271019)

AFIAK there is nothing pending, so we can close, and open dedicated issues / prs if we find some bugs.

- 2024-05-30T14:42:42Z · @trasc referenced in PR [#2331](https://github.com/kubernetes-sigs/kueue/pull/2331)
- 2024-06-07T18:21:57Z · @trasc referenced in PR [#2380](https://github.com/kubernetes-sigs/kueue/pull/2380)
- 2024-06-14T01:30:39Z · @vladikkuzn referenced in PR [#2401](https://github.com/kubernetes-sigs/kueue/pull/2401)
- 2024-06-18T11:06:05Z · @trasc referenced in PR [#2436](https://github.com/kubernetes-sigs/kueue/pull/2436)
