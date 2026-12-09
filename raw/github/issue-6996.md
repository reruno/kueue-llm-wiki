---
kind: issue
number: 6996
title: "TAS: Add an option to be able to use labels that don't exist on nodes"
url: "https://github.com/kubernetes-sigs/kueue/issues/6996"
state: closed
state_reason: not_planned
author: "OguzPastirmaci"
author_association: MEMBER
created: 2025-09-24T19:50:24Z
updated: 2026-03-24T17:55:29Z
closed: 2026-03-24T17:55:29Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["amy", "OguzPastirmaci"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 9
---

# Issue #6996: TAS: Add an option to be able to use labels that don't exist on nodes

## Description

**What would you like to be added**: 
Option to ignore labels that don't exist on nodes in topology levels.

**Why is this needed**:
Currently, if a label that's used in one of the topology levels does not exist on any node, TAS doesn't work because it says it couldn't create the domain structure.

We have some topology labels added to only specific nodes. We want to be able to use them _if_ they exist. And if not, continue with the next level in the topology when `podset-preferred-topology` is used.

## Timeline

- 2025-09-24T19:50:26Z · @OguzPastirmaci labels: added `kind/feature`
- 2025-09-24T19:50:35Z · @OguzPastirmaci changed the title from "TAS: Add an option to be able to use labels that don't exist on all nodes"

### 2025-09-25T02:24:51Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6996#issuecomment-3331469048)

/cc

- 2025-12-24T02:57:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6996#issuecomment-3688492122)
- 2025-12-24T02:57:10Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-23T03:55:38Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6996#issuecomment-3788043826)
- 2026-01-23T03:55:40Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-02-22T04:53:15Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/6996#issuecomment-3940163010)
- 2026-02-22T04:53:19Z · @k8s-ci-robot closed this (not_planned)
- 2026-02-22T04:53:20Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/6996#issuecomment-3940163062)

### 2026-02-22T17:41:03Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6996#issuecomment-3941426578)

/reopen

- 2026-02-22T17:41:07Z · @k8s-ci-robot reopened this
- 2026-02-22T17:41:08Z · @k8s-ci-robot (bot): @amy: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6996#issuecomment-3941426698)
- 2026-03-24T17:55:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/6996#issuecomment-4120288621)
- 2026-03-24T17:55:29Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/6996#issuecomment-4120289232)
- 2026-03-24T17:55:29Z · @k8s-ci-robot closed this (not_planned)
- 2026-09-04T01:34:46Z · @OguzPastirmaci referenced in kubernetes/org issue [#6608](https://github.com/kubernetes/org/issues/6608)
