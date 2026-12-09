---
kind: issue
number: 9745
title: "Request kueue-populator support multi-team use different ClusterQueues in single namespace."
url: "https://github.com/kubernetes-sigs/kueue/issues/9745"
state: closed
state_reason: completed
author: samzong
author_association: MEMBER
created: 2026-03-09T03:03:42Z
updated: 2026-04-13T18:52:12Z
closed: 2026-04-13T18:52:12Z
labels: ["kind/feature"]
milestone: null
assignees: ["samzong"]
participants: ["samzong"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [9746]
reactions: 0
comments: 1
---

# Issue #9745: Request kueue-populator support multi-team use different ClusterQueues in single namespace.

## Description

**What would you like to be added**:

Add a `useClusterQueueName` as a option to `kueue-populator` that uses the
ClusterQueue name as the LocalQueue name.

Currently, when multiple ClusterQueues match a namespace via `namespaceSelector`,
only the first ClusterQueue gets a LocalQueue created, subsequent ones are skipped
with a warning event.

With `useClusterQueueName: true`, each matching ClusterQueue creates a LocalQueue
named after itself. Since ClusterQueue names are cluster-unique, there are no naming
conflicts within a namespace.

**Why is this needed**:

In multi-team / multi-tenant clusters, different teams use different ClusterQueues.
A single namespace can legitimately need access to more than one ClusterQueue (e.g.
a shared namespace that both `team-a` and `team-b` can submit workloads to).

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-03-09T03:03:43Z · @samzong labels: added `kind/feature`

### 2026-03-09T03:04:03Z · @samzong commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9745#issuecomment-4020783191)

/assign

- 2026-03-09T03:04:06Z · @k8s-ci-robot assigned @samzong
- 2026-03-09T03:09:48Z · @samzong referenced in PR [#9746](https://github.com/kubernetes-sigs/kueue/pull/9746)
- 2026-04-13T18:52:12Z · @k8s-ci-robot closed this (completed)
