---
kind: issue
number: 8357
title: "TAS NodeHotSwap: make sure QueueSecondPassIfNeeded removes workload from second-queue pass if no longer needed"
url: "https://github.com/kubernetes-sigs/kueue/issues/8357"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-12-19T09:34:01Z
updated: 2026-01-15T17:43:39Z
closed: 2026-01-15T17:43:39Z
labels: ["priority/important-soon", "kind/cleanup"]
milestone: null
assignees: ["skools-here"]
participants: ["mimowo", "skools-here"]
mentioned: ["mbobrovskyi", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8431]
reactions: 0
comments: 3
---

# Issue #8357: TAS NodeHotSwap: make sure QueueSecondPassIfNeeded removes workload from second-queue pass if no longer needed

## Description

**What would you like to be cleaned**:

Make sure workload controller calling QueueSecondPassIfNeeded would remove the workload from second pass queue if no longer needed there.

The scenario:
1. node failure controller adds the unhealthyNodes to the workload
2. workload controller adds the workload to QueueSecondPassIfNeeded
3. node failure controller removes the node from unhealtyNodes becuase the node is now healthy
Issue: workload controller does not remove the workload from QueueSecondPassIfNeeded

**Why is this needed**:

To avoid potential race condition bugs, and make the interaction between controllers easier.

## Timeline

- 2025-12-19T09:34:02Z · @mimowo labels: added `kind/cleanup`

### 2025-12-19T09:34:37Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8357#issuecomment-3674294734)

This is follow up to https://github.com/kubernetes-sigs/kueue/issues/8258
cc @PBundyra @mbobrovskyi

- 2025-12-19T09:34:50Z · @mimowo referenced in issue [#8258](https://github.com/kubernetes-sigs/kueue/issues/8258)

### 2025-12-19T09:35:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8357#issuecomment-3674295917)

/priority important-soon

- 2025-12-19T09:35:03Z · @k8s-ci-robot labels: added `priority/important-soon`

### 2025-12-30T09:15:01Z · @skools-here commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8357#issuecomment-3698751726)

/assign

- 2025-12-30T09:15:03Z · @k8s-ci-robot assigned @skools-here
- 2025-12-30T09:37:32Z · @skools-here referenced in PR [#8431](https://github.com/kubernetes-sigs/kueue/pull/8431)
- 2026-01-15T17:43:39Z · @k8s-ci-robot closed this (completed)
- 2026-01-16T10:01:20Z · @mimowo referenced in PR [#8621](https://github.com/kubernetes-sigs/kueue/pull/8621)
- 2026-11-16T19:12:26Z · @anguszzzz referenced in issue [#18920](https://github.com/kubernetes-sigs/kueue/issues/18920)
- 2026-11-16T19:44:32Z · @anguszzzz referenced in PR [#18922](https://github.com/kubernetes-sigs/kueue/pull/18922)
