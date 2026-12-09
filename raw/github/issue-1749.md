---
kind: issue
number: 1749
title: "Propagate provisioning status of a ProvReq into the Workload status"
url: "https://github.com/kubernetes-sigs/kueue/issues/1749"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-02-16T19:08:44Z
updated: 2024-04-23T17:40:42Z
closed: 2024-04-23T17:40:42Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["alculquicondor"]
mentioned: ["pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2007]
reactions: 0
comments: 2
---

# Issue #1749: Propagate provisioning status of a ProvReq into the Workload status

## Description

**What would you like to be added**:

Propagate the message from the Provisioned=false condition of the ProvisioningRequest into the Workload status

**Why is this needed**:

To improve visibility of why a job is still pending.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-02-16T19:08:44Z · @alculquicondor labels: added `kind/feature`

### 2024-02-16T19:09:32Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1749#issuecomment-1949145816)

/assign @PBundyra

- 2024-02-16T19:09:35Z · @k8s-ci-robot (bot): @alculquicondor: GitHub didn't allow me to assign the following users: PBundyra. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have comment… · [link](https://github.com/kubernetes-sigs/kueue/issues/1749#issuecomment-1949145863)
- 2024-02-16T19:22:29Z · @andrewsykim referenced in ray-project/ray PR [#43062](https://github.com/ray-project/ray/pull/43062)
- 2024-04-18T12:13:59Z · @pajakd referenced in PR [#2007](https://github.com/kubernetes-sigs/kueue/pull/2007)
- 2024-04-23T17:40:42Z · @k8s-ci-robot closed this (completed)
