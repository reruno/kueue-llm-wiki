---
kind: issue
number: 9980
title: "Include real queue position in the scheduling cycle debug logs and improve corresponding metrics"
url: "https://github.com/kubernetes-sigs/kueue/issues/9980"
state: closed
state_reason: not_planned
author: mwielgus
author_association: MEMBER
created: 2026-03-18T12:52:50Z
updated: 2026-10-17T13:55:07Z
closed: 2026-10-17T13:55:06Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mwielgus"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #9980: Include real queue position in the scheduling cycle debug logs and improve corresponding metrics

## Description

**What would you like to be added**:

Information how deep the scheduler was able to get into Kueue. That could be proxied by amount of inadmissible workloads form the given CQ.

Also consider creating a gauge metrics that explains how many workloads were processed before readmission is triggered for a CQ. 

**Why is this needed**:

It is hard to debug how deep the scheduler goes into CQ and why some workloads are not being reached. 

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-03-18T12:52:51Z · @mwielgus labels: added `kind/feature`
- 2026-06-16T13:06:25Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9980#issuecomment-4719057633)
- 2026-06-16T13:06:28Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-07-16T13:11:45Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/9980#issuecomment-4992262074)
- 2026-07-16T13:11:47Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-08-05T05:42:29Z · @sohankunkerkar referenced in issue [#13854](https://github.com/kubernetes-sigs/kueue/issues/13854)
- 2026-10-17T13:55:00Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/9980#issuecomment-6234721921)
- 2026-10-17T13:55:06Z · @kubernetes-prow closed this (not_planned)
- 2026-10-17T13:55:07Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/9980#issuecomment-6234723504)
