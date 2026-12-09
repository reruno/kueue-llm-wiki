---
kind: issue
number: 2324
title: "Support ClusterQueues defining DWS flavors"
url: "https://github.com/kubernetes-sigs/kueue/issues/2324"
state: closed
state_reason: completed
author: colinjc
author_association: NONE
created: 2024-05-29T18:29:23Z
updated: 2024-05-29T19:24:35Z
closed: 2024-05-29T19:19:14Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["alculquicondor", "colinjc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #2324: Support ClusterQueues defining DWS flavors

## Description

**What would you like to be added**:

We want to be able to define a ClusterQueue that has a default flavor pointing at some fixed resources, and if that's full bursts out using the DWS API. This would be similar to having a fixed cluster that bursts to spot nodes.

**Why is this needed**:

Currently users must either submit to a fixed queue OR a DWS queue, and need to change code to do so. If we could target a single queue, it would be simpler to ensure the fixed cluster is always saturated and DWS is only used when required.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-05-29T18:29:23Z · @colinjc labels: added `kind/feature`

### 2024-05-29T19:19:11Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2324#issuecomment-2138102081)

This is already supported in the upcoming release of Kueue v0.7.

Please give us one or two days to release. We are just finishing up some documentation #2305

/close

- 2024-05-29T19:19:14Z · @k8s-ci-robot closed this (completed)
- 2024-05-29T19:19:15Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2324#issuecomment-2138102169)

### 2024-05-29T19:24:34Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2324#issuecomment-2138110647)

BTW, this was the original issue #1432
