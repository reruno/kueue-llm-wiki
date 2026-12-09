---
kind: issue
number: 1136
title: "Support Cluster-Autoscaler's ProvisioningRequest via two-stage admission"
url: "https://github.com/kubernetes-sigs/kueue/issues/1136"
state: closed
state_reason: completed
author: trasc
author_association: MEMBER
created: 2023-09-19T11:01:11Z
updated: 2023-10-23T13:53:43Z
closed: 2023-10-23T13:53:43Z
labels: ["kind/feature"]
milestone: null
assignees: ["mwielgus", "trasc"]
participants: ["alculquicondor", "mwielgus", "tenzen-y", "trasc"]
mentioned: ["alculquicondor", "mwielgus", "tenzen-y", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1147, 1154]
reactions: 0
comments: 7
---

# Issue #1136: Support Cluster-Autoscaler's ProvisioningRequest via two-stage admission

## Description

**What would you like to be added**:

Use two-stage admission to support [Cluster-Autoscaler's ProvisioningRequest](https://github.com/kubernetes/autoscaler/blob/master/cluster-autoscaler/proposals/provisioning-request.md)

**Why is this needed**:

The ProvisioningRequest API allows to request new nodes without creating Pods. Kueue can use it to provide high guarantees that the admitted workloads will fit in the cluster.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-09-19T11:01:11Z · @trasc labels: added `kind/feature`

### 2023-09-19T11:01:20Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1136#issuecomment-1725283816)

/assign

- 2023-09-19T11:01:21Z · @k8s-ci-robot assigned @trasc
- 2023-09-19T11:08:13Z · @trasc referenced in PR [#1137](https://github.com/kubernetes-sigs/kueue/pull/1137)

### 2023-09-19T11:14:27Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1136#issuecomment-1725301044)

@trasc Could you update the issue description? I don't have any context as to why this feature is necessary.

- 2023-09-19T15:20:59Z · @alculquicondor changed the title from "ProvisioningRequest "

### 2023-09-19T15:24:38Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1136#issuecomment-1725886006)

Sorry about that @tenzen-y. Updated the description.

There is a KEP coming. We are thinking of using the cmd/experimental folder to avoid tying this to the release of 0.5

### 2023-09-19T15:29:09Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1136#issuecomment-1725894091)

/assign @mwielgus 
for design

- 2023-09-19T15:29:10Z · @k8s-ci-robot assigned @mwielgus

### 2023-09-19T16:06:46Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1136#issuecomment-1725974169)

> Sorry about that @tenzen-y. Updated the description.

@alculquicondor Alright. Thank you for the updates :)

> There is a KEP coming. We are thinking of using the cmd/experimental folder to avoid tying this to the release of 0.5

It makes sense. IIUC, ProvisioningRequest is not yet released.

- 2023-09-21T19:37:00Z · @mwielgus referenced in PR [#1147](https://github.com/kubernetes-sigs/kueue/pull/1147)
- 2023-10-05T10:03:17Z · @trasc referenced in PR [#1154](https://github.com/kubernetes-sigs/kueue/pull/1154)
- 2023-10-10T23:20:48Z · @k8s-ci-robot closed this (completed)

### 2023-10-11T06:13:32Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1136#issuecomment-1756869791)

/reopen
To continue tracking the implementation #1154

- 2023-10-11T06:13:35Z · @k8s-ci-robot reopened this
- 2023-10-11T06:13:36Z · @k8s-ci-robot (bot): @trasc: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1136#issuecomment-1756869864)
- 2023-10-16T14:41:57Z · @alculquicondor referenced in issue [#974](https://github.com/kubernetes-sigs/kueue/issues/974)
- 2023-10-23T11:40:39Z · @trasc referenced in PR [#1242](https://github.com/kubernetes-sigs/kueue/pull/1242)
- 2023-10-23T13:53:43Z · @k8s-ci-robot closed this (completed)
- 2024-01-25T16:24:26Z · @alculquicondor referenced in issue [#999](https://github.com/kubernetes-sigs/kueue/issues/999)
