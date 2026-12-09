---
kind: issue
number: 2041
title: "Support all ProvisioningRequest's conditions"
url: "https://github.com/kubernetes-sigs/kueue/issues/2041"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2024-04-23T12:28:38Z
updated: 2024-07-10T09:50:02Z
closed: 2024-07-10T09:50:02Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2445]
reactions: 0
comments: 0
---

# Issue #2041: Support all ProvisioningRequest's conditions

## Description

**What would you like to be added**:
Support for recently introduced new ProvisioningRequest's [conditions](https://github.com/kubernetes/autoscaler/blob/349559c32f496900ccd643172c7e4f87a8fecc02/cluster-autoscaler/apis/provisioningrequest/autoscaling.x-k8s.io/v1beta1/types.go#L183) - `BookingExpired` and `CapacityRevoked`

**Why is this needed**:
Improve Kueue's integration with ProvisioningRequest

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] KEP update
- [ ] Codebase update
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-04-23T12:28:38Z · @PBundyra labels: added `kind/feature`
- 2024-04-23T12:29:35Z · @PBundyra referenced in PR [#2042](https://github.com/kubernetes-sigs/kueue/pull/2042)
- 2024-05-14T08:28:03Z · @PBundyra referenced in PR [#2196](https://github.com/kubernetes-sigs/kueue/pull/2196)
- 2024-06-19T11:31:14Z · @PBundyra referenced in PR [#2445](https://github.com/kubernetes-sigs/kueue/pull/2445)
- 2024-07-10T09:50:02Z · @k8s-ci-robot closed this (completed)
