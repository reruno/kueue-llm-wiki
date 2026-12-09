---
kind: issue
number: 9466
title: "[Fair Sharing] Extend nominal-first priority to cohort-level nominal quotas in hierarchical setups"
url: "https://github.com/kubernetes-sigs/kueue/issues/9466"
state: closed
state_reason: completed
author: "mukund-wayve"
author_association: CONTRIBUTOR
created: 2026-02-25T08:26:43Z
updated: 2026-10-27T11:17:03Z
closed: 2026-10-27T11:17:03Z
labels: ["kind/bug", "lifecycle/stale", "priority/important-longterm"]
milestone: null
assignees: ["amitaekbote"]
participants: ["amitaekbote", "amy", "mukund-wayve", "tenzen-y"]
mentioned: ["amitaekbote", "mukund-wayve", "pajakd"]
issue_type: null
parent: null
sub_issues: []
closed_by: [13307]
reactions: 0
comments: 9
---

# Issue #9466: [Fair Sharing] Extend nominal-first priority to cohort-level nominal quotas in hierarchical setups

## Description

**What happened**:

PR #9407 (fixing #9406) ensures that workloads fitting within their ClusterQueue's nominal quota are prioritized in fair sharing admission ordering and preemption, regardless of the CQ's DRS from borrowing on other flavors. 

However, this fix only operates at the CQ level.
In hierarchical cohort setups, the same class of bug exists at the cohort level. A cohort has its own nominal quota in addition to it's ClusterQueues' quota, and descendants of that cohort should have preferential access to resources within that cohort's nominal allocation. Today, even with #9407, the DRS comparison at an ancestor cohort can deprioritize a workload whose entire subtree is within nominal — solely because of borrowing on a different flavor.

**What you expected to happen**:

The nominal-first principle should apply at every level of the cohort hierarchy: if a workload's usage (including the incoming workload) stays within the nominal quota of its ancestor cohort for the contested flavor-resources, that workload should be preferred at that level of comparison — regardless of the ancestor's aggregate DRS from borrowing on other flavors.

**How to reproduce it (as minimally and precisely as possible)**:

Setup — two flavors (h100-reserved, a10-spot), hierarchical cohort tree:

```
Root
├── Cohort1 (own nominalQuota: 40 h100-reserved GPUs — shared pool for its members)
│   ├── CQ-A  (nominal: 10 h100-reserved, using 8; borrowing 200 a10-spot from Root)
│   └── CQ-B  (nominal: 20 h100-reserved, using all 20 — fully utilized, nothing to lend)
│
└── Cohort2 (no own quota)
    └── CQ-C  (nominal: 30 h100-reserved, using 28)
```

CQ-A submits a workload needing 5 h100-reserved GPUs:
- CQ-A usage becomes 13, exceeding CQ-A's nominal of 10 — #9407 does not apply.
- CQ-B is fully utilizing its 20 GPUs — there is nothing to borrow from CQ-B.
- The extra 3 GPUs come from Cohort1's own shared pool of 40.
- Cohort1 SubtreeQuota = 40 (own) + 10 (CQ-A) + 20 (CQ-B) = 70. Cohort1 usage = 13 + 20 = 33, within 70. Cohort1 is not borrowing from Root.

CQ-C submits a workload needing 5 h100-reserved GPUs:
- CQ-C usage becomes 33, exceeding CQ-C's nominal of 30.
- Cohort2 SubtreeQuota = 30 (CQ-C only, no own quota). Usage = 33 > 30. Cohort2 must borrow from Root.

Observed: At the Root-level comparison, Cohort1 has higher DRS (inflated by 200 a10-spot borrowing), so CQ-C's workload is ordered first — even though CQ-C's cohort needs to borrow from Root while CQ-A's cohort is using its own shared pool.

Expected: CQ-A's workload should be preferred. CQ-A is using resources from Cohort1's own shared pool — not borrowing from CQ-B (which has nothing to spare), and not borrowing from Root. Cohort1's a10-spot borrowing should not block its members from accessing Cohort1's own h100-reserved quota.

The same issue applies to fair sharing preemption: if CQ-A needs to preempt a workload from CQ-C to fit, the DRS strategy gate may block the preemption because Cohort1's DRS exceeds Cohort2's DRS — even though Cohort1 is within its own nominal quota for the contested resource.

**Anything else we need to know?**:

This was identified by @pajakd [during review of PR #9407](https://github.com/kubernetes-sigs/kueue/pull/9407#issuecomment-3943059429):
> This PR looks good but will work for using nominal quota of CQ. But in more complex hierarchies, there could be a nominal quota of a cohort for which the descendants of that cohort should have a preferential access, right?
>
> CQ1 -> Cohort1 -> Root
> CQ2 -> Cohort2 -> Root
>
> In the above example if CQ1 and CQ2 were competing for nominal quota in Cohort1, then CQ1 should be preferred, regardless if it is borrowing more in some other flavor.

**Environment**: 

Kubernetes version (use kubectl version): v1.33.5
Kueue version (use git describe --tags --dirty --always): v0.15.2
Cloud provider or hardware configuration: Azure Kubernetes Service
OS (e.g: cat /etc/os-release): Linux

## Timeline

- 2026-02-25T08:26:45Z · @mukund-wayve labels: added `kind/bug`
- 2026-02-25T08:30:12Z · @mukund-wayve referenced in PR [#9407](https://github.com/kubernetes-sigs/kueue/pull/9407)
- 2026-02-26T11:01:19Z · @gabesaba referenced in PR [#9494](https://github.com/kubernetes-sigs/kueue/pull/9494)

### 2026-02-28T08:44:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9466#issuecomment-3976687091)

/assign @mukund-wayve

- 2026-02-28T08:44:21Z · @k8s-ci-robot assigned @mukund-wayve
- 2026-05-27T19:05:37Z · @mukund-wayve referenced in PR [#11695](https://github.com/kubernetes-sigs/kueue/pull/11695)
- 2026-05-29T09:10:44Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9466#issuecomment-4573000768)
- 2026-05-29T09:10:47Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-06-28T09:25:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/9466#issuecomment-4825514692)
- 2026-06-28T09:25:50Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-07-14T17:03:15Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9466#issuecomment-4971856864)

/priority important-longterm

- 2026-07-14T17:03:18Z · @kubernetes-prow labels: added `priority/important-longterm`

### 2026-07-14T17:04:54Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9466#issuecomment-4971871093)

/remove-lifecycle rotten

- 2026-07-14T17:04:56Z · @kubernetes-prow labels: removed `lifecycle/rotten`

### 2026-07-14T17:06:12Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9466#issuecomment-4971882942)

cc/ @amitaekbote

### 2026-07-14T17:06:29Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9466#issuecomment-4971885548)

/unassign @mukund-wayve

- 2026-07-14T17:06:32Z · @kubernetes-prow unassigned @mukund-wayve

### 2026-07-14T17:22:12Z · @amitaekbote commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9466#issuecomment-4972033243)

/assign @amitaekbote

- 2026-07-14T17:22:15Z · @kubernetes-prow assigned @amitaekbote
- 2026-07-21T20:42:43Z · @amitaekbote referenced in PR [#13307](https://github.com/kubernetes-sigs/kueue/pull/13307)
- 2026-10-22T10:38:57Z · @pajakd referenced in issue [#17612](https://github.com/kubernetes-sigs/kueue/issues/17612)
- 2026-10-22T16:40:00Z · @mukund-wayve referenced in issue [#17630](https://github.com/kubernetes-sigs/kueue/issues/17630)
- 2026-10-22T21:20:25Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9466#issuecomment-6351568484)
- 2026-10-22T21:20:27Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-10-27T11:17:04Z · @kubernetes-prow closed this (completed)
