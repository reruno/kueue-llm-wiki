---
kind: issue
number: 2404
title: "Distinguish between Preemption due to reclamation and fair sharing"
url: "https://github.com/kubernetes-sigs/kueue/issues/2404"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-06-12T13:47:55Z
updated: 2024-07-10T15:28:57Z
closed: 2024-07-10T15:28:57Z
labels: ["kind/feature"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["alculquicondor", "trasc", "vladikkuzn"]
mentioned: ["alculquicondor", "gabesaba", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2411, 2629]
reactions: 2
comments: 5
---

# Issue #2404: Distinguish between Preemption due to reclamation and fair sharing

## Description

**What would you like to be added**:

An additional reason in the Preemption condition to indicate that the preemption was due to fair sharing and not regular reclamation.

The current reason for reclamation or fair sharing is `InCohort`

We could have: `InCohortReclamation` and `InCohortFairSharing`.

**Why is this needed**:

For better visibility

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-06-12T13:47:55Z · @alculquicondor labels: added `kind/feature`

### 2024-06-14T01:25:42Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2404#issuecomment-2167044988)

/assign

- 2024-06-14T01:25:44Z · @k8s-ci-robot assigned @vladikkuzn
- 2024-06-14T02:19:44Z · @vladikkuzn referenced in PR [#2411](https://github.com/kubernetes-sigs/kueue/pull/2411)

### 2024-06-14T10:15:56Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2404#issuecomment-2167711713)

@alculquicondor
https://github.com/kubernetes-sigs/kueue/blob/6ecaa877ee65791e6333f147fafcbb7888039a03/pkg/scheduler/scheduler.go#L247-L251

If Assigment is borrowing then the reason should be InCohortFairSharing? Or should the decision be based on `enableFairSharing` of Preemptor?
https://github.com/kubernetes-sigs/kueue/blob/45eee46b1c1264a8a025d0a811de78e99fbc7abb/pkg/scheduler/preemption/preemption.go#L49-L59

### 2024-06-17T12:15:52Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2404#issuecomment-2173242769)

I think the decision is based entirely on the preemptor. If the preemptor fits in the nominal quota of its ClusterQueue, then it's preempting others that are borrowing its quota.
Otherwise, it's past the nominal quota, meaning that it's using resources from the fair share.

Note that whether fair sharing is enabled is global.

/assign @vladikkuzn

### 2024-06-17T12:16:14Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2404#issuecomment-2173243430)

cc @gabesaba

### 2024-06-18T15:05:30Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2404#issuecomment-2176335679)

> I think the decision is based entirely on the preemptor. If the preemptor fits in the nominal quota of its ClusterQueue, then it's preempting others that are borrowing its quota.
> Otherwise, it's past the nominal quota, meaning that it's using resources from the fair share.

Also, if the preemptor and preemptee are in the same cluster queue we can say it's a simple priority based eviction (no quota is reclaimed from a borrower)

- 2024-07-10T15:28:57Z · @k8s-ci-robot closed this (completed)
- 2024-07-16T19:29:47Z · @vladikkuzn referenced in PR [#2629](https://github.com/kubernetes-sigs/kueue/pull/2629)
