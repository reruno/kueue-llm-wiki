---
kind: issue
number: 2272
title: "Visibility API for the Cohort level"
url: "https://github.com/kubernetes-sigs/kueue/issues/2272"
state: closed
state_reason: not_planned
author: amy
author_association: MEMBER
created: 2024-05-23T23:06:15Z
updated: 2024-10-21T03:34:00Z
closed: 2024-10-21T03:33:59Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["amy"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #2272: Visibility API for the Cohort level

## Description

**What would you like to be added**:
We are interested in bringing the visibility API to the cohort level (ie showing ordering within the borrowing pool).

⭐️ Understandably, some initial technical issues we would need to address in relation is how this would work when **hierarchical cohorts** and **fair sharing** is introduced.

For an initial implementation, it could make sense to just address FIFO. 

**Why is this needed**:
We have a transitionary state where we have this:
- Org CQ: holds all nominalQuota
- team-a CQ: no nominalQuota, just depends on cohort borrowing
- team-b CQ: no nominalQuota, just depends on cohort borrowing
- etc.

We don’t want to do this:
- team-a namespace: has localQ that points to Org CQ
- team-b namespace: has localQ that points to Org CQ

The latter has issues with CQ scaling. It would also trap us from transitioning to giving teams nominalQuota in the future. (For various internal compatibility reasons, we just want our initial iteration to offer no nominalQuota per team.)

**Completion requirements**:
Showing some type of queue ordering or pending API against the borrowing pool. 

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-05-23T23:06:15Z · @amy labels: added `kind/feature`
- 2024-08-22T02:48:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2272#issuecomment-2303572042)
- 2024-08-22T02:48:23Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-09-21T02:52:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/2272#issuecomment-2364959429)
- 2024-09-21T02:52:22Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2024-10-21T03:33:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/2272#issuecomment-2425497697)
- 2024-10-21T03:33:59Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/2272#issuecomment-2425497885)
- 2024-10-21T03:33:59Z · @k8s-ci-robot closed this (not_planned)
