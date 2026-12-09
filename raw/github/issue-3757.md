---
kind: issue
number: 3757
title: "MultiKueue: Support sequential attempts to try worker clusters"
url: "https://github.com/kubernetes-sigs/kueue/issues/3757"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-12-06T15:28:34Z
updated: 2025-07-28T11:35:12Z
closed: 2025-07-28T11:35:10Z
labels: ["kind/feature"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow"]
mentioned: ["mwielgus", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 3
comments: 6
---

# Issue #3757: MultiKueue: Support sequential attempts to try worker clusters

## Description

**What would you like to be added**:

We would like to try sequentially the worker clusters, not all of them at the same time. The attempts could be time-based.

This will require at least API for controlling the time between the attempts. Also, the question -should the timeout be global, per manager, or per worker. Needs to be designed.

**Why is this needed**:

* To avoid the risk of admitting the same workload on two clusters at the same time, and thus possibly doing preemptions on both clusters
* To prioritize the use of some clusters over others. For example a user may have one cluster with reservations, and one auto-scaled. The user prefers to first try the reservation cluster, and only as a fallback try autoscaling. 
* To avoid autoscaling on multiple worker clusters at the same time.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-12-06T15:28:34Z · @mimowo labels: added `kind/feature`

### 2024-12-06T15:28:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3757#issuecomment-2523497461)

cc @mwielgus @mwysokin @tenzen-y

- 2025-03-06T16:01:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3757#issuecomment-2704272487)
- 2025-03-06T16:01:59Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-03-06T16:09:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3757#issuecomment-2704293793)

/remove-lifecycle stale

- 2025-03-06T16:09:28Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-05-27T12:30:46Z · @tenzen-y referenced in issue [#5141](https://github.com/kubernetes-sigs/kueue/issues/5141)

### 2025-05-29T06:35:07Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3757#issuecomment-2918457448)

/assign

- 2025-05-29T06:35:09Z · @k8s-ci-robot assigned @mszadkow
- 2025-05-29T08:01:45Z · @mszadkow referenced in PR [#5410](https://github.com/kubernetes-sigs/kueue/pull/5410)

### 2025-07-28T11:35:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3757#issuecomment-3126813193)

/close 
It is addressed by https://github.com/kubernetes-sigs/kueue/pull/5782

- 2025-07-28T11:35:10Z · @k8s-ci-robot closed this (completed)
- 2025-07-28T11:35:11Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3757#issuecomment-3126813494)
- 2025-07-28T11:37:04Z · @mimowo referenced in issue [#6202](https://github.com/kubernetes-sigs/kueue/issues/6202)
