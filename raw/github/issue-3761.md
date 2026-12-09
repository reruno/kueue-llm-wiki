---
kind: issue
number: 3761
title: "Make Topology-Aware Scheduling compatible with cohorts and preemption"
url: "https://github.com/kubernetes-sigs/kueue/issues/3761"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-12-06T16:06:55Z
updated: 2025-03-11T07:52:08Z
closed: 2025-03-10T12:15:49Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["mimowo", "tenzen-y"]
mentioned: ["mwielgus", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4541]
reactions: 0
comments: 5
---

# Issue #3761: Make Topology-Aware Scheduling compatible with cohorts and preemption

## Description

**What would you like to be added**:

Make TAS compatible with cohorts and preemption.

**Why is this needed**:

Currently, TAS does not work when cohorts or preemption are used. In that case the CQ is marked as inactive (see https://github.com/kubernetes-sigs/kueue/tree/main/keps/2724-topology-aware-scheduling#alpha). 

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-12-06T16:06:55Z · @mimowo labels: added `kind/feature`

### 2024-12-06T16:07:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3761#issuecomment-2523596202)

cc @mwielgus @mwysokin @tenzen-y

- 2025-01-07T08:08:33Z · @mimowo referenced in PR [#3937](https://github.com/kubernetes-sigs/kueue/pull/3937)
- 2025-02-07T15:11:39Z · @mimowo referenced in PR [#4171](https://github.com/kubernetes-sigs/kueue/pull/4171)
- 2025-02-10T12:26:18Z · @mimowo referenced in PR [#4200](https://github.com/kubernetes-sigs/kueue/pull/4200)
- 2025-02-11T09:42:05Z · @mimowo referenced in PR [#4221](https://github.com/kubernetes-sigs/kueue/pull/4221)

### 2025-02-12T10:05:37Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3761#issuecomment-2653237909)

Listing cleanups to do identified during https://github.com/kubernetes-sigs/kueue/pull/4200:
- introduce PodSetReference to represent PodSet names for static code analysis
- add a unit test for `if len(cq.TASFlavors) == 0 {` as requested in [comment](https://github.com/kubernetes-sigs/kueue/pull/4200#discussion_r1951691235)
- add a unit test for `if cq.TASFlavors[*tasFlvr] == nil {` as requested in [comment](https://github.com/kubernetes-sigs/kueue/pull/4200#discussion_r1952616625)
- attempt to commonize the structures for `PodSetResources` and `TASPodSetRequests` as requested in [comment](https://github.com/kubernetes-sigs/kueue/pull/4200#discussion_r1950788801)

### 2025-02-12T13:13:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3761#issuecomment-2653678076)

Could you add https://github.com/kubernetes-sigs/kueue/pull/4200#discussion_r1952616625 to your list?

### 2025-02-12T13:34:14Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3761#issuecomment-2653730478)

Sure, updated the list, but I think long-term it is better to manage in the refreshed [spreadsheet](https://docs.google.com/spreadsheets/d/1MXCjKZtAfqBTb61bJo46u7jIUqRIlu1NrYj1L8Xz-UU/edit?resourcekey=0-gr1ML2A1Axi8s6Lxr-Zhlw&gid=0#gid=0).

### 2025-02-12T13:35:34Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3761#issuecomment-2653733794)

> spreadsheet

Thanks, SGTM

- 2025-02-12T15:05:14Z · @mimowo referenced in issue [#4249](https://github.com/kubernetes-sigs/kueue/issues/4249)
- 2025-02-26T15:37:41Z · @mimowo referenced in PR [#4418](https://github.com/kubernetes-sigs/kueue/pull/4418)
- 2025-02-27T09:58:52Z · @mimowo referenced in PR [#4427](https://github.com/kubernetes-sigs/kueue/pull/4427)
- 2025-03-10T11:08:06Z · @mimowo referenced in PR [#4541](https://github.com/kubernetes-sigs/kueue/pull/4541)
- 2025-03-10T12:15:49Z · @k8s-ci-robot closed this (completed)
