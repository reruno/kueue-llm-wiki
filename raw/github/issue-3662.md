---
kind: issue
number: 3662
title: "TAS: Use ResourceFlavorWrapper and TopologyWrapper for testing"
url: "https://github.com/kubernetes-sigs/kueue/issues/3662"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-11-27T08:22:37Z
updated: 2024-12-11T08:48:05Z
closed: 2024-12-11T08:48:05Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mykysha"]
participants: ["mbobrovskyi", "mimowo", "mykysha", "PBundyra"]
mentioned: ["kaisoz", "mbobrovskyi", "mimowo", "mykysha", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3719, 3769]
reactions: 0
comments: 8
---

# Issue #3662: TAS: Use ResourceFlavorWrapper and TopologyWrapper for testing

## Description

**What would you like to be cleaned**:

Use the wrappers to setup objects for TAS testing.

**Why is this needed**:

To make the code more consistent (as we use this strategy for other tests), and the shorter.

Example lengthy code: [here](https://github.com/kubernetes-sigs/kueue/blob/560e4340b746aa811cec06b7a072a1a3faedc80f/pkg/scheduler/scheduler_test.go#L4060-L4114).
See below the code for setting up ClusterQueue [here](https://github.com/kubernetes-sigs/kueue/blob/560e4340b746aa811cec06b7a072a1a3faedc80f/pkg/scheduler/scheduler_test.go#L4115-L4119)

## Timeline

- 2024-11-27T08:22:37Z · @mimowo labels: added `kind/cleanup`

### 2024-11-27T08:22:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3662#issuecomment-2503219549)

cc @mbobrovskyi @kaisoz @tenzen-y

- 2024-12-02T10:37:18Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-12-02T10:37:28Z · @k8s-ci-robot unassigned @mbobrovskyi

### 2024-12-02T10:40:34Z · @mykysha commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3662#issuecomment-2511173311)

/assign

- 2024-12-02T10:40:37Z · @k8s-ci-robot assigned @mykysha
- 2024-12-03T12:13:13Z · @mykysha referenced in PR [#3719](https://github.com/kubernetes-sigs/kueue/pull/3719)

### 2024-12-03T13:13:12Z · @PBundyra commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3662#issuecomment-2514525520)

Can we add a default Topologies to be used in tests? E.g.
- `oneLevelTopology` - contains block label
- `twoLevelsTopology` - contains block and rack lables
- `threeLevelsTopology` - contains block, rack and hostname labels

And use it across the whole codebase as this is something that is often repeated?

/cc @mykysha @mimowo

### 2024-12-04T08:50:44Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3662#issuecomment-2516584996)

I'm good with that, but we can follow up on this separately (at least as separate PR, might be the same issue).

### 2024-12-04T09:00:12Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3662#issuecomment-2516610177)

One small follow up idea to improve the verbosity of creating topology: https://github.com/kubernetes-sigs/kueue/pull/3719#issuecomment-2516596274.

### 2024-12-04T09:01:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3662#issuecomment-2516614648)

@PBundyra where would you declare the topologies? would they be created maybe by functions like "MakeThreeLevelTopology", or new functions say "MakeTopology().ThreeLevels"?

- 2024-12-04T09:07:04Z · @k8s-ci-robot closed this (completed)

### 2024-12-04T09:08:18Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3662#issuecomment-2516630387)

/reopen

For follow ups

- 2024-12-04T09:08:22Z · @k8s-ci-robot reopened this
- 2024-12-04T09:08:23Z · @k8s-ci-robot (bot): @mbobrovskyi: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3662#issuecomment-2516630602)
- 2024-12-05T11:49:10Z · @mykysha referenced in PR [#3744](https://github.com/kubernetes-sigs/kueue/pull/3744)
- 2024-12-09T10:05:33Z · @mykysha referenced in PR [#3769](https://github.com/kubernetes-sigs/kueue/pull/3769)
- 2024-12-11T08:48:05Z · @k8s-ci-robot closed this (completed)
