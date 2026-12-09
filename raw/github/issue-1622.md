---
kind: issue
number: 1622
title: "Add the possibility to define bucket sizes for kueue_admission_wait_time_seconds_bucket"
url: "https://github.com/kubernetes-sigs/kueue/issues/1622"
state: closed
state_reason: completed
author: "woehrl01"
author_association: CONTRIBUTOR
created: 2024-01-19T17:18:14Z
updated: 2024-05-29T06:04:50Z
closed: 2024-05-29T06:04:50Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["alculquicondor", "woehrl01"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #1622: Add the possibility to define bucket sizes for kueue_admission_wait_time_seconds_bucket

## Description

**What would you like to be added**:

It would be great if you could define the bucket sizes of the `kueue_admission_wait_time_seconds_bucket` metric

**Why is this needed**:

Currently the buckets are fixed to the following ranges:

![Bildschirmfoto 2024-01-19 um 18 16 11](https://github.com/kubernetes-sigs/kueue/assets/2535856/17f498ce-6b97-4f66-a8b9-63dd8d0ed628)

It shows that you only have a granularity of up to 10 seconds, which is way too short in our case. It can be that a job is queued for multiple minutes. They currently all end up in the `+inf` bucket.

It would be great if you could define those buckets, eg. as a arg to the commandline `prometheus-wait-time-buckets=1,5,10,60,120,360,+inf`

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-01-19T17:18:14Z · @woehrl01 labels: added `kind/feature`

### 2024-01-19T19:11:14Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1622#issuecomment-1900965398)

Uhmm... I think we choose the current buckets poorly. In most job queuing scenarios, anything under 100ms is probably useless.

I would be happy to accept a configuration option for this, but also to change the defaults to something more reasonable.

- 2024-04-18T20:23:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1622#issuecomment-2065240483)
- 2024-04-18T20:23:50Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-05-18T20:52:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1622#issuecomment-2119000176)
- 2024-05-18T20:52:25Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2024-05-29T06:04:50Z · @woehrl01 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1622#issuecomment-2136582873)

Fixed by having better default values via #1977

- 2024-05-29T06:04:50Z · @woehrl01 closed this (completed)
