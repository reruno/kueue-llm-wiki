---
kind: issue
number: 9734
title: "Historical Usage Fair Sharing: half-life based score for cohort-level scheduling and preemption"
url: "https://github.com/kubernetes-sigs/kueue/issues/9734"
state: open
author: "mukund-wayve"
author_association: CONTRIBUTOR
created: 2026-03-07T07:44:34Z
updated: 2026-12-04T09:26:12Z
closed: null
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mimowo", "mukund-wayve"]
mentioned: ["aawayve", "atosatto"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 3
comments: 8
---

# Issue #9734: Historical Usage Fair Sharing: half-life based score for cohort-level scheduling and preemption

## Description

**What would you like to be added**:

An alternative fair sharing mode that uses half-life decayed historical resource usage for cohort-level admission ordering and preemption. This extends the mechanism from Admission Fair Sharing (KEP-4136), currently scoped to ordering LocalQueues within a single ClusterQueue to both ordering and preempting ClusterQueues within a cohort. It coexists alongside the current Dominant Resource Share (DRS) from KEP-1714 as a configurable option.

Where DRS answers "who is borrowing the most right now?", historical usage answers "who has consumed the most over time?" — giving the system memory of past consumption. The mode is configured globally in the Kueue FairSharing config, with observability through CQ status fields and Prometheus metrics.

**Why is this needed**:

DRS is point-in-time and has no memory of past consumption. This creates problems for organizations where teams budget compute as a percentage of the cluster over a longer period (e.g., a week) but have bursty workloads:

1. A team idle for six days that bursts on day seven is immediately penalized by DRS, even though their cumulative usage is well within their fair share.
2. A CQ that just finished consuming most of the cohort for a week gets DRS = 0 the moment its workloads complete — identical to a CQ that has been idle for months. Both get full scheduling and preemption power immediately.
3. Two CQs with identical current borrowing are treated equally by DRS, even if one has been borrowing for a week and the other started five minutes ago.

KEP-1714 explicitly listed historical data as a non-goal but noted the design should be "expandable to support history-based Fair Sharing without major redesign." KEP-4136 introduced half-life decay for intra-CQ ordering but acknowledged cohort-level scope as future work. This feature closes that gap and I believe will be a significant improvement in the fair sharing offering of Kueue.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-03-07T07:44:34Z · @mukund-wayve labels: added `kind/feature`

### 2026-03-07T07:47:52Z · @mukund-wayve commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9734#issuecomment-4015878819)

I'm happy to raise a KEP for this

- 2026-03-07T13:21:38Z · @mukund-wayve referenced in PR [#9737](https://github.com/kubernetes-sigs/kueue/pull/9737)
- 2026-03-07T15:24:22Z · @mukund-wayve referenced in PR [#9738](https://github.com/kubernetes-sigs/kueue/pull/9738)
- 2026-03-09T18:25:54Z · @mukund-wayve referenced in PR [#9770](https://github.com/kubernetes-sigs/kueue/pull/9770)
- 2026-04-01T10:54:01Z · @mimowo referenced in issue [#10261](https://github.com/kubernetes-sigs/kueue/issues/10261)
- 2026-05-29T16:03:17Z · @mimowo referenced in issue [#11833](https://github.com/kubernetes-sigs/kueue/issues/11833)
- 2026-06-05T08:39:45Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9734#issuecomment-4629688882)
- 2026-06-05T08:39:47Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-07-05T09:00:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/9734#issuecomment-4885468544)
- 2026-07-05T09:00:59Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-07-20T08:55:10Z · @mimowo referenced in issue [#13209](https://github.com/kubernetes-sigs/kueue/issues/13209)
- 2026-10-17T04:49:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/9734#issuecomment-6229827639)
- 2026-10-17T04:50:01Z · @kubernetes-prow closed this (not_planned)
- 2026-10-17T04:50:03Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/9734#issuecomment-6229828933)

### 2026-11-12T18:48:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9734#issuecomment-6832814776)

/reopen

- 2026-11-12T18:48:42Z · @mimowo reopened this

### 2026-11-12T18:48:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9734#issuecomment-6832822733)

cc @atosatto

### 2026-12-04T09:26:12Z · @mukund-wayve commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9734#issuecomment-7407326601)

@aawayve is actively looking into this. We are looking to launch this internally in the next couple of weeks and raise KEP + implementation upstream soon after
