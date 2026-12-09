---
kind: issue
number: 1187
title: "Validate workload PodSetUpdates"
url: "https://github.com/kubernetes-sigs/kueue/issues/1187"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2023-10-09T13:59:44Z
updated: 2023-10-24T19:23:16Z
closed: 2023-10-24T19:23:16Z
labels: ["kind/bug"]
milestone: null
assignees: ["stuton"]
participants: ["alculquicondor", "mimowo", "stuton"]
mentioned: ["alculquicondor", "mwielgus", "stuton", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1220]
reactions: 0
comments: 5
---

# Issue #1187: Validate workload PodSetUpdates

## Description

**What happened**:

It is possible to set workload PodSetUpdates with invalid values, resulting in errors during workload admission.

**What you expected to happen**:

Fail fast on modifications to `workload.PodSetUpdates` which are performed by external controllers.

Validated things:
- `PodSetUpdates.name` should be a valid pod set name
- `PodSetUpdates.tolerations` should a valid list of tolerations, see https://github.com/kubernetes/kubernetes/blob/57d3cc66050545d7fefb0841e750a0a41df14144/pkg/apis/core/validation/validation.go#L3749
- validate annotations and labels, see: https://github.com/kubernetes/kubernetes/blob/57d3cc66050545d7fefb0841e750a0a41df14144/pkg/apis/core/validation/validation.go#L126

Proposed solution: workload webhook.

Part of  #1145

## Timeline

- 2023-10-09T13:59:44Z · @mimowo labels: added `kind/bug`

### 2023-10-09T14:00:15Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1187#issuecomment-1753072189)

FYI @mwielgus @trasc 
/assign @stuton

- 2023-10-09T14:00:17Z · @k8s-ci-robot (bot): @mimowo: GitHub didn't allow me to assign the following users: stuton. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have commented on this… · [link](https://github.com/kubernetes-sigs/kueue/issues/1187#issuecomment-1753072260)

### 2023-10-11T14:47:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1187#issuecomment-1757853878)

FYI @alculquicondor

### 2023-10-11T15:15:17Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1187#issuecomment-1757925422)

+1

### 2023-10-13T13:14:31Z · @stuton commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1187#issuecomment-1761502095)

/assign

- 2023-10-13T13:14:33Z · @k8s-ci-robot assigned @stuton
- 2023-10-18T10:05:22Z · @stuton referenced in PR [#1220](https://github.com/kubernetes-sigs/kueue/pull/1220)
- 2023-10-24T19:23:16Z · @k8s-ci-robot closed this (completed)
