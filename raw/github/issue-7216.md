---
kind: issue
number: 7216
title: "Add security context to in helm chart for kueueviz"
url: "https://github.com/kubernetes-sigs/kueue/issues/7216"
state: closed
state_reason: completed
author: "Coec0"
author_association: NONE
created: 2025-10-09T11:39:52Z
updated: 2026-02-17T14:25:07Z
closed: 2026-02-17T14:25:07Z
labels: ["kind/feature", "priority/important-longterm"]
milestone: null
assignees: []
participants: ["Coec0", "mimowo", "tenzen-y"]
mentioned: ["coec0"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9311, 9339]
reactions: 0
comments: 9
---

# Issue #7216: Add security context to in helm chart for kueueviz

## Description

**What would you like to be added**:

Add a predefined pod security context to the Helm chart for kueueviz (alternatively, just add the possibility to set the values).

**Why is this needed**:

If you are running with a restricted pod security profile in your cluster, you will require hardened security contexts for workloads to run them. You cannot configure this for Kueueviz today in the Helm chart.

Ideally, this would be implemented as the controller manager implements it today:

https://github.com/kubernetes-sigs/kueue/blob/baf4c2392c60c13780b554d375c8fdb87c1d2f59/charts/kueue/values.yaml#L45C1-L55C16

## Timeline

- 2025-10-09T11:39:53Z · @Coec0 labels: added `kind/feature`

### 2025-10-09T12:13:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7216#issuecomment-3385591246)

sgtm, that is an omission I think

### 2025-10-10T10:03:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7216#issuecomment-3389167075)

@Coec0  would you like to contribute a PR to align the approach with kueue-manager?

### 2025-10-10T12:31:57Z · @Coec0 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7216#issuecomment-3389839865)

> [@Coec0](https://github.com/Coec0) would you like to contribute a PR to align the approach with kueue-manager?

Yes, I will work on a PR

### 2025-10-10T12:44:48Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7216#issuecomment-3389896728)

SGTM

### 2025-11-03T12:27:48Z · @Coec0 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7216#issuecomment-3480279210)

I haven't had time to get started on this yet. If anyone else would like to take over this, please feel free to do so.

### 2025-12-19T10:46:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7216#issuecomment-3674572308)

/priority important-longterm

- 2025-12-19T10:46:22Z · @k8s-ci-robot labels: added `priority/important-longterm`

### 2025-12-19T10:46:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7216#issuecomment-3674572795)

@Coec0 any progress?

### 2025-12-19T10:53:14Z · @Coec0 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7216#issuecomment-3674592062)

> [@Coec0](https://github.com/Coec0) any progress?

No, and I am currently too busy to plan working on it. If I find the time, I will add a new comment. I would suggest letting someone else implement it.

### 2025-12-19T10:55:39Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7216#issuecomment-3674599141)

/unassign @Coec0

- 2026-02-17T10:14:47Z · @ziadmoubayed referenced in PR [#9311](https://github.com/kubernetes-sigs/kueue/pull/9311)
- 2026-02-17T14:25:07Z · @k8s-ci-robot closed this (completed)
- 2026-02-18T11:50:35Z · @ziadmoubayed referenced in PR [#9339](https://github.com/kubernetes-sigs/kueue/pull/9339)
