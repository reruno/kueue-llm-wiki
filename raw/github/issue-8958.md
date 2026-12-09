---
kind: issue
number: 8958
title: "TAS: support spreading for inference workloads based on LWS"
url: "https://github.com/kubernetes-sigs/kueue/issues/8958"
state: closed
state_reason: not_planned
author: mimowo
author_association: MEMBER
created: 2026-02-03T08:56:44Z
updated: 2026-07-03T10:14:57Z
closed: 2026-07-03T10:14:57Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mimowo"]
mentioned: ["gabesaba", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #8958: TAS: support spreading for inference workloads based on LWS

## Description

**What would you like to be added**:

We need some form of spreading to be supported by TAS for inference workloads, based on LWS.

We don't need "strict" spreading, just the best effort is enough. The MostFreeCapacity seems to do a good job, and I have prototyped already some idea based on the MostFreeCapacity here, and it seems to work: https://github.com/kubernetes-sigs/kueue/pull/8923

**Why is this needed**:

To better support failure tolerance. Placing all LWS groups on the same pool of nodes is risky for our users.

Imagine LWS with 4 groups, each group is 4 pods. This is 16 Pods, and all of them could fit into one "rack". If the rack fails the entire LWS may fail.

## Timeline

- 2026-02-03T08:56:45Z · @mimowo labels: added `kind/feature`

### 2026-02-03T08:57:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8958#issuecomment-3839979214)

cc @PBundyra @tenzen-y @gabesaba wdyt?

- 2026-02-03T08:57:26Z · @mimowo changed the title from "TAS: support spreading for inference workloads"
- 2026-05-04T09:04:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8958#issuecomment-4369606883)
- 2026-05-04T09:04:41Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-06-03T10:04:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/8958#issuecomment-4611191458)
- 2026-06-03T10:04:59Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-06-03T10:05:00Z · @k8s-ci-robot labels: added `lifecycle/rotten`
- 2026-07-03T10:14:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/8958#issuecomment-4875146109)
- 2026-07-03T10:14:57Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/8958#issuecomment-4875146815)
- 2026-07-03T10:14:57Z · @kubernetes-prow closed this (not_planned)
