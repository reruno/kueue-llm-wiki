---
kind: issue
number: 635
title: "Hybrid mode in a single cluster: services + batch"
url: "https://github.com/kubernetes-sigs/kueue/issues/635"
state: closed
state_reason: not_planned
author: alculquicondor
author_association: MEMBER
created: 2023-03-15T15:54:00Z
updated: 2024-06-17T20:00:54Z
closed: 2024-06-17T20:00:52Z
labels: ["kind/feature", "lifecycle/rotten", "kind/grand-feature"]
milestone: null
assignees: ["mwielgus"]
participants: ["alculquicondor", "kannon92", "mwielgus", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 10
---

# Issue #635: Hybrid mode in a single cluster: services + batch

## Description

**What would you like to be added**:

The ability to account for quota usage coming from service pods (Deployment, Daemonset, Statefulset, etc).

**Why is this needed**:

In on-prem clusters or cloud clusters with reservations, organizations want to schedule jobs on the valleys of usage by services.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-03-15T15:54:00Z · @alculquicondor labels: added `kind/feature`

### 2023-03-15T15:54:08Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/635#issuecomment-1470298318)

/kind grand-feature

- 2023-03-15T15:54:11Z · @k8s-ci-robot labels: added `kind/grand-feature`
- 2023-03-15T15:59:25Z · @alculquicondor referenced in issue [#636](https://github.com/kubernetes-sigs/kueue/issues/636)

### 2023-03-24T15:47:01Z · @mwielgus commented · [link](https://github.com/kubernetes-sigs/kueue/issues/635#issuecomment-1483022603)

/assign

- 2023-03-24T15:47:03Z · @k8s-ci-robot assigned @mwielgus

### 2023-05-05T12:21:34Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/635#issuecomment-1536178822)

So currently we assume that queuing is only valid for finite jobs but is there a consideration that we would want Kueue to work for services also?

ie have other apps objects have a suspend field?

I know that yunikorn/MCAD allow for queuing/scheduling of services in addition to batch workloads

### 2023-05-05T12:42:03Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/635#issuecomment-1536205095)

Not necessarily queuing, but accounting for their usage.

The use case is hybrid clusters where you are running most services during the day, and there are valleys at night that can be used by jobs.

This is useful in fixed size clusters. But on the cloud, you could just have 2 separate clusters (one for services and one for jobs) and have autoscaling in both.

- 2024-01-19T18:02:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/635#issuecomment-1900855679)
- 2024-01-19T18:02:04Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-01-19T18:45:46Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/635#issuecomment-1900927602)

/remove-lifecycle stale

- 2024-01-19T18:45:47Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-04-18T19:23:45Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/635#issuecomment-2065041338)
- 2024-04-18T19:23:47Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-05-18T19:51:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/635#issuecomment-2118988453)
- 2024-05-18T19:51:23Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2024-05-22T14:31:34Z · @alculquicondor referenced in issue [#2237](https://github.com/kubernetes-sigs/kueue/issues/2237)
- 2024-06-17T20:00:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/635#issuecomment-2174320099)
- 2024-06-17T20:00:52Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/635#issuecomment-2174320215)
- 2024-06-17T20:00:52Z · @k8s-ci-robot closed this (not_planned)
