---
kind: issue
number: 1566
title: "Extend Kueue to support custom resources or other core objects"
url: "https://github.com/kubernetes-sigs/kueue/issues/1566"
state: closed
state_reason: not_planned
author: "asm582"
author_association: CONTRIBUTOR
created: 2024-01-10T20:28:30Z
updated: 2024-06-08T22:59:38Z
closed: 2024-06-08T22:59:37Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["asm582"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #1566: Extend Kueue to support custom resources or other core objects

## Description

**What would you like to be added**:

Kueue has the concept of suspend API that enables external frameworks like Ray, Pytorch, etc to enable suspension when suspend API is implemented. We want to extend Kueue to suspend a different set of CRs or Kubernetes core objects. 

**Why is this needed**:

A use case would be users who would like to queue deployment(s) and would like it to be suspended in borrowing or priority use cases. 

**Completion requirements**:
One approach to implementing such a use case could be: 

Integrate a custom controller that can take any arbitrary CRs or Kubernetes core objects, integrate with Kueue, and use its queueing and resource management capability.  We want Kueue to provide an interface that can help us integrate such a controller and extend Kueue further.

This enhancement requires the following artifacts:

- [X] Design doc
- [X] API change
- [X] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-01-10T20:28:30Z · @asm582 labels: added `kind/feature`
- 2024-04-09T21:18:03Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1566#issuecomment-2046067824)
- 2024-04-09T21:18:05Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-05-09T22:18:30Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1566#issuecomment-2103501522)
- 2024-05-09T22:18:32Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2024-06-08T22:59:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/1566#issuecomment-2156217491)
- 2024-06-08T22:59:37Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/1566#issuecomment-2156217499)
- 2024-06-08T22:59:37Z · @k8s-ci-robot closed this (not_planned)
