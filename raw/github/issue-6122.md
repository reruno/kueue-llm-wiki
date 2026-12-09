---
kind: issue
number: 6122
title: "Metric that measures time between eviction and actual preemption"
url: "https://github.com/kubernetes-sigs/kueue/issues/6122"
state: closed
state_reason: not_planned
author: amy
author_association: MEMBER
created: 2025-07-21T16:26:32Z
updated: 2026-11-17T01:29:01Z
closed: 2026-11-17T01:29:00Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: ["amy"]
participants: ["amy", "ichekrygin", "mbobrovskyi", "mimowo"]
mentioned: ["ichekrygin", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 21
---

# Issue #6122: Metric that measures time between eviction and actual preemption

## Description

**What would you like to be added**:
Metric that measures time between eviction and actual preemption

**Why is this needed**:
We notice long time periods between when a workload is marked for eviction, and when preemption actually occurs (either by workload completion or by the pod hitting its set grace period).

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-07-21T16:26:33Z · @amy labels: added `kind/feature`

### 2025-07-21T16:26:56Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6122#issuecomment-3097455216)

/assign

- 2025-07-21T16:26:58Z · @k8s-ci-robot assigned @amy

### 2025-07-21T16:31:20Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6122#issuecomment-3097481528)

Probably call it... `pods_evicted_to_preemption_time_seconds`

### 2025-07-21T16:33:14Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6122#issuecomment-3097487728)

`eviction_duration_seconds` maybe? 

yes, we await for pods to terminate, but we don't observe them directly, but via the "IsActive" field which is watching for CRD Job specific field, eg. status.active.

### 2025-07-22T00:13:26Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6122#issuecomment-3100034125)

Will this metric apply across all frameworks, or is it only relevant to the pod-integration framework?

### 2025-07-22T04:03:17Z · @amy commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6122#issuecomment-3100796658)

@ichekrygin probably just pod integration? But not sure how other frameworks work. 

Specifically for pod framework, Kueue propogates the preemption down to the k8s scheduler level. This means that it waits for k8s scheduler to fully preempt the pod (respecting termination grace period and prestop lifecycle hooks). This results in a long time between Kueue eviction and actual pod preemption. I didn't notice this happening for Job framework as an example. Relevant PR where I delved into this and created an E2E: https://github.com/kubernetes-sigs/kueue/pull/6125

(Coordinating with another user to submit an issue from slack discussion: https://kubernetes.slack.com/archives/C032ZE66A2X/p1752770229994679)

If this metric is interesting to you for other frameworks, happy to look into it! It would be helpful to provide a sample of the diff between eviction and actual pod preemption for other frameworks. Ie if you see production examples where there's a long time between & in what scenarios.

### 2025-07-22T05:14:58Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6122#issuecomment-3101046373)

AFAIK, Kueue doesn’t currently track actual pod preemption events for frameworks other than `pod-integration`.
If that’s correct, is there any concern about exposing metrics like `pods_evicted_to_preemption_time_seconds` (or similar), which might not be relevant or populated for other frameworks?

Additionally, is it already a standard practice in Kueue to include framework-specific metrics, or would this be a new direction?

### 2025-07-22T05:30:38Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6122#issuecomment-3101114252)

I would prefer all integrations, similarly as we do for other Eviction related metrics.

Indeed Kueue does not track pods directly but determines if pods are terminated by the CRD starus fields. For k8s batch job this is status.active field, but more generally check the GenericJob.IsActive.

I think we could measure the time between: Evicted=True & PodsReady=True and Evicted=True & (QuitaReserved=False || Finished || Deactivated).

### 2025-07-22T05:42:14Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6122#issuecomment-3101144422)

>when a workload is marked for eviction, and when preemption actually occurs

Just to make sure I’m understanding correctly, when we say “when preemption actually occurs,” are we referring to the point at which pods are actually preempted (i.e., deleted)? In other words, are we talking about the time between the workload receiving the `Evicted` condition and the actual pod removal?

If so, that can be tricky to determine without directly inspecting the pods or their events. For example, `GenericJob.IsActive = false` doesn’t necessarily imply that pods were immediately removed; it could just mean the job is no longer managing active pods, even if they’re still terminating.

### 2025-07-22T05:48:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6122#issuecomment-3101159667)

Indeed, we can get more accurate results with status.active + status.terminating

### 2025-07-22T05:49:45Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6122#issuecomment-3101162753)

On a related note, will this metric track "preemption seconds" per pod instance (e.g., using a pod name or UID label)? That approach makes sense to me, tracking it at the pod level rather than the workload level, since for workloads with multiple pods, it’s not clear how we'd define a single "cut-off" point. Would it be the max, min, average, or something else?

Curious to hear your thoughts!

### 2025-07-22T17:54:17Z · @amy commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6122#issuecomment-3104102624)

@ichekrygin @mimowo I think on our end... we'd primarily like to measure the areas where slow eviction/preemption affects Kueue admission. 

So if this does that at the workload level: `Evicted=True & PodsReady=True and Evicted=True & (QuotaReserved=False || Finished || Deactivated)`, I will go with this approach!

- 2025-07-24T02:44:28Z · @amy referenced in kubernetes/org issue [#5727](https://github.com/kubernetes/org/issues/5727)
- 2025-08-05T21:54:14Z · @amy referenced in PR [#6444](https://github.com/kubernetes-sigs/kueue/pull/6444)
- 2025-08-06T04:15:08Z · @amy referenced in PR [#6477](https://github.com/kubernetes-sigs/kueue/pull/6477)
- 2025-08-06T21:46:11Z · @amy referenced in issue [#6490](https://github.com/kubernetes-sigs/kueue/issues/6490)
- 2025-08-07T12:55:28Z · @amy referenced in issue [#6143](https://github.com/kubernetes-sigs/kueue/issues/6143)
- 2025-10-20T19:58:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6122#issuecomment-3423527469)
- 2025-10-20T19:58:56Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-10-22T17:51:30Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6122#issuecomment-3433523893)

/remove-lifecycle stale

- 2025-10-22T17:51:31Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-01-20T18:26:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6122#issuecomment-3774338165)
- 2026-01-20T18:26:37Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-01-21T03:52:14Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6122#issuecomment-3776008034)

/remove-lifecycle stale

- 2026-01-21T03:52:16Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-04-21T03:55:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6122#issuecomment-4285815785)
- 2026-04-21T03:55:37Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-21T12:32:01Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6122#issuecomment-4288540972)

/remove-lifecycle stale
/important-long-term

- 2026-04-21T12:32:03Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-07-20T12:44:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6122#issuecomment-5022366340)
- 2026-07-20T12:44:49Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-10-18T00:28:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6122#issuecomment-6243729709)
- 2026-10-18T00:29:00Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-11-17T01:28:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/6122#issuecomment-6934966393)
- 2026-11-17T01:29:00Z · @kubernetes-prow closed this (not_planned)
- 2026-11-17T01:29:01Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/6122#issuecomment-6934968840)
