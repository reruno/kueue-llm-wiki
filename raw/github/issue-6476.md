---
kind: issue
number: 6476
title: "Enhance ongoing eviction logging"
url: "https://github.com/kubernetes-sigs/kueue/issues/6476"
state: closed
state_reason: not_planned
author: amy
author_association: MEMBER
created: 2025-08-06T04:04:19Z
updated: 2026-01-03T04:39:19Z
closed: 2026-01-03T04:39:18Z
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

# Issue #6476: Enhance ongoing eviction logging

## Description

**What would you like to be added**:
Introduce a new status called `Evicting` to enhance ongoing eviction logging. 
Full context here: https://github.com/kubernetes-sigs/kueue/pull/6444#issuecomment-3153469374

> mimowo: I would love to actually have some better tooling to trace workloads for which Eviction is initiated (Evicted=True) but not completed yet (QuotaReserved=False || Finished). I think a good start might be to enrich the logging in WorkloadController around[here](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/core/workload_controller.go#L723-L735) where the workload.Status returns the "current" and "prevStatus". I think it could be helpful to introduce the new status like "Evicting" for the logging purposes.

**Why is this needed**:
It is difficult to understand what is happening after eviction has started and when either the quota reservation is removed or when the workload is finished. May also want to include when Active is set as false.

## Timeline

- 2025-08-06T04:04:20Z · @amy labels: added `kind/feature`
- 2025-08-06T04:04:45Z · @amy referenced in PR [#6444](https://github.com/kubernetes-sigs/kueue/pull/6444)
- 2025-11-04T04:14:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6476#issuecomment-3483682410)
- 2025-11-04T04:14:35Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-12-04T04:15:28Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6476#issuecomment-3610011004)
- 2025-12-04T04:15:31Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-01-03T04:39:13Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/6476#issuecomment-3706691674)
- 2026-01-03T04:39:18Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/6476#issuecomment-3706691726)
- 2026-01-03T04:39:18Z · @k8s-ci-robot closed this (not_planned)
