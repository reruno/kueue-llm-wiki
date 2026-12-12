---
kind: issue
number: 9345
title: "[FairSharing] Scheduler chooses workload resulting in unbalanced DRS"
url: "https://github.com/kubernetes-sigs/kueue/issues/9345"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2026-02-18T15:50:07Z
updated: 2026-09-21T18:30:14Z
closed: 2026-09-21T18:30:14Z
labels: ["kind/bug", "priority/important-longterm"]
milestone: null
assignees: ["apullo777"]
participants: ["amy", "apullo777", "gabesaba", "mimowo", "mukund-wayve"]
mentioned: ["apullo777", "gabesaba", "mimowo", "mukund-wayve", "olekzabl"]
issue_type: null
parent: null
sub_issues: []
closed_by: [13729]
reactions: 1
comments: 15
---

# Issue #9345: [FairSharing] Scheduler chooses workload resulting in unbalanced DRS

## Description

**What happened**:
During each scheduling cycle, we consider at most 1 workload from each CQ. In certain scenarios, this results in Kueue making scheduling decisions leading to an unfair DominantResourceShare (DRS).

Consider the following scenario:

```
- Root Cohort (4 GPU)
  - CQ-A (0 GPU)
  - CQ-B (0 GPU)
```

Suppose that each workload requests 1 GPU, and that this sequence of events occur:

```
t0: create a0, a1
t1: a0, a1 schedule; DRS(CQ-A): 500
t2: create a2, b0, b1
t3: a2, b0 schedule; DRS(CQ-A): 750, DRS(CQ-B): 250
```
**What you expected to happen**:

The "correct" scheduling decision would have been to schedule both workloads from CQ-B. Many other variations of this can occur (workloads in 1 queue request more resources; another queue has a lower FairSharing weight), but it boils down to the fact that the right scheduling order should be to go deeper into 1 CQ, before scheduling a workload from the other CQ.

**How to reproduce it (as minimally and precisely as possible)**:

**Anything else we need to know?**:
This problem is less pronounced as long as preemption is possible.

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2026-02-18T15:50:09Z · @gabesaba labels: added `kind/bug`
- 2026-02-18T15:53:06Z · @gabesaba referenced in PR [#9346](https://github.com/kubernetes-sigs/kueue/pull/9346)

### 2026-02-19T21:25:33Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9345#issuecomment-3930170818)

@gabesaba What does this mean in practice? Like is it a brief period of preemptions while the tree is balancing correctly?

### 2026-02-20T09:52:11Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9345#issuecomment-3932752855)

> [@gabesaba](https://github.com/gabesaba) What does this mean in practice? Like is it a brief period of preemptions while the tree is balancing correctly?

Exactly. As long as preemptions are enabled and completed quickly, this is not a big issue. If preemptions are disabled, however, then this issue can result in longer lasting unfairness.

### 2026-02-20T17:09:01Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9345#issuecomment-3936092303)

@gabesaba I see. To clarify... when would the DRS tree be used then? Is this for something like admission fairsharing + preemption off?

- 2026-05-21T17:29:41Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9345#issuecomment-4510856195)
- 2026-05-21T17:29:43Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-05-21T18:10:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9345#issuecomment-4511240698)

/remove-lifecycle stale

- 2026-05-21T18:10:36Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-05-21T18:14:44Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9345#issuecomment-4511292116)

/priority important-longterm

- 2026-05-21T18:14:48Z · @k8s-ci-robot labels: added `priority/important-longterm`

### 2026-07-06T12:51:09Z · @mukund-wayve commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9345#issuecomment-4892987168)

I'm stumbling into this now. I think this was always happening in our clusters. But I found the root issue only now. This causes significant workload churn. I see that we are going through cycles of wasteful admissions and in <~5-10 minutes, all of those workloads admitted in that duration are preempted. 

You can see this in action in these images:

<img width="1388" height="257" alt="Image" src="https://github.com/user-attachments/assets/b76396f7-df82-4011-b8cc-5ae6f8545f06" />

Yellow CQ borrows more and then is later preempted by the Green CQ because Yellow CQ ends up with a higher fair share value than Green CQ.

How the CQ Fair share looks:

<img width="418" height="214" alt="Image" src="https://github.com/user-attachments/assets/aa905e98-6612-4a1e-8dcc-2c537c171e61" />

### 2026-07-06T12:53:55Z · @mukund-wayve commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9345#issuecomment-4893011189)

@gabesaba is your suggestion then to try to admit multiple workloads per CQ per cycle so that this imbalance doesn't happen in the first place? I might give that a try

### 2026-07-06T13:11:26Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9345#issuecomment-4893176111)

@mukund-wayve one approach we discussed internally in the past (also with @olekzabl) was to pick two items from each CQ (or any fixed number). 

Then, we nominate all the first CQ workloads, and process according to the iterator. Once we admit a workload from a CQ, we need to replace the previous one in the list, finding its new position (re-computing the DRS for the CQ). 

Then we continue processing the list but once we admit the second workload from the CQ we interrupt the scheduling cycle. 

This way we ensure two things:
1. if there is a CQ which has low DRS we will keep admitting its workloads first (fixing the bug)
2. in the typical balanced DRS situation we don't look beyong a fixed number of workloads (2) per CQ so it does not change the asymptotic complexity

- 2026-07-06T18:38:07Z · @kubernetes-prow referenced in PR [#12834](https://github.com/kubernetes-sigs/kueue/pull/12834)

### 2026-07-14T17:00:18Z · @mukund-wayve commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9345#issuecomment-4971831963)

This is up for grabs! I haven’t been able to find time to fix this yet. It would be great if someone could pick this up and help move it forward.

### 2026-07-14T17:12:28Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9345#issuecomment-4971937786)

@mimowo let me know if you have someone in mind on your end. Otherwise was gonna ask wg-batch channel.

### 2026-07-14T17:17:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9345#issuecomment-4971990553)

This is a difficult task, discussing in wg batch is a good idea. I don't have anyone in mind, but better to choose someone with scheduler exp

### 2026-07-14T17:27:56Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9345#issuecomment-4972087147)

maybe @apullo777 would like trying. That would be great fro. my PoV

### 2026-07-14T20:08:23Z · @apullo777 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9345#issuecomment-4973512820)

Happy to take a look at this, thanks @mimowo

/assign

I reproduced the issue and reviewed #12834. The overall approach looks reasonable, and I would be happy to carry it forward in a fresh PR based on @mukund-wayve's work, with attribution :)

- 2026-07-14T20:08:25Z · @kubernetes-prow assigned @apullo777

### 2026-07-15T12:33:46Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9345#issuecomment-4980613059)

@apullo777 please tag me when the pr is ready. Thank you for picking it up!

- 2026-07-26T17:25:35Z · @apullo777 referenced in issue [#13495](https://github.com/kubernetes-sigs/kueue/issues/13495)
- 2026-07-27T00:08:56Z · @apullo777 referenced in PR [#13496](https://github.com/kubernetes-sigs/kueue/pull/13496)
- 2026-07-28T01:06:29Z · @mimowo referenced in PR [#13556](https://github.com/kubernetes-sigs/kueue/pull/13556)
- 2026-07-31T06:30:44Z · @amy referenced in issue [#13695](https://github.com/kubernetes-sigs/kueue/issues/13695)
- 2026-08-02T23:35:49Z · @apullo777 referenced in PR [#13729](https://github.com/kubernetes-sigs/kueue/pull/13729)
- 2026-08-18T17:06:39Z · @apullo777 referenced in issue [#14596](https://github.com/kubernetes-sigs/kueue/issues/14596)
- 2026-08-24T20:23:15Z · @amy referenced in PR [#14605](https://github.com/kubernetes-sigs/kueue/pull/14605)
- 2026-09-21T18:30:14Z · @kubernetes-prow closed this (completed)
- 2026-12-12T03:18:58Z · @apullo777 referenced in issue [#21055](https://github.com/kubernetes-sigs/kueue/issues/21055)
