---
kind: issue
number: 7133
title: "Determine the status of the PrioritySortingWithinCohort feature gate (hopefully drop)"
url: "https://github.com/kubernetes-sigs/kueue/issues/7133"
state: open
author: mimowo
author_association: MEMBER
created: 2025-10-02T07:54:50Z
updated: 2026-11-21T04:52:01Z
closed: null
labels: ["kind/cleanup", "priority/important-longterm", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["amy", "mimowo", "varunsyal"]
mentioned: ["amy", "mwysokin", "tenzen-y", "varunsyal"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 10
---

# Issue #7133: Determine the status of the PrioritySortingWithinCohort feature gate (hopefully drop)

## Description

**What would you like to be cleaned**:

I would like to determine the status of the PrioritySortingWithinCohort feature gate, preferably drop it.

If there are valid use cases for the switch, then it should be moved from feature gate to the global configuration and provided long term.

**Why is this needed**:

Feature gates are only temporary measure. 
This feature gate was introduced to disable priority ordering between CQs before FairSharing was provided. 
It remained alpha for long as it was always designed just a mitigation before FairSharing (which is using DRS for ordering).

## Timeline

- 2025-10-02T07:54:52Z · @mimowo labels: added `kind/cleanup`

### 2025-10-02T07:55:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7133#issuecomment-3359701557)

cc @amy @mwysokin @tenzen-y 

Opening this up as I noticed it is still in use here: https://github.com/kubernetes-sigs/kueue/issues/7101

- 2025-10-02T07:56:37Z · @mimowo referenced in issue [#7101](https://github.com/kubernetes-sigs/kueue/issues/7101)

### 2025-12-19T10:48:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7133#issuecomment-3674578100)

/priority important-longterm

I would like to drop it in 0.16 or 0.17, let us know @amy if you still need it

- 2025-12-19T10:48:20Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-03-19T12:48:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7133#issuecomment-4089901550)
- 2026-03-19T12:48:24Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-03-19T12:51:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7133#issuecomment-4089915531)

/remove-lifecycle stale

- 2026-03-19T12:51:12Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-06-17T13:16:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7133#issuecomment-4730607069)
- 2026-06-17T13:16:38Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-06-17T13:32:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7133#issuecomment-4730788078)

/remove-lifecycle stale

- 2026-06-17T13:32:23Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-06-17T17:22:43Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7133#issuecomment-4733367341)

As followup I would probably ask @varunsyal

### 2026-07-08T00:38:02Z · @varunsyal commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7133#issuecomment-4910315985)

In a no fair-sharing world, we would still need this to disable sorting based on priority across multiple cluster-queues, since each cluster-queue can be assigned to different teams in an organizations, that submit workloads to their own clusterqueue independent of each other. In this case, priorities of workloads on different clusterqueues may not have any co-relation, and thus should not decide ordering.

- 2026-10-22T04:09:29Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7133#issuecomment-6332465663)
- 2026-10-22T04:09:32Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-11-21T04:51:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7133#issuecomment-7057532403)
- 2026-11-21T04:52:00Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
