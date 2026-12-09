---
kind: issue
number: 8526
title: "[MultiKueue] Support Long running services"
url: "https://github.com/kubernetes-sigs/kueue/issues/8526"
state: closed
state_reason: not_planned
author: ravisantoshgudimetla
author_association: MEMBER
created: 2026-01-12T06:18:49Z
updated: 2026-07-16T12:10:52Z
closed: 2026-07-16T12:10:51Z
labels: ["kind/feature", "lifecycle/rotten", "area/multikueue"]
milestone: null
assignees: []
participants: ["mimowo", "olekzabl", "ravisantoshgudimetla"]
mentioned: ["mwielgus", "mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #8526: [MultiKueue] Support Long running services

## Description

**What would you like to be added**:
When a serving workload needs to move clusters (e.g., GPU type change), Multi-Kueue immediately deletes the old serving when quota moves, causing a service gap until the new serving is ready in the target cluster.
I know other long-running jobs like RayJobs might have similar concerns around service continuity.

**Why is this needed**:
For serving workloads, we'd ideally wait for the replacement to be "Ready" before cleaning up the old one to maintain service availability during cross-cluster transitions. There could be other replacements policies if needed

We can define a new interface:

```go
type MultiKueueAdapterWithCleanupPolicy interface {
      MultiKueueAdapter
      CleanupPolicy() CleanupPolicy
  }
```
I am planning to use this interface(or a modification of that) and extending elasticJobs implementation to allow for what is a called a replacement workload slice. 

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-01-12T06:18:50Z · @ravisantoshgudimetla labels: added `kind/feature`

### 2026-01-12T08:13:57Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8526#issuecomment-3737340349)

cc @mwielgus @mwysokin

### 2026-02-16T10:50:39Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8526#issuecomment-3907771322)

/area multikueue

- 2026-02-16T10:50:41Z · @k8s-ci-robot labels: added `area/multikueue`
- 2026-05-17T11:20:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8526#issuecomment-4470413712)
- 2026-05-17T11:20:55Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-06-16T12:01:26Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/8526#issuecomment-4718492964)
- 2026-06-16T12:01:28Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-07-16T12:10:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/8526#issuecomment-4991655553)
- 2026-07-16T12:10:52Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/8526#issuecomment-4991656666)
- 2026-07-16T12:10:52Z · @kubernetes-prow closed this (not_planned)
