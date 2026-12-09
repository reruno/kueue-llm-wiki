---
kind: issue
number: 6861
title: "Preemption cycling detection / instrumentation"
url: "https://github.com/kubernetes-sigs/kueue/issues/6861"
state: closed
state_reason: not_planned
author: amy
author_association: MEMBER
created: 2025-09-16T16:16:17Z
updated: 2026-03-20T06:54:27Z
closed: 2026-03-20T06:54:26Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["amy", "mimowo"]
mentioned: ["gabesaba", "mimowo", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 13
---

# Issue #6861: Preemption cycling detection / instrumentation

## Description

**What would you like to be added**:
I'd like some mechanism to determine if a workload is entering cyclical preemptions. 

**Why is this needed**:
Seeing workloads that get preempted over 100 times using burst. I identified that some of these preemptions are due to cyclical preemptions. Regardless of the causes, I want to be able to differentiate cyclical preemptions vs "valid" preemptions. Here's the upstream reasons that could be causing this for context:
- admission candidate selection: https://github.com/kubernetes-sigs/kueue/pull/6846
- non-deterministic preemption targets selection: https://github.com/kubernetes-sigs/kueue/pull/6764
- Precision issues: https://github.com/kubernetes-sigs/kueue/issues/6774

(Less interested in fixing the causes for this issue scope. More interested in the detection part.)

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-09-16T16:16:18Z · @amy labels: added `kind/feature`

### 2025-09-16T16:16:37Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6861#issuecomment-3299474748)

cc/ @PBundyra @gabesaba

### 2025-09-16T16:19:25Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6861#issuecomment-3299483967)

Cyclic preemptions are due to bugs, so ideally once we solve all the bugs there would be no way to see the observability code works :)

### 2025-09-16T16:26:12Z · @amy commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6861#issuecomment-3299506595)

@mimowo Perhaps, but how can we externally validate that these fixes are comprehensive and that there's no more cycles? A high rate of preemption could be just a normal busy cluster, or it could be preemption cycling. Digging into each workload to determine the reasoning is a lot of effort. 

For validation, purely for testing we make the changes on an old version with cycles. Repro the issue, and see if the metrics works is one suggestion.

### 2025-09-16T16:53:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6861#issuecomment-3299593703)

> how can we externally validate that these fixes are comprehensive and that there's no more cycles?

Good question. There are various approaches probably like log analysis, or watching for the stream of events.  Then, we could look for pairs of workloads which are interleaving preemption and admission. They would be mentioning each others UIDs in their condition messages for example.

### 2025-09-16T17:03:47Z · @amy commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6861#issuecomment-3299626222)

Let's brainstorm! 🧠⛈️ The mechanism needs to be comprehensive for existing cycles today (ie did the fixes work?). And also be able to alert for cycles should they occur from future code changes.

Basically, what I don't want, is for a customer to tell me something wrong is happening in the burst space. I'd like to be proactively alerted and fix the issue ahead of time.

`There are various approaches probably like log analysis, or watching for the stream of events. Then, we could look for pairs of workloads which are interleaving preemption and admission.`
^ this is one type of cycle.

For this one: https://github.com/kubernetes-sigs/kueue/pull/6846
The cycling workload had a lot of different preemptors with drs value 1. Its because CQ with same DRS is ordered by timestamp in FIFO. This is another type.

- 2025-09-22T13:47:26Z · @gabesaba referenced in issue [#6947](https://github.com/kubernetes-sigs/kueue/issues/6947)
- 2025-12-15T17:27:10Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6861#issuecomment-3656803834)
- 2025-12-15T17:27:13Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-14T18:17:43Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6861#issuecomment-3750966805)
- 2026-01-14T18:17:47Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-02-13T19:16:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/6861#issuecomment-3898931974)
- 2026-02-13T19:16:11Z · @k8s-ci-robot closed this (not_planned)
- 2026-02-13T19:16:12Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/6861#issuecomment-3898932531)

### 2026-02-18T06:14:03Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6861#issuecomment-3918940663)

/reopen

- 2026-02-18T06:14:08Z · @k8s-ci-robot reopened this
- 2026-02-18T06:14:09Z · @k8s-ci-robot (bot): @amy: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6861#issuecomment-3918940905)
- 2026-03-20T06:54:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/6861#issuecomment-4096054354)
- 2026-03-20T06:54:26Z · @k8s-ci-robot closed this (not_planned)
- 2026-03-20T06:54:27Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/6861#issuecomment-4096055130)
