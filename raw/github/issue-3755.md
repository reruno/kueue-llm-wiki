---
kind: issue
number: 3755
title: "TAS: Better accuracy of scheduling by tighter integration with kube-scheduler"
url: "https://github.com/kubernetes-sigs/kueue/issues/3755"
state: open
author: mimowo
author_association: MEMBER
created: 2024-12-06T14:55:56Z
updated: 2026-10-19T20:42:37Z
closed: null
labels: ["kind/feature", "wg/workload-aware-scheduling"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["helayoty", "mimowo", "sohankunkerkar", "tenzen-y", "ZiMengSheng"]
mentioned: ["mwielgus", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 4
comments: 15
---

# Issue #3755: TAS: Better accuracy of scheduling by tighter integration with kube-scheduler

## Description

**What would you like to be added**:

Improve accuracy of Topology-Aware Scheduling by respecting PodTemplate settings which are currently ignored by could block actual scheduling of pods at the kube-scheduler level. For example pod affinities and anti-affinities.

One option is tighter integration with kube-scheduler, similarly as ClusterAutoscaler does, however it may entail worse performance. Another option, is to gradually improve scheduling accuracy based on user feedback, but replicating the most commonly user properties (as currently we support tolerations).

**Why is this needed**:

TAS may currently schedule workloads which are unschedulable at the kube-scheduler level. Giving early feedback to users why such workloads cannot be scheduled would improve user experience.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-12-06T14:55:56Z · @mimowo labels: added `kind/feature`

### 2024-12-06T14:56:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3755#issuecomment-2523430616)

cc @mwielgus @mwysokin @tenzen-y

- 2024-12-06T14:56:30Z · @mimowo changed the title from "TAS: Better accuracy of scheduling"
- 2024-12-06T14:56:45Z · @mimowo changed the title from "TAS: Better accuracy of scheduling - likely by tighter integration with kube-scheduler"
- 2025-03-06T15:01:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3755#issuecomment-2704103136)
- 2025-03-06T15:01:58Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-03-06T23:44:54Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3755#issuecomment-2705185777)

/remove-lifecycle stale

- 2025-03-06T23:44:56Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-03-13T09:44:09Z · @tenzen-y referenced in PR [#4542](https://github.com/kubernetes-sigs/kueue/pull/4542)
- 2025-03-13T10:17:24Z · @mimowo referenced in issue [#4571](https://github.com/kubernetes-sigs/kueue/issues/4571)
- 2025-06-05T00:10:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3755#issuecomment-2942093743)
- 2025-06-05T00:10:08Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-05T06:43:39Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3755#issuecomment-2942959481)

/remove-lifecycle stale

- 2025-06-05T06:43:47Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-09-03T06:51:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3755#issuecomment-3247910938)
- 2025-09-03T06:51:38Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-10-03T07:29:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3755#issuecomment-3364597394)
- 2025-10-03T07:29:21Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-10-03T14:33:04Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3755#issuecomment-3365938977)

/remove-lifecycle rotten

- 2025-10-03T14:33:07Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2025-12-28T02:24:39Z · @ZiMengSheng referenced in koordinator-sh/koordinator issue [#2754](https://github.com/koordinator-sh/koordinator/issues/2754)
- 2025-12-28T02:28:48Z · @ZiMengSheng referenced in koordinator-sh/koordinator PR [#2755](https://github.com/koordinator-sh/koordinator/pull/2755)
- 2026-01-01T14:36:13Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3755#issuecomment-3703781534)
- 2026-01-01T14:36:15Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-01-05T03:11:53Z · @ZiMengSheng commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3755#issuecomment-3708793333)

/remove-lifecycle stale

- 2026-01-05T03:11:56Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-01-29T13:44:51Z · @mimowo referenced in issue [#8871](https://github.com/kubernetes-sigs/kueue/issues/8871)

### 2026-02-02T12:04:18Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3755#issuecomment-3834724896)

/assign

- 2026-02-02T12:04:21Z · @k8s-ci-robot assigned @sohankunkerkar

### 2026-04-14T09:21:00Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3755#issuecomment-4242756368)

FYI as in the umbrella issue: https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-4242735567. We already have the [scheduler-library](https://github.com/kubernetes-sigs/scheduler-library). I think the plan here is to do the Alpha integration of with kube-scheduler, for now using our Kueue TAS, but delegating Pod scheduling / preempting simulation to the library.

### 2026-06-04T18:28:42Z · @helayoty commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3755#issuecomment-4625008087)

/wg workload-aware-scheduling

- 2026-06-04T18:28:45Z · @k8s-ci-robot labels: added `wg/workload-aware-scheduling`
- 2026-06-22T21:32:01Z · @sohankunkerkar referenced in issue [#12422](https://github.com/kubernetes-sigs/kueue/issues/12422)
- 2026-07-20T07:09:21Z · @44past4 referenced in issue [#13151](https://github.com/kubernetes-sigs/kueue/issues/13151)
- 2026-08-10T17:03:11Z · @kannon92 referenced in PR [#13349](https://github.com/kubernetes-sigs/kueue/pull/13349)
- 2026-10-19T20:41:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3755#issuecomment-6276856957)
- 2026-10-19T20:41:20Z · @kubernetes-prow labels: added `lifecycle/stale`

### 2026-10-19T20:42:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3755#issuecomment-6276880581)

/remove-lifecycle stale

- 2026-10-19T20:42:37Z · @kubernetes-prow labels: removed `lifecycle/stale`
