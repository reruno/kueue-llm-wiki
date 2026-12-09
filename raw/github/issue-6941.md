---
kind: issue
number: 6941
title: "[chore] Fix topology image in TestScheduleForTAS"
url: "https://github.com/kubernetes-sigs/kueue/issues/6941"
state: closed
state_reason: not_planned
author: pajakd
author_association: MEMBER
created: 2025-09-22T10:49:26Z
updated: 2026-02-19T13:19:19Z
closed: 2026-02-19T13:19:17Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["pajakd"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 2
comments: 4
---

# Issue #6941: [chore] Fix topology image in TestScheduleForTAS

## Description

**What would you like to be cleaned**:
Ascii picture of the topology does not match the actual definition (rack b1-r1 in the picture is b1-r2 in the definition).

https://github.com/kubernetes-sigs/kueue/blob/8c0c1a68bb232871177bb1c57cc1d8c380e6c5d7/pkg/scheduler/scheduler_test.go#L5021-L5099

**Why is this needed**:
because it is confusing

## Timeline

- 2025-09-22T10:49:28Z · @pajakd labels: added `kind/cleanup`
- 2025-12-21T11:32:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6941#issuecomment-3678712253)
- 2025-12-21T11:32:08Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-20T12:18:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6941#issuecomment-3772609462)
- 2026-01-20T12:18:37Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-02-19T13:19:12Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/6941#issuecomment-3927262321)
- 2026-02-19T13:19:17Z · @k8s-ci-robot closed this (not_planned)
- 2026-02-19T13:19:19Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/6941#issuecomment-3927263038)
