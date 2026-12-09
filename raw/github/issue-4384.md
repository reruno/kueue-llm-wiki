---
kind: issue
number: 4384
title: "AlmostNever preemption policy - best effort and critical workloads in otherwise non-preemptible CQ"
url: "https://github.com/kubernetes-sigs/kueue/issues/4384"
state: closed
state_reason: not_planned
author: mwielgus
author_association: MEMBER
created: 2025-02-24T19:40:16Z
updated: 2025-07-25T02:24:57Z
closed: 2025-07-25T02:24:56Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mwielgus"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 4
---

# Issue #4384: AlmostNever preemption policy - best effort and critical workloads in otherwise non-preemptible CQ

## Description

**What would you like to be added**:

New preemption policy - AlmostNever. Do not preempt unless the workload
belongs to one of 2 categories:

* BestEffort workloads - workloads that can be preempted by any workload.
* Critical workloads - workloads that can preempt any other workload.

**Why is this needed**:

Never rarely means never. Many Kueue users don't want preemption between regular workloads,
however, in case of low priority and super critical workloads, they want to make exceptions.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-02-24T19:40:16Z · @mwielgus labels: added `kind/feature`
- 2025-05-25T19:58:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4384#issuecomment-2908049100)
- 2025-05-25T19:58:58Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-06-25T02:05:49Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4384#issuecomment-3002356120)
- 2025-06-25T02:05:51Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-07-25T02:24:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4384#issuecomment-3116170502)
- 2025-07-25T02:24:56Z · @k8s-ci-robot closed this (not_planned)
- 2025-07-25T02:24:57Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4384#issuecomment-3116170683)
