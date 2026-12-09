---
kind: issue
number: 5602
title: "Increate the number of supported levels in Topology"
url: "https://github.com/kubernetes-sigs/kueue/issues/5602"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-06-10T12:12:28Z
updated: 2025-06-24T13:22:30Z
closed: 2025-06-24T13:22:30Z
labels: ["kind/feature"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["mimowo", "sohankunkerkar", "tenzen-y"]
mentioned: ["mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5635]
reactions: 0
comments: 5
---

# Issue #5602: Increate the number of supported levels in Topology

## Description

**What would you like to be added**:

Increase the number of Topology levels beyond current max 8.

**Why is this needed**:

We have use-cases for having deep 8 or 9 levels topologies already. 

Having some 2x buffer would be helpful for possible future use-cases.

So, I would propose bumping to 16 levels.

## Timeline

- 2025-06-10T12:12:29Z · @mimowo labels: added `kind/feature`

### 2025-06-10T12:12:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5602#issuecomment-2958968666)

cc @mwysokin @tenzen-y

### 2025-06-10T12:33:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5602#issuecomment-2959027152)

> We have use-cases for having deep 8 or 9 levels topologies already.

Is this your customers demand? If yes, I'm fine with that.
If this is just an assumption, I probably want to keep parking with 8.

### 2025-06-10T12:35:52Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5602#issuecomment-2959033966)

> Is this your customers demand? If yes, I'm fine with that.

We already have some use-cases / projects requiring 8 or 9 levels.

### 2025-06-10T12:38:57Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5602#issuecomment-2959042925)

> > Is this your customers demand? If yes, I'm fine with that.
> 
> We already have some use-cases / projects requiring 8 or 9 levels.

SGTM

### 2025-06-12T16:44:26Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5602#issuecomment-2967542025)

/assign

- 2025-06-12T16:44:28Z · @k8s-ci-robot assigned @sohankunkerkar
- 2025-06-12T17:00:38Z · @sohankunkerkar referenced in PR [#5635](https://github.com/kubernetes-sigs/kueue/pull/5635)
- 2025-06-24T13:22:30Z · @k8s-ci-robot closed this (completed)
