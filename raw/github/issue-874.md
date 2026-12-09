---
kind: issue
number: 874
title: "Chart misses settings for securitycontext"
url: "https://github.com/kubernetes-sigs/kueue/issues/874"
state: closed
state_reason: completed
author: "bh-tt"
author_association: CONTRIBUTOR
created: 2023-06-19T10:13:13Z
updated: 2023-07-04T11:20:56Z
closed: 2023-07-04T11:20:56Z
labels: ["kind/feature"]
milestone: null
assignees: ["bh-tt"]
participants: ["alculquicondor", "bh-tt"]
mentioned: ["bh-tt"]
issue_type: null
parent: null
sub_issues: []
closed_by: [878]
reactions: 0
comments: 6
---

# Issue #874: Chart misses settings for securitycontext

## Description

**What would you like to be added**:
The chart has a fixed securityContext for the manager, which only sets allowPrivilegeEscalation to false. There are several more hardening settings to apply, like running as a specific user and enforcing a readOnlyRootFilesystem.
**Why is this needed**:
It is best practice to harden pods as much as possible, especially when it comes to controllers
**Completion requirements**:
Support a `.controllerManager.manager.podSecurityContext` and `.controllerManager.manager.securityContext` field whose value is simply inserted into the pod spec. The default can stay the same as now but will be defined in the chart values instead of the template. This allows compatibility with any future additions as well.

## Timeline

- 2023-06-19T10:13:13Z · @bh-tt labels: added `kind/feature`

### 2023-06-19T12:02:17Z · @bh-tt commented · [link](https://github.com/kubernetes-sigs/kueue/issues/874#issuecomment-1597059631)

I'd be willing to supply a PR of course.

### 2023-06-19T13:06:12Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/874#issuecomment-1597159226)

Thanks, feel free to assign it to yourself and send a PR

### 2023-06-19T13:07:24Z · @bh-tt commented · [link](https://github.com/kubernetes-sigs/kueue/issues/874#issuecomment-1597161681)

/assign me

- 2023-06-19T13:07:25Z · @k8s-ci-robot (bot): @bh-tt: GitHub didn't allow me to assign the following users: me. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have commented on this issu… · [link](https://github.com/kubernetes-sigs/kueue/issues/874#issuecomment-1597161748)

### 2023-06-19T13:07:46Z · @bh-tt commented · [link](https://github.com/kubernetes-sigs/kueue/issues/874#issuecomment-1597162339)

/assign @bh-tt

- 2023-06-19T13:07:47Z · @k8s-ci-robot assigned @bh-tt
- 2023-06-20T11:55:21Z · @bh-tt referenced in PR [#878](https://github.com/kubernetes-sigs/kueue/pull/878)

### 2023-06-20T11:55:36Z · @bh-tt commented · [link](https://github.com/kubernetes-sigs/kueue/issues/874#issuecomment-1598634294)

See #878

- 2023-07-04T11:20:56Z · @k8s-ci-robot closed this (completed)
- 2024-12-13T23:29:48Z · @rptaylor referenced in issue [#3850](https://github.com/kubernetes-sigs/kueue/issues/3850)
