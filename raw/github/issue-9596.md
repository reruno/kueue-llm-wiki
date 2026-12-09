---
kind: issue
number: 9596
title: "Preemtion toleration support"
url: "https://github.com/kubernetes-sigs/kueue/issues/9596"
state: closed
state_reason: not_planned
author: lukasmrtvy
author_association: NONE
created: 2026-02-28T07:25:42Z
updated: 2026-10-17T14:56:07Z
closed: 2026-10-17T14:56:06Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["kannon92", "lukasmrtvy", "mukund-wayve", "vladikkuzn"]
mentioned: ["lukasmrtvy", "mimowo", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 2
comments: 8
---

# Issue #9596: Preemtion toleration support

## Description

**What would you like to be added**:
It would be nice to have support for Preemption toleration https://scheduler-plugins.sigs.k8s.io/docs/plugins/preemptiontoleration/, as Kueue works differently from the default scheduler

**Why is this needed**:
With annotations similar to:
```
    preemption-toleration.scheduling.x-k8s.io/minimum-preemptable-priority: "10000"
    preemption-toleration.scheduling.x-k8s.io/toleration-seconds: "3600"
```
one can define the minimum run time of the workload before preemption can happen

Related https://github.com/kubernetes-sigs/kueue/issues/7990

Ref 
https://scheduler-plugins.sigs.k8s.io/docs/kep/205-preemption-toleration/readme/

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-02-28T07:25:42Z · @lukasmrtvy labels: added `kind/feature`
- 2026-02-28T07:26:19Z · @lukasmrtvy referenced in issue [#7990](https://github.com/kubernetes-sigs/kueue/issues/7990)

### 2026-03-01T18:47:34Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9596#issuecomment-3980755182)

I wonder if we could leverage https://github.com/kubernetes-sigs/kueue/pull/9120 instead.

Changing "boost" upon runtime seems like another good use case.

cc @mimowo @vladikkuzn

### 2026-03-08T15:56:17Z · @mukund-wayve commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9596#issuecomment-4019344261)

We would like to have something similar as well. The priority boost introduced in #9120 could help, for example by setting a high priority boost immediately after a workload starts and then reducing it after a checkpoint is made or the minimum duration is reached. However, this is hard to reason about, and the workload could still be preempted for reasons such as fair sharing. It is currently not possible to guarantee that a workload will run for at least X minutes, which would be very helpful

### 2026-03-20T03:30:50Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9596#issuecomment-4095208260)

Please review https://github.com/epam/kubernetes-kueue/blob/priority-boost-controller/cmd/experimental/priority-boost-controller/README.md
I think we can continue the collaboration on https://github.com/kubernetes-sigs/kueue/pull/9959 if it suites your needs

- 2026-06-18T04:18:32Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9596#issuecomment-4737975370)
- 2026-06-18T04:18:35Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-06-18T08:33:16Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9596#issuecomment-4739716393)

@lukasmrtvy please close the issue if priority booster has suited you

- 2026-07-18T08:54:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/9596#issuecomment-5010660060)
- 2026-07-18T08:54:49Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-07-23T10:36:11Z · @dkaluza referenced in issue [#13396](https://github.com/kubernetes-sigs/kueue/issues/13396)
- 2026-08-17T11:36:22Z · @dkaluza referenced in PR [#14554](https://github.com/kubernetes-sigs/kueue/pull/14554)
- 2026-10-17T14:56:01Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/9596#issuecomment-6235376795)
- 2026-10-17T14:56:06Z · @kubernetes-prow closed this (not_planned)
- 2026-10-17T14:56:07Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/9596#issuecomment-6235377820)
- 2026-11-07T02:47:18Z · @tenzen-y referenced in PR [#17559](https://github.com/kubernetes-sigs/kueue/pull/17559)
