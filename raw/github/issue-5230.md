---
kind: issue
number: 5230
title: "TAS: In-Place Workload topology re-assignment when node failure"
url: "https://github.com/kubernetes-sigs/kueue/issues/5230"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-05-12T13:22:03Z
updated: 2025-06-23T09:47:18Z
closed: 2025-06-23T09:47:18Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["mimowo", "PBundyra", "tenzen-y"]
mentioned: ["mimowo", "pajakd", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #5230: TAS: In-Place Workload topology re-assignment when node failure

## Description

**What would you like to be added**:

When the nodes go to down, the scheduled and running TAS workload want to be re-assigned the new healthy Topology (node).

**Why is this needed**:

Based on disruption and autoscaling, the node could go down. In that case, we want to re-schedule the workload to proper Topology nodes.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-05-12T13:22:04Z · @tenzen-y labels: added `kind/feature`

### 2025-05-12T13:22:32Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5230#issuecomment-2872560589)

@PBundyra @pajakd @mimowo Is this a valid issue for https://github.com/kubernetes-sigs/kueue/pull/5212?

- 2025-05-12T13:23:13Z · @tenzen-y changed the title from "TAS: In-Place Workload nodes when node failure"

### 2025-05-12T16:20:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5230#issuecomment-2873206918)

sgtm

### 2025-05-13T08:33:30Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5230#issuecomment-2875543248)

Absolutely, thanks @tenzen-y! I would add that we want to assign the correct nodes without doing the whole rescheduling cycle, just eke the old assignment

### 2025-05-13T10:32:35Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5230#issuecomment-2875947483)

> Absolutely, thanks [@tenzen-y](https://github.com/tenzen-y)! I would add that we want to assign the correct nodes without doing the whole rescheduling cycle, just eke the old assignment

Thank you for checking this. Let's track the feature by this issue.

- 2025-05-13T12:03:24Z · @pajakd referenced in PR [#5184](https://github.com/kubernetes-sigs/kueue/pull/5184)
- 2025-05-15T17:29:34Z · @mimowo referenced in issue [#5002](https://github.com/kubernetes-sigs/kueue/issues/5002)
- 2025-05-16T12:41:37Z · @pajakd referenced in PR [#5272](https://github.com/kubernetes-sigs/kueue/pull/5272)
- 2025-05-19T16:12:18Z · @PBundyra referenced in PR [#5287](https://github.com/kubernetes-sigs/kueue/pull/5287)
- 2025-05-22T09:22:11Z · @mimowo referenced in issue [#5265](https://github.com/kubernetes-sigs/kueue/issues/5265)

### 2025-06-23T09:34:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5230#issuecomment-2995679850)

@PBundyra can we close this already?

- 2025-06-23T09:37:35Z · @mimowo referenced in issue [#5713](https://github.com/kubernetes-sigs/kueue/issues/5713)

### 2025-06-23T09:46:29Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5230#issuecomment-2995721019)

Yes, we merged all PRs required for the iteration of this feature, so we're good with closing it. Thank you

### 2025-06-23T09:46:41Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5230#issuecomment-2995721637)

@tenzen-y Feel free to close it

### 2025-06-23T09:47:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5230#issuecomment-2995723849)

/close

- 2025-06-23T09:47:18Z · @mimowo closed this (completed)
