---
kind: issue
number: 8347
title: "MultiKueue: report MK CQ as inactive if using ProvisioningRequest on the manager cluster"
url: "https://github.com/kubernetes-sigs/kueue/issues/8347"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-12-19T08:03:16Z
updated: 2026-01-12T15:14:46Z
closed: 2026-01-12T15:14:46Z
labels: ["kind/feature", "priority/important-longterm", "area/multikueue"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [8451]
reactions: 0
comments: 3
---

# Issue #8347: MultiKueue: report MK CQ as inactive if using ProvisioningRequest on the manager cluster

## Description

**What would you like to be added**:

Soft validation (report as inactive) against using MK admission check and ProvReq AC in the management cluster.

We do the "soft validation" here: https://github.com/kubernetes-sigs/kueue/blob/main/pkg/cache/scheduler/clusterqueue.go

**Why is this needed**:

To drive users away from misconfiguration.

This configuration does not make sense currently as the management cluster would not create Pods anyway.

## Timeline

- 2025-12-19T08:03:18Z · @mimowo labels: added `kind/feature`
- 2025-12-19T08:04:07Z · @mimowo changed the title from "MultiKueue: validate against configs with ProvisioningRequest on the manager cluster"

### 2025-12-19T08:16:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8347#issuecomment-3674044407)

/area multikueue

- 2025-12-19T08:16:56Z · @k8s-ci-robot labels: added `area/multikueue`

### 2025-12-19T08:18:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8347#issuecomment-3674050037)

/priority important-longterm

- 2025-12-19T08:18:20Z · @k8s-ci-robot labels: added `priority/important-longterm`

### 2026-01-07T09:53:19Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8347#issuecomment-3718090062)

/assign

- 2026-01-07T09:53:21Z · @k8s-ci-robot assigned @IrvingMg
- 2026-01-07T14:45:12Z · @IrvingMg referenced in PR [#8451](https://github.com/kubernetes-sigs/kueue/pull/8451)
- 2026-01-12T15:14:46Z · @k8s-ci-robot closed this (completed)
- 2026-11-24T22:04:24Z · @OliverMKing referenced in PR [#19570](https://github.com/kubernetes-sigs/kueue/pull/19570)
