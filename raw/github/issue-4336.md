---
kind: issue
number: 4336
title: "Metric Request: Can we add a metric for report the integrations that Kueue is configured with?"
url: "https://github.com/kubernetes-sigs/kueue/issues/4336"
state: closed
state_reason: not_planned
author: "kannon92"
author_association: MEMBER
created: 2025-02-20T19:26:57Z
updated: 2025-07-24T23:21:54Z
closed: 2025-07-24T23:21:53Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["kannon92", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #4336: Metric Request: Can we add a metric for report the integrations that Kueue is configured with?

## Description

**What would you like to be added**:

A metric that will reports the integrations that Kueue is using

**Why is this needed**:

As we roll Kueue out to clusters, we would like to be able to see what kind of workloads people are using with Kueue.

It would be great to have a telemetry service that allows our product team to know what kind of workloads people are using with Kueue. 

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-02-20T19:26:57Z · @kannon92 labels: added `kind/feature`

### 2025-02-21T10:53:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4336#issuecomment-2674226410)

I'm not sure if metrics is the correct technical solution for the use-case. 

Also, are you interested which integrations are configured, or which are actually used, because I see some disconnect between the title and the description: " report the integrations that Kueue is configured with" vs "to be able to see what kind of workloads people are using with Kueue.". 

Also, are you more interested in the metrics "point in time - guage" , or cummulative?

Could you propose some particular metrics to give them for discussion?

### 2025-02-21T14:05:04Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4336#issuecomment-2674639048)

I was thinking just a list of the integrations Kueue is configured with. But it may actually be worth having a counter of each framework to see what workloads are actually being used.

Maybe a metric per supported framework with a count of the workload?

- 2025-02-21T16:48:33Z · @kannon92 referenced in PR [#4350](https://github.com/kubernetes-sigs/kueue/pull/4350)

### 2025-02-21T16:50:31Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4336#issuecomment-2675060135)

Opened up https://github.com/kubernetes-sigs/kueue/pull/4350 for discussion.

- 2025-05-22T17:34:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4336#issuecomment-2902044160)
- 2025-05-22T17:34:55Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-06-24T23:05:49Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4336#issuecomment-3002111046)
- 2025-06-24T23:05:51Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-07-24T23:21:49Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4336#issuecomment-3115308509)
- 2025-07-24T23:21:53Z · @k8s-ci-robot closed this (not_planned)
- 2025-07-24T23:21:54Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4336#issuecomment-3115308617)
