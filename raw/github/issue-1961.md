---
kind: issue
number: 1961
title: "[metrics] The admission_wait_time_seconds metric is misleading when AdmissionChecks are used"
url: "https://github.com/kubernetes-sigs/kueue/issues/1961"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-04-09T12:40:14Z
updated: 2024-04-23T06:48:57Z
closed: 2024-04-23T06:48:57Z
labels: ["kind/bug", "kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["alculquicondor", "mbobrovskyi", "mimowo", "tenzen-y", "trasc"]
mentioned: ["alculquicondor", "tenzen-y", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1977]
reactions: 0
comments: 9
---

# Issue #1961: [metrics] The admission_wait_time_seconds metric is misleading when AdmissionChecks are used

## Description

/kind bug
/kind feature

**What happened**:

The metric is incremented whenever a workload has QuotaReserved:  https://github.com/kubernetes-sigs/kueue/blob/b9c346a83d965d7849e4e27cf7e06e5ee1ad22df/pkg/scheduler/scheduler.go#L540

However, it may take arbitrarily long to admit the workload, but the metric says "The time between a Workload was created until it was admitted, per 'cluster_queue'".

**What you expected to happen**:

The metric should measure time to admission.

**How to reproduce it (as minimally and precisely as possible)**:

Create a cluster Queue with an admission check. 

**Proposed approach**:

The fix should contain two things:
- "fix" the metrics `admission_wait_time_seconds` so that it measures time to "Admitted" condition since creation time, or last eviction time
- "add" a new metric `quota_reserved_wait_time_seconds` which is measures what the current implementation is measuring

Regarding the  `admission_wait_time_seconds`  metric, the good starting point would be to move incrementing the metric under `IsAdmitted` [here](https://github.com/kubernetes-sigs/kueue/blob/b9c346a83d965d7849e4e27cf7e06e5ee1ad22df/pkg/scheduler/scheduler.go#L537-L539). However, there is another place which needs to be adjusted, around [here](https://github.com/kubernetes-sigs/kueue/blob/b9c346a83d965d7849e4e27cf7e06e5ee1ad22df/pkg/controller/core/workload_controller.go#L179-L182).

## Timeline

- 2024-04-09T12:40:14Z · @mimowo labels: added `kind/bug`
- 2024-04-09T12:40:16Z · @k8s-ci-robot labels: added `kind/feature`

### 2024-04-09T12:49:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1961#issuecomment-2045108291)

/cc @alculquicondor @tenzen-y WDYT?

### 2024-04-09T15:29:19Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1961#issuecomment-2045486453)

This metric was created before admission checks existed :(

We need a better name for it. I would be ok making a "breaking change", given that the metric is essentially broken.

### 2024-04-09T15:42:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1961#issuecomment-2045515176)

I'm ok changing the name, but keeping the name and fixing seems reasonable either. 

The metric is still correct for installations without admission checks. And the built-in admission checks are still alpha.

### 2024-04-09T15:43:39Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1961#issuecomment-2045517664)

Or essentially rename to QuotaReservedWaitTime :)

### 2024-04-09T16:03:58Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1961#issuecomment-2045561649)

Right, so keeping the existing metric, but actually based on admission time.

And add a new metric for quota reserved time.

### 2024-04-10T10:01:41Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1961#issuecomment-2047100018)

> Right, so keeping the existing metric, but actually based on admission time.
> 
> And add a new metric for quota reserved time.

I prefer to select this approach. Also, I think we should introduce the `QuotaReservedWaitTime` metric and change semantic of existing metrics in the same minor release.

Also, notifying `ACTION REQUIRED` in the release note would be better.

### 2024-04-10T16:44:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1961#issuecomment-2048024866)

I have updated the "Proposed approach" section.

### 2024-04-10T17:01:25Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1961#issuecomment-2048057833)

/assign @trasc

- 2024-04-10T17:01:27Z · @k8s-ci-robot assigned @trasc

### 2024-04-11T07:16:48Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1961#issuecomment-2049067100)

/assign

- 2024-04-11T07:16:49Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-04-11T07:17:05Z · @trasc unassigned @trasc
- 2024-04-12T10:45:59Z · @mbobrovskyi referenced in PR [#1977](https://github.com/kubernetes-sigs/kueue/pull/1977)
- 2024-04-23T06:48:57Z · @k8s-ci-robot closed this (completed)
