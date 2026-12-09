---
kind: issue
number: 4286
title: "Revisit the documentation with respect to the concepts of Job and Workload"
url: "https://github.com/kubernetes-sigs/kueue/issues/4286"
state: closed
state_reason: not_planned
author: mimowo
author_association: MEMBER
created: 2025-02-17T12:04:18Z
updated: 2026-11-16T11:20:07Z
closed: 2026-11-16T11:20:06Z
labels: ["kind/feature", "lifecycle/rotten", "kind/documentation"]
milestone: null
assignees: []
participants: ["dgrove-oss", "mimowo", "PBundyra", "tenzen-y"]
mentioned: ["dgrove-oss", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 3
comments: 20
---

# Issue #4286: Revisit the documentation with respect to the concepts of Job and Workload

## Description

/kind documentation

**What would you like to be added**:

Historically Kueue was only for "Jobs", so there was a clear 1:1 mapping between user's Job (and thus user's workload) and Kueue Workload API. This is no longer the case since:
- we support serving workloads too (Deployments, StatefulSets, LWS)
- for some user workloads Kueue creates multiple Workload API objects (like for Deployment or LWS), this is by design to allow scaling which is very important for serving workloads.

To reflect that I would like to revisit the documentation, specifically:
- change Jobs to Workload in most places of the documentation
- add a note to the documentation that historically Kueue supported Jobs but we not support serving workloads too, so we say Workload
- when we want to refer to the internal Kueue Workload API object in the documentation, to make it non-ambigous I would suggest consistent naming like "Kueue's Workload API", "Kueue's Workload API object" or "internal Workload API object" (we can decide during review about the specific term.

**Why is this needed**:

To avoid confusions which has already been encountered a couple of times. 

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-02-17T12:04:18Z · @mimowo labels: added `kind/feature`
- 2025-02-17T12:04:22Z · @k8s-ci-robot labels: added `kind/documentation`
- 2025-02-17T12:04:40Z · @mimowo referenced in PR [#4283](https://github.com/kubernetes-sigs/kueue/pull/4283)

### 2025-02-17T12:09:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4286#issuecomment-2662932436)

I guess that we want to consider what is appropriate name instead of Jobs something like Task? Workload (this conflict with Workload API)? Application?

### 2025-02-17T12:50:37Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4286#issuecomment-2663030506)

cc @dgrove-oss

### 2025-02-17T12:51:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4286#issuecomment-2663032234)

> I guess that we want to consider what is appropriate name instead of Jobs something like Task? Workload (this conflict with Workload API)? Application?

I'm ok with Task, but would need to see how this presents itself in the docs.

### 2025-02-17T20:20:11Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4286#issuecomment-2664008619)

> > I guess that we want to consider what is appropriate name instead of Jobs something like Task? Workload (this conflict with Workload API)? Application?
> 
> I'm ok with Task, but would need to see how this presents itself in the docs.

SGTM

### 2025-02-19T07:36:50Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4286#issuecomment-2667749849)

cc @PBundyra who is also looking into improvements for docs

### 2025-02-19T18:35:44Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4286#issuecomment-2669462428)

I agree that using something other than Job in the documentation as the generic name for the user-level "thing Kueue manages" is desirable.  Job has a strong connotation of "batch job" and there is also the confusion between a generic `Job` and a `batch/v1 Job`. 

I wish I could come up with a good synonym for workload that we weren't already using.  Failing that, I do still think that overloading workload to mean both the user's notion of a workload and Kueue's Workload API object would still be an improvement.   If we consistently said "Kueue Workload" for the later, that might be enough.

- 2025-02-24T08:11:30Z · @mimowo referenced in PR [#4301](https://github.com/kubernetes-sigs/kueue/pull/4301)

### 2025-03-07T21:52:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4286#issuecomment-2707528301)

> I agree that using something other than Job in the documentation as the generic name for the user-level "thing Kueue manages" is desirable. Job has a strong connotation of "batch job" and there is also the confusion between a generic `Job` and a `batch/v1 Job`.
> 
> I wish I could come up with a good synonym for workload that we weren't already using. Failing that, I do still think that overloading workload to mean both the user's notion of a workload and Kueue's Workload API object would still be an improvement. If we consistently said "Kueue Workload" for the later, that might be enough.

Actually, in Kubernetes, we call all application level APIs like Job, ReplicaSet, StatefulSet and so on... as "Workload" resources as you can see in https://kubernetes.io/docs/concepts/workloads/.

- 2025-03-10T10:07:39Z · @mimowo referenced in PR [#4524](https://github.com/kubernetes-sigs/kueue/pull/4524)
- 2025-04-25T19:19:28Z · @tenzen-y referenced in issue [#5128](https://github.com/kubernetes-sigs/kueue/issues/5128)
- 2025-06-05T22:21:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4286#issuecomment-2946565183)
- 2025-06-05T22:21:07Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-06T06:06:27Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4286#issuecomment-2948201397)

/remove-lifecycle stale

- 2025-06-06T06:06:30Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-09-04T06:59:36Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4286#issuecomment-3252203730)
- 2025-09-04T06:59:38Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-10-04T07:40:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4286#issuecomment-3367998033)
- 2025-10-04T07:40:23Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-10-06T05:07:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4286#issuecomment-3369943499)

/remove-lifecycle rotten

- 2025-10-06T05:07:22Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-01-04T05:12:09Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4286#issuecomment-3707676787)
- 2026-01-04T05:12:11Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-01-08T10:29:56Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4286#issuecomment-3723223265)

/remove-lifecycle stale

- 2026-01-08T10:29:58Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-04-08T11:05:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4286#issuecomment-4205782946)
- 2026-04-08T11:05:26Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-09T04:51:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4286#issuecomment-4211526256)

/remove-lifecycle stale

- 2026-04-09T04:51:07Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-07-08T05:03:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4286#issuecomment-4911540269)
- 2026-07-08T05:04:01Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-10-17T11:18:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4286#issuecomment-6233271238)
- 2026-10-17T11:18:59Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-11-16T11:19:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4286#issuecomment-6914969565)
- 2026-11-16T11:20:06Z · @kubernetes-prow closed this (not_planned)
- 2026-11-16T11:20:07Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4286#issuecomment-6914972939)
