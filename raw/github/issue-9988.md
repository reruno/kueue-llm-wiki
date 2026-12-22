---
kind: issue
number: 9988
title: "Support quota automation in MultiKueue manager cluster"
url: "https://github.com/kubernetes-sigs/kueue/issues/9988"
state: closed
state_reason: not_planned
author: olekzabl
author_association: MEMBER
created: 2026-03-18T18:41:54Z
updated: 2026-12-22T05:53:38Z
closed: 2026-12-22T05:53:37Z
labels: ["kind/feature", "lifecycle/rotten", "area/multikueue"]
milestone: null
assignees: ["olekzabl", "Singularity23x0"]
participants: ["amy", "michael-pryor", "mimowo", "olekzabl", "Singularity23x0"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [11141]
reactions: 3
comments: 10
---

# Issue #9988: Support quota automation in MultiKueue manager cluster

## Description

**What would you like to be added**:

An option to automatically adjust the quotas for a MultiKueue manager cluster ClusterQueue based on the total worker quotas.

**Why is this needed**:

Currently, MultiKueue docs advise keeping manager quotas in sync with worker quotas: specifically, equal to the sum of worker quotas. There are 2 problems with this:

- When such maintenance is left as user's responsibility, it is inconvenient and error-prone.
- Strict equality may not be optimal for scheduling throughput. A user may want to keep the manager quota _somewhat above_ or _somewhat below_ total workers' quota, depending on the use case.

A relatively simple yet reasonably powerful approach here would be to introduce a configurable _relative multiplier_ (i.e. keep manager quota equal to `customMultiplier * sum(workerQuotas)`).

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-03-18T18:41:55Z · @olekzabl labels: added `kind/feature`

### 2026-03-18T18:42:21Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9988#issuecomment-4084832085)

/area multikueue
/assign

- 2026-03-18T18:42:23Z · @k8s-ci-robot assigned @olekzabl
- 2026-03-18T18:42:23Z · @k8s-ci-robot labels: added `area/multikueue`
- 2026-03-25T13:00:22Z · @olekzabl changed the title from "Support aggregated quotas in MultiKueue manager cluster"
- 2026-03-25T13:08:39Z · @olekzabl referenced in issue [#10105](https://github.com/kubernetes-sigs/kueue/issues/10105)

### 2026-03-25T13:11:09Z · @olekzabl commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9988#issuecomment-4126499342)

Note: this is related to #10105, though - as I'm diving into details of both - they're going to be quite independent on the API surface, and even the implementations may end up having a relatively small overlap.

Thus, I found it best to split #10105 out from here as a separate issue. I'm considering driving it in a separate KEP (very likely referring to _some_ parts of the KEP for the issue here).

- 2026-03-26T17:27:28Z · @olekzabl referenced in issue [#10122](https://github.com/kubernetes-sigs/kueue/issues/10122)
- 2026-03-27T10:38:07Z · @olekzabl referenced in PR [#10145](https://github.com/kubernetes-sigs/kueue/pull/10145)
- 2026-04-16T14:19:58Z · @mimowo referenced in issue [#10261](https://github.com/kubernetes-sigs/kueue/issues/10261)
- 2026-05-12T13:21:19Z · @olekzabl referenced in PR [#11141](https://github.com/kubernetes-sigs/kueue/pull/11141)
- 2026-05-20T09:37:59Z · @k8s-ci-robot closed this (completed)
- 2026-05-27T10:15:44Z · @k8s-ci-robot assigned @Singularity23x0
- 2026-05-27T10:15:47Z · @k8s-ci-robot reopened this
- 2026-05-27T10:15:48Z · @k8s-ci-robot (bot): @Singularity23x0: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9988#issuecomment-4553606912)
- 2026-05-29T13:59:00Z · @mwielgus referenced in PR [#11807](https://github.com/kubernetes-sigs/kueue/pull/11807)
- 2026-05-29T14:27:01Z · @Singularity23x0 referenced in issue [#11823](https://github.com/kubernetes-sigs/kueue/issues/11823)
- 2026-05-29T16:03:17Z · @mimowo referenced in issue [#11833](https://github.com/kubernetes-sigs/kueue/issues/11833)
- 2026-06-01T08:38:51Z · @Singularity23x0 referenced in issue [#11862](https://github.com/kubernetes-sigs/kueue/issues/11862)

### 2026-06-04T12:00:30Z · @michael-pryor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9988#issuecomment-4621926203)

+1 from a production user perspective. We're also tracking KEP-10270 (NodeQuotaPolicy) for the single-cluster side of this — the combination of auto-detecting worker capacity from nodes (#10270) and aggregating it at the manager level (#9988) would fully automate our quota management.

- 2026-06-19T13:38:39Z · @mimowo referenced in issue [#12382](https://github.com/kubernetes-sigs/kueue/issues/12382)

### 2026-06-19T13:41:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9988#issuecomment-4752071630)

This touches the more generic problem of an API which will work across multiple use cases. I opened the umbrella issue to come up with a consistent API: https://github.com/kubernetes-sigs/kueue/issues/12382

### 2026-07-19T02:09:12Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9988#issuecomment-5013777728)

👀 tracking

- 2026-07-20T08:55:10Z · @mimowo referenced in issue [#13209](https://github.com/kubernetes-sigs/kueue/issues/13209)
- 2026-08-10T09:21:26Z · @mimowo referenced in PR [#14104](https://github.com/kubernetes-sigs/kueue/pull/14104)
- 2026-10-19T10:49:40Z · @JanKaczmarski referenced in issue [#17401](https://github.com/kubernetes-sigs/kueue/issues/17401)
- 2026-10-21T12:46:42Z · @JanKaczmarski referenced in PR [#17560](https://github.com/kubernetes-sigs/kueue/pull/17560)
- 2026-10-23T04:21:29Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9988#issuecomment-6357305848)
- 2026-10-23T04:21:31Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-11-22T05:03:00Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/9988#issuecomment-7074525066)
- 2026-11-22T05:03:02Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-12-22T05:53:30Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/9988#issuecomment-7938948211)
- 2026-12-22T05:53:37Z · @kubernetes-prow closed this (not_planned)
- 2026-12-22T05:53:38Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/9988#issuecomment-7938950856)
