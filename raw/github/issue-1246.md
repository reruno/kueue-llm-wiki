---
kind: issue
number: 1246
title: "[Provisioning ACC] Add an event recorder."
url: "https://github.com/kubernetes-sigs/kueue/issues/1246"
state: closed
state_reason: completed
author: trasc
author_association: MEMBER
created: 2023-10-23T14:54:22Z
updated: 2023-11-14T16:08:16Z
closed: 2023-11-14T16:08:16Z
labels: ["kind/feature"]
milestone: null
assignees: ["stuton"]
participants: ["stuton", "tenzen-y", "trasc"]
mentioned: ["tenzen-y", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1271]
reactions: 0
comments: 5
---

# Issue #1246: [Provisioning ACC] Add an event recorder.

## Description

**What would you like to be added**:
An Event recorder in the Provisioning Admission Check Controller.

**Why is this needed**:

- Ease tracing the Admission Check State changes in the workloads lifecycle.
- Ease tracing the Admission Check `Active` condition status changes.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-10-23T14:54:22Z · @trasc labels: added `kind/feature`

### 2023-10-25T10:15:16Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1246#issuecomment-1778945479)

/assign

- 2023-10-25T10:15:18Z · @k8s-ci-robot assigned @trasc

### 2023-10-25T13:10:47Z · @stuton commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1246#issuecomment-1779243582)

/assign

- 2023-10-25T13:10:49Z · @k8s-ci-robot assigned @stuton

### 2023-10-25T13:43:07Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1246#issuecomment-1779308620)

Who is working on this issue?

### 2023-10-25T13:44:36Z · @stuton commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1246#issuecomment-1779311525)

@tenzen-y, I will
/unassign @trasc

- 2023-10-25T13:44:37Z · @k8s-ci-robot unassigned @trasc

### 2023-10-25T13:45:30Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1246#issuecomment-1779313305)

> @tenzen-y, I will /unassign @trasc

Thank you for letting me know.

- 2023-10-26T15:18:00Z · @stuton referenced in PR [#1271](https://github.com/kubernetes-sigs/kueue/pull/1271)
- 2023-11-14T16:08:17Z · @k8s-ci-robot closed this (completed)
