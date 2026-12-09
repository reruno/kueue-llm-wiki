---
kind: issue
number: 2964
title: "Dynamic Job Parallelism and Resource Scaling Based on Backlog Metrics"
url: "https://github.com/kubernetes-sigs/kueue/issues/2964"
state: closed
state_reason: not_planned
author: "woehrl01"
author_association: CONTRIBUTOR
created: 2024-09-03T06:13:11Z
updated: 2025-09-14T22:42:44Z
closed: 2025-09-14T22:42:43Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["alculquicondor", "kannon92", "mimowo", "tenzen-y", "woehrl01"]
mentioned: ["alculquicondor", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 14
---

# Issue #2964: Dynamic Job Parallelism and Resource Scaling Based on Backlog Metrics

## Description

**What would you like to be added**:

We would like to propose a new feature in Kueue that enables dynamic scaling of job parallelism and resource allocation (CPU, RAM, and pods) based on job backlog metrics and predefined formulas. 

Idea: This feature would introduce a custom resource definition (CRD) that allows users to define scaling formulas and thresholds, which dynamically adjust the maximum parallelism and resource limits, similar to KEDA or HPA. A generic approach could be the exposing of the `/scale` subresource to have a generic interface.

**Why is this needed**:

Currently, we are processing around 4.5 million jobs per day, and managing resource usage and costs is critical. There is a need for a mechanism that can dynamically limit or expand the maximum parallelism of jobs based on real-time backlog conditions. This would help ensure that jobs are processed efficiently without overcommitting resources or incurring unnecessary costs.

By introducing a formula-based approach to flavor resources, we can achieve a more granular and responsive system. For example, the system could increase the max CPU or RAM allocation as the admission backlog grows, ensuring that delays are minimized during high-load periods while conserving resources during low-demand times. This functionality is crucial for maintaining both performance and cost-effectiveness in large-scale Kubernetes environments.

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-09-03T06:13:11Z · @woehrl01 labels: added `kind/feature`

### 2024-09-03T12:55:09Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2964#issuecomment-2326454210)

Reading the ask, I’m not entirely sure Kueue is the right place for this.

It sounds like you want metrics to influence elastic job scaling. AFAIK Kueue would help admit jobs based on dynamic scaling but I think the controller that looks at metrics and patches elastic jobs would probably be a separate CRD. I would think that this CRD would be separate from Kueue as it seems you want HPA at the job level.

### 2024-09-03T17:56:09Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2964#issuecomment-2327109783)

I'll leave the final decision on scope to @tenzen-y or @alculquicondor.

### 2024-09-03T19:01:54Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2964#issuecomment-2327216918)

> similar to KEDA or HPA

Why not just use KEDA or HPA?

I don't think Kueue is the right component to decide that.

Still there are two things that we need to do in Kueue to improve the experience:
- Support job resizing, which was started but not completed.
- Add any missing metrics about the length of the queues that can be fed into the external scaler.

And in Kubernetes:
- Support the `/scale` sub resource for jobs (if this is the API you are targeting).

### 2024-09-06T10:08:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2964#issuecomment-2333724110)

FYI the request to support dynamically scaled Jobs in Kueue: https://github.com/kubernetes-sigs/kueue/issues/77, it already has a KEP: https://github.com/kubernetes-sigs/kueue/tree/main/keps/77-dynamically-sized-jobs

### 2024-09-06T10:12:11Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2964#issuecomment-2333731481)

> FYI the request to support dynamically scaled Jobs in Kueue: #77, it already has a KEP: https://github.com/kubernetes-sigs/kueue/tree/main/keps/77-dynamically-sized-jobs

Yes, that's right. After we implement the feature, we may be able to use DynamicJob + Keda.

- 2024-12-05T10:39:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2964#issuecomment-2519934930)
- 2024-12-05T10:39:59Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-12-05T17:47:47Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2964#issuecomment-2521043662)

/remove-lifecycle stale

- 2024-12-05T17:47:49Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-03-05T17:51:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2964#issuecomment-2701663658)
- 2025-03-05T17:51:18Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-04-04T17:54:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/2964#issuecomment-2779416075)
- 2025-04-04T17:54:22Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-04-17T21:28:07Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2964#issuecomment-2814058643)

/remove-lifecycle rotten

- 2025-04-17T21:28:09Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2025-04-17T21:30:47Z · @kannon92 referenced in issue [#4927](https://github.com/kubernetes-sigs/kueue/issues/4927)
- 2025-07-16T21:54:42Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2964#issuecomment-3081220097)
- 2025-07-16T21:54:45Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-08-15T22:39:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/2964#issuecomment-3192923795)
- 2025-08-15T22:39:53Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-09-14T22:42:38Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/2964#issuecomment-3289985746)
- 2025-09-14T22:42:43Z · @k8s-ci-robot closed this (not_planned)
- 2025-09-14T22:42:44Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/2964#issuecomment-3289985797)
- 2026-03-16T11:04:44Z · @tradeqvest referenced in issue [#9891](https://github.com/kubernetes-sigs/kueue/issues/9891)
