---
kind: issue
number: 8457
title: "Add RuntimeHandlers and Images chain functions"
url: "https://github.com/kubernetes-sigs/kueue/issues/8457"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2026-01-08T03:25:47Z
updated: 2026-06-25T11:24:31Z
closed: 2026-06-25T11:24:31Z
labels: ["kind/cleanup", "priority/important-longterm"]
milestone: null
assignees: ["falconlee236"]
participants: ["falconlee236", "mimowo", "tenzen-y"]
mentioned: ["ladicle"]
issue_type: null
parent: null
sub_issues: []
closed_by: [12503]
reactions: 0
comments: 3
---

# Issue #8457: Add RuntimeHandlers and Images chain functions

## Description

**What would you like to be cleaned**:

Follow-up https://github.com/kubernetes-sigs/kueue/pull/8452#discussion_r2669024965

I'd like to add `RuntimeHandlers` and `Images` to NodeWrapper: https://github.com/kubernetes-sigs/kueue/blob/2808fa21ddebac0569bf15a48c4399645ea35af4/pkg/util/testingjobs/node/wrappers.go#L27

Then try to use those in `TASNodeHandler_Update` test function:

https://github.com/kubernetes-sigs/kueue/blob/2808fa21ddebac0569bf15a48c4399645ea35af4/pkg/controller/tas/resource_flavor_test.go#L96-L132

**Why is this needed**:

To eliminate anonymous bypass functions from tests.

## Timeline

- 2026-01-08T03:25:48Z · @tenzen-y labels: added `kind/cleanup`

### 2026-01-08T03:25:57Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8457#issuecomment-3721720926)

cc @Ladicle

### 2026-01-08T07:33:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8457#issuecomment-3722489810)

/priority important-longterm
but it would be good to clean it up as it is fresh

- 2026-01-08T07:33:13Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-01-08T07:37:26Z · @mimowo referenced in PR [#8452](https://github.com/kubernetes-sigs/kueue/pull/8452)

### 2026-04-05T05:03:10Z · @falconlee236 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8457#issuecomment-4188293378)

/assign

- 2026-04-05T05:03:13Z · @k8s-ci-robot assigned @falconlee236
- 2026-06-25T10:45:55Z · @omerap12 referenced in PR [#12503](https://github.com/kubernetes-sigs/kueue/pull/12503)
- 2026-06-25T11:24:32Z · @kubernetes-prow closed this (completed)
