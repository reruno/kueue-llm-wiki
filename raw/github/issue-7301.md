---
kind: issue
number: 7301
title: "Higher-priority workloads are blocked while a “sticky” low-priority workload is pinned to the head of the queue"
url: "https://github.com/kubernetes-sigs/kueue/issues/7301"
state: closed
state_reason: not_planned
author: ichekrygin
author_association: MEMBER
created: 2025-10-17T04:51:31Z
updated: 2026-05-04T11:25:23Z
closed: 2026-03-16T16:58:44Z
labels: ["kind/bug", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["amy", "ichekrygin", "j-skiba", "mimowo"]
mentioned: ["gabesaba", "ichekrygin", "mimowo", "mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: [10082]
reactions: 0
comments: 14
---

# Issue #7301: Higher-priority workloads are blocked while a “sticky” low-priority workload is pinned to the head of the queue

## Description

**Related issues and PRs:**

* Root cause discussion: [#6929](https://github.com/kubernetes-sigs/kueue/issues/6929)
* Sticky workload introduction: [#7157](https://github.com/kubernetes-sigs/kueue/pull/7157)

#### Summary

After the “sticky pending workload” fix introduced in [#7157](https://github.com/kubernetes-sigs/kueue/pull/7157), higher-priority workloads may become blocked behind a lower-priority workload that is pinned to the head of the queue.

The intent of the sticky behavior was to prevent starvation by keeping the workload that initiated preemption at the queue head until its preemption sequence completes. However, this also prevents newly added, higher-priority workloads from being scheduled while the sticky workload is still waiting for preemption to finish.

#### Setup

The setup is similar to [#6929](https://github.com/kubernetes-sigs/kueue/issues/6929).

**ClusterQueues:**

* `cq1`:

    * nominal CPU = 3
    * borrowingLimit = 0
    * preemption:

      ```yaml
      preemption:
        reclaimWithinCohort: Any
        withinClusterQueue: LowerPriority
      ```
* `cq2`: nominal CPU = 0, borrowingLimit = 3

**LocalQueues:**

* `lq1` and `lq2`, corresponding to `cq1` and `cq2`

**PriorityClasses:**

* `high` = 10000
* `low` = 1000

**Jobs:**

| Job | CPU | Priority  | ClusterQueue |
| --- | --- | --------- | ------------ |
| j01 | 2   | (default) | cq2          |
| j02 | 4   | low       | cq1          |
| j03 | 2   | low       | cq1         |
| j04 | 2   | high      | cq1          |

---

#### Repro Steps

1. Submit `j01` → **admitted**
2. Submit `j02` → **pending** (exceeds available CPU)
3. Submit `j03`, then `j04` in order

**Observed behavior:**

* `j03` enters scheduling cycle first and triggers preemption of `j01`
* Due to sticky logic, `j03` is pinned at the head of the queue until preemption completes
* Meanwhile, `j04` (higher priority) cannot proceed
* After several scheduling cycles `j03` is eventually admitted
* When `j04` runs next, it preempts `j03`

#### Expected behavior

When a higher-priority workload (`j04`) enters the queue, it should preempt or take precedence over lower-priority workloads, even if one of them is currently “sticky.” The sticky behavior should not override priority-based scheduling order.

#### Impact

This can lead to:

* Unintended scheduling delays for higher-priority workloads
* Inversion of expected priority ordering
* Reduced responsiveness of the scheduler under preemption-heavy workloads
* **Unordered scheduling may result in preemption churn**, as illustrated in the example where `j03` blocks `j04`, with eventual `j04` preemption of `j03`

## Timeline

- 2025-10-17T04:51:32Z · @ichekrygin labels: added `kind/bug`

### 2025-10-17T15:19:53Z · @amy commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7301#issuecomment-3416017749)

cc/ @mimowo @gabesaba @mwysokin

- 2025-10-17T15:20:41Z · @amy referenced in issue [#6970](https://github.com/kubernetes-sigs/kueue/issues/6970)

### 2025-10-17T15:36:19Z · @amy commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7301#issuecomment-3416082942)

@ichekrygin Mainly concerned about this part: "Unordered scheduling may result in preemption churn, as illustrated in the example where j03 blocks j04, with eventual j04 preemption of j03"

To clarify, do you see rapid preemption churn in your repro? 🙏 thank you for further validating the original fix.

### 2025-10-17T15:48:51Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7301#issuecomment-3416124824)

> To clarify, do you see rapid preemption churn in your repro? 🙏 Thank you for further validating the original fix.

The key point here is that if the scheduler correctly respects priority order, then `j04` should precede `j03` and therefore should not require an additional preemption in this specific example.

It’s important to recognize that if our choices are limited to either:
a. a “head-of-the-queue” blocker, or
b. suboptimal scheduling as a result of “sticky” workloads,
I would take **(b)** over **(a)** any time.

That said, I think we should explore potential scheduling and queuing designs that avoid being constrained to these two options altogether.

### 2025-10-17T15:50:17Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7301#issuecomment-3416128981)

Thank you for reporting, I believe there is indeed  some potential for improvement, but I think it requires more careful investigation, so that we do not to re-introduce the bugs fixed by the "sticky" head approach. 

If I remember correctly the main issue with considering other workloads during preemption is that it may lead to re-admitting the just preempted workloads, because they can be winning in terms of DRS with the "new head" even though they were losing in terms of DRS with the previous head. This scenario of losing DRS to one "head" workload, but winning DRS to another "head" workload was the root cause for infinite preemption loops.

I assume this follow up issue is less severe than the original ones, but let me know if you think the situation is worsened on your setup?

### 2025-10-17T15:53:27Z · @ichekrygin commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7301#issuecomment-3416137972)

> I assume this follow up issue is less severe than the original ones, 

💯 correct (IMHO).

Update: less severe

### 2025-10-17T15:53:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7301#issuecomment-3416138063)

cc @mwysokin who may also help to prioritize

### 2025-10-17T15:54:18Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7301#issuecomment-3416140248)

Sorry, correct that it is worse or correct that less severe?

EDIT: ah, ok I see update that it is "less severe" . This is great, but we should still think how to coverage on something better.

### 2025-10-17T16:11:44Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7301#issuecomment-3416207882)

> The key point here is that if the scheduler correctly respects priority order, then j04 should precede j03 and therefore should not require an additional preemption in this specific example.

To clarify, you notice this resulting in what looks like 1 extra preemption. But does not result in: `infinite preemption loops`.

### 2025-10-17T16:25:47Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7301#issuecomment-3416260209)

> To clarify, you notice this resulting in what looks like 1 extra preemption. But does not result in: infinite preemption loops.

That is correct.

- 2026-01-07T14:27:55Z · @j-skiba referenced in PR [#8450](https://github.com/kubernetes-sigs/kueue/pull/8450)
- 2026-01-15T16:26:49Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7301#issuecomment-3755706026)
- 2026-01-15T16:26:52Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-02-14T16:41:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7301#issuecomment-3902150626)
- 2026-02-14T16:41:10Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-03-16T16:58:37Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/7301#issuecomment-4069175987)
- 2026-03-16T16:58:44Z · @k8s-ci-robot closed this (not_planned)
- 2026-03-16T16:58:45Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/7301#issuecomment-4069176754)
- 2026-03-24T10:58:49Z · @j-skiba referenced in PR [#10082](https://github.com/kubernetes-sigs/kueue/pull/10082)

### 2026-05-04T11:25:23Z · @j-skiba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7301#issuecomment-4370636770)

https://github.com/kubernetes-sigs/kueue/pull/10082#issuecomment-4370632708 - proposed solution

- 2026-07-28T00:20:51Z · @amy referenced in PR [#13556](https://github.com/kubernetes-sigs/kueue/pull/13556)
- 2026-12-01T10:56:31Z · @david-gang referenced in kai-scheduler/KAI-Scheduler issue [#2274](https://github.com/kai-scheduler/KAI-Scheduler/issues/2274)
