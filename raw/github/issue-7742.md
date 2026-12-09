---
kind: issue
number: 7742
title: "MultiKueue: cleanup code redundant \"retry\" inside multikueuecluster.go‎"
url: "https://github.com/kubernetes-sigs/kueue/issues/7742"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-18T20:00:02Z
updated: 2025-12-16T11:58:11Z
closed: 2025-12-16T11:58:11Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow", "olekzabl"]
mentioned: ["hdp617", "mszadkow", "olekzabl"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7810, 8144]
reactions: 0
comments: 6
---

# Issue #7742: MultiKueue: cleanup code redundant "retry" inside multikueuecluster.go‎

## Description

**What would you like to be cleaned**:

The helper functions return the redundant "retry" and "err" values.

See discussion in https://github.com/kubernetes-sigs/kueue/pull/7570#discussion_r2535514225

**Why is this needed**

To make the code easier to reason about.

## Timeline

- 2025-11-18T20:00:03Z · @mimowo labels: added `kind/cleanup`

### 2025-11-18T20:00:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7742#issuecomment-3549357740)

cc @olekzabl @mszadkow @hdp617

- 2025-11-18T20:01:03Z · @mimowo referenced in PR [#7570](https://github.com/kubernetes-sigs/kueue/pull/7570)

### 2025-11-18T23:52:56Z · @olekzabl commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7742#issuecomment-3549932610)

I'm not sure if this `retry` is redundant; see [this comment](https://github.com/kubernetes-sigs/kueue/pull/7570#discussion_r2539980847).

- 2025-11-19T13:48:22Z · @mimowo changed the title from "MultiKueue: don't propagate redundant \"retry\" inside multikueuecluster.go‎"
- 2025-11-19T13:48:32Z · @mimowo changed the title from "MultiKueue: clwanup code redundant \"retry\" inside multikueuecluster.go‎"

### 2025-11-19T13:50:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7742#issuecomment-3552812606)

I propose to move the discussion here. Yes in the current form it is not redundant due to non idiomatic handling of failure scenarios, which we could improve imo. For example error on reading a file really could be retried.

### 2025-11-21T09:33:43Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7742#issuecomment-3562170160)

/assign

- 2025-11-21T09:33:45Z · @k8s-ci-robot assigned @mszadkow
- 2025-11-21T13:07:27Z · @mszadkow referenced in PR [#7810](https://github.com/kubernetes-sigs/kueue/pull/7810)
- 2025-11-24T12:36:44Z · @k8s-ci-robot closed this (completed)

### 2025-11-24T12:44:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7742#issuecomment-3570619570)

/reopen 
to address the follow ups mentioned in https://github.com/kubernetes-sigs/kueue/pull/7810#discussion_r2556092255:
1. for secrets we can skip Reconcile, because we already have an event handler
2. for ClusterProfiles we could follow the same pattern and skip Reconcile on NotFound (requires adding event handler)

I think both are nice-to-haves, because the only consequence is that we would often schedule Reconciles rather than wait on user's action to add the resource. OTOH, this is miconfiguration, so it is not a big deal.

- 2025-11-24T12:44:58Z · @k8s-ci-robot reopened this
- 2025-11-24T12:44:59Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7742#issuecomment-3570619966)
- 2025-12-09T12:03:38Z · @mszadkow referenced in PR [#8144](https://github.com/kubernetes-sigs/kueue/pull/8144)
- 2025-12-16T11:58:11Z · @k8s-ci-robot closed this (completed)
