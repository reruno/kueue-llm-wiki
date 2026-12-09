---
kind: issue
number: 1788
title: "A mechanism to pass parameters to ProvisioningRequest"
url: "https://github.com/kubernetes-sigs/kueue/issues/1788"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2024-03-04T10:34:37Z
updated: 2024-03-26T15:35:04Z
closed: 2024-03-26T11:31:21Z
labels: ["kind/feature"]
milestone: null
assignees: ["PBundyra"]
participants: ["PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1869, 1918]
reactions: 0
comments: 1
---

# Issue #1788: A mechanism to pass parameters to ProvisioningRequest

## Description

**What would you like to be added**:
A mechanism to pass parameters to ProvisioningRequest.

**Why is this needed**:
Users can pass parameters to ProvisioningRequest using Kueue e.g [ValidUntilSeconds](https://github.com/kubernetes/autoscaler/blob/master/cluster-autoscaler/proposals/provisioning-request.md#atomic-scale-upkubernetesio-class)

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-03-04T10:34:37Z · @PBundyra labels: added `kind/feature`

### 2024-03-04T10:34:49Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1788#issuecomment-1976271176)

/assign

- 2024-03-04T10:34:51Z · @k8s-ci-robot assigned @PBundyra
- 2024-03-04T14:01:13Z · @PBundyra referenced in PR [#1793](https://github.com/kubernetes-sigs/kueue/pull/1793)
- 2024-03-20T10:35:38Z · @PBundyra referenced in PR [#1869](https://github.com/kubernetes-sigs/kueue/pull/1869)
- 2024-03-26T11:31:22Z · @k8s-ci-robot closed this (completed)
- 2024-03-26T15:37:42Z · @PBundyra referenced in PR [#1918](https://github.com/kubernetes-sigs/kueue/pull/1918)
