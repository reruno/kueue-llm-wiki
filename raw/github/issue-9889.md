---
kind: issue
number: 9889
title: "Kueue may hit inifinite requeue loop for workloads which only specify limits without requests"
url: "https://github.com/kubernetes-sigs/kueue/issues/9889"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-03-16T10:37:46Z
updated: 2026-03-18T22:49:17Z
closed: 2026-03-16T21:15:40Z
labels: ["kind/bug"]
milestone: null
assignees: ["mimowo"]
participants: ["jessicaxiejw", "mimowo"]
mentioned: ["mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9894]
reactions: 0
comments: 3
---

# Issue #9889: Kueue may hit inifinite requeue loop for workloads which only specify limits without requests

## Description

**What happened**:

Kueue may hit inifinte requeue loop for workloads which only specify limits without requests.

Such workloads loop with the `Workload no longer fits after processing another workload` even if there is enough capacity

**What you expected to happen**:

Workloads should be able to schedule as soon as there is enough capacty.

**How to reproduce it (as minimally and precisely as possible)**:

**Anything else we need to know?**:

The reason is that requeueAndUpdate does not use AdjustResources which is responsible for defaulting requests based on limits

Specifying only limits is pretty popular patter for accelarator workloads.

## Timeline

- 2026-03-16T10:37:48Z · @mimowo labels: added `kind/bug`

### 2026-03-16T10:37:50Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9889#issuecomment-4066713363)

/assign
tentatively as I already debugged the issue and have some repro integration test.

- 2026-03-16T10:37:53Z · @k8s-ci-robot assigned @mimowo

### 2026-03-16T10:38:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9889#issuecomment-4066716941)

cc @mwysokin

- 2026-03-16T11:46:00Z · @mimowo referenced in PR [#9893](https://github.com/kubernetes-sigs/kueue/pull/9893)
- 2026-03-16T11:57:22Z · @mimowo referenced in PR [#9894](https://github.com/kubernetes-sigs/kueue/pull/9894)
- 2026-03-16T21:15:40Z · @k8s-ci-robot closed this (completed)
- 2026-03-17T11:23:35Z · @mimowo referenced in PR [#9939](https://github.com/kubernetes-sigs/kueue/pull/9939)

### 2026-03-18T22:49:17Z · @jessicaxiejw commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9889#issuecomment-4086068921)

Any chance we could do a release with this fix? We are seeing this issue in our production cluster right now.

- 2026-08-07T00:48:58Z · @phoenix1712 referenced in issue [#13932](https://github.com/kubernetes-sigs/kueue/issues/13932)
