---
kind: issue
number: 3331
title: "Use DeactivationTarget to improve message when deactivating due to Rejected AdmissionChecks"
url: "https://github.com/kubernetes-sigs/kueue/issues/3331"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-10-28T07:57:56Z
updated: 2024-11-12T14:30:50Z
closed: 2024-11-12T14:30:49Z
labels: ["kind/feature"]
milestone: null
assignees: ["KPostOffice"]
participants: ["KPostOffice", "mimowo", "tenzen-y"]
mentioned: ["kpostoffice", "mbobrovskyi", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3350]
reactions: 0
comments: 7
---

# Issue #3331: Use DeactivationTarget to improve message when deactivating due to Rejected AdmissionChecks

## Description

**What would you like to be added**:

When deactivating due to rejected admission checks we just active=false: https://github.com/kubernetes-sigs/kueue/blob/3d278a9ada0cd7e994bd17201d23e314ffefc0f0/pkg/controller/core/workload_controller.go#L370-L379
Then, the generic message for the `Evicted` condition is set [here](https://github.com/kubernetes-sigs/kueue/blob/3d278a9ada0cd7e994bd17201d23e314ffefc0f0/pkg/controller/core/workload_controller.go#L189).

The message can be improved when DeactivationTarget is used, see [here](https://github.com/kubernetes-sigs/kueue/blob/3d278a9ada0cd7e994bd17201d23e314ffefc0f0/pkg/controller/core/workload_controller.go#L194).

The message candidate: `The workload is deactivated due to rejected AdmissionChecks(s): check1, check2.`

**Why is this needed**:

To inform the end user about the reason of deactivation.

## Timeline

- 2024-10-28T07:57:56Z · @mimowo labels: added `kind/feature`

### 2024-10-28T07:58:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3331#issuecomment-2440798095)

cc @PBundyra @tenzen-y @mbobrovskyi

### 2024-10-28T08:03:47Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3331#issuecomment-2440807956)

I was supposed to improve this mechanism in https://github.com/kubernetes-sigs/kueue/issues/1353.
So, I guess that @PBundyra is implementing this improvement now.

### 2024-11-05T06:47:39Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3331#issuecomment-2456368924)

I see @KPostOffice is already working on this under https://github.com/kubernetes-sigs/kueue/pull/3350/

### 2024-11-05T06:48:15Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3331#issuecomment-2456369676)

/assign @KPostOffice

- 2024-11-05T06:48:18Z · @k8s-ci-robot (bot): @mimowo: GitHub didn't allow me to assign the following users: KPostOffice. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have commented on… · [link](https://github.com/kubernetes-sigs/kueue/issues/3331#issuecomment-2456369735)

### 2024-11-05T06:49:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3331#issuecomment-2456371094)

@KPostOffice you should be able to assign yourself

- 2024-11-05T12:37:33Z · @PBundyra referenced in PR [#3456](https://github.com/kubernetes-sigs/kueue/pull/3456)

### 2024-11-05T15:26:11Z · @KPostOffice commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3331#issuecomment-2457470429)

/assign

- 2024-11-05T15:26:14Z · @k8s-ci-robot assigned @KPostOffice
- 2024-11-12T14:15:51Z · @KPostOffice referenced in PR [#3350](https://github.com/kubernetes-sigs/kueue/pull/3350)
- 2024-11-12T14:30:50Z · @k8s-ci-robot closed this (completed)
