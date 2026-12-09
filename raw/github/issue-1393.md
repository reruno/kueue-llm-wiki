---
kind: issue
number: 1393
title: "Add an event for when a ProvisioningRequest is created for a Workload"
url: "https://github.com/kubernetes-sigs/kueue/issues/1393"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-12-01T21:29:53Z
updated: 2023-12-13T14:22:41Z
closed: 2023-12-13T14:22:41Z
labels: ["kind/feature"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "stuton", "tenzen-y", "trasc"]
mentioned: ["stuton"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1428]
reactions: 0
comments: 3
---

# Issue #1393: Add an event for when a ProvisioningRequest is created for a Workload

## Description

**What would you like to be added**:

An event associated to a Workload, for when the ProvisioningRequest is created, including it's name.

**Why is this needed**:

Useful for debugging problems

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-12-01T21:29:53Z · @alculquicondor labels: added `kind/feature`

### 2023-12-01T21:32:06Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1393#issuecomment-1836806023)

/assign @stuton

- 2023-12-01T21:32:08Z · @k8s-ci-robot assigned @stuton

### 2023-12-08T15:27:11Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1393#issuecomment-1847373440)

/assign

- 2023-12-08T15:27:13Z · @k8s-ci-robot assigned @trasc

### 2023-12-08T15:28:00Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1393#issuecomment-1847374768)

/unassign @stuton

- 2023-12-08T15:28:02Z · @k8s-ci-robot unassigned @stuton
- 2023-12-08T15:28:36Z · @trasc referenced in PR [#1428](https://github.com/kubernetes-sigs/kueue/pull/1428)
- 2023-12-13T14:22:41Z · @k8s-ci-robot closed this (completed)
