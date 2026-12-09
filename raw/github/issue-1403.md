---
kind: issue
number: 1403
title: "Respect NS ResourceQuota in Kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/1403"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2023-12-05T06:21:34Z
updated: 2023-12-05T06:24:43Z
closed: 2023-12-05T06:24:42Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["kerthcet", "tenzen-y"]
mentioned: ["b1f030"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #1403: Respect NS ResourceQuota in Kueue

## Description

**What would you like to be added**:

NS ResourceQuota helps to constrain the quota for each ns, however, we didn't count this resource in Kueue, this will lead to like workload admitted in kueue, but blocked by kubernetes pod creation as violating the NS ResourceQuota.

Some rough ideas:
- For localQueue, since it's namespaced, jobs belong to one localQueue should not exceed the NS ResourceQuota.
- For clusterQueue, in creation, if all NS has ResourceQuota, then the sum of clusterQueue should not exceed the sum of ResourceQuota.

Glad to hear other ideas.

**Why is this needed**:

Fill up the gap with plain kubernetes.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-12-05T06:21:34Z · @kerthcet labels: added `kind/feature`

### 2023-12-05T06:23:35Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1403#issuecomment-1840085458)

cc @B1F030

### 2023-12-05T06:24:35Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1403#issuecomment-1840086752)

This is duplicated with #696

### 2023-12-05T06:24:38Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1403#issuecomment-1840086818)

/close

- 2023-12-05T06:24:42Z · @k8s-ci-robot closed this (completed)
- 2023-12-05T06:24:43Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1403#issuecomment-1840086935)
