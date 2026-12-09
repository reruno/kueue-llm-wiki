---
kind: issue
number: 1198
title: "Add UTs for AdjustResources"
url: "https://github.com/kubernetes-sigs/kueue/issues/1198"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-10-11T19:03:51Z
updated: 2023-10-26T23:54:23Z
closed: 2023-10-26T23:54:23Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["alculquicondor", "kerthcet"]
mentioned: ["b1f030"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1225]
reactions: 1
comments: 3
---

# Issue #1198: Add UTs for AdjustResources

## Description

**What would you like to be cleaned**:

#1197 added a dedicated helper method to adjust resources from LimitRanges, RuntimeClass and limits.
They need some tests. I have a WIP in https://github.com/kubernetes-sigs/kueue/commit/7af676bc42aeef82e98d98930f0b04f67e483ffc

**Why is this needed**:

Increase coverage

## Timeline

- 2023-10-11T19:03:51Z · @alculquicondor labels: added `kind/cleanup`

### 2023-10-18T06:30:36Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1198#issuecomment-1767759765)

/kind help
/assign @B1F030

- 2023-10-18T06:30:38Z · @k8s-ci-robot (bot): @kerthcet: The label(s) `kind/help` cannot be applied, because the repository doesn't have them. · [link](https://github.com/kubernetes-sigs/kueue/issues/1198#issuecomment-1767759797)
- 2023-10-18T06:30:38Z · @k8s-ci-robot (bot): @kerthcet: GitHub didn't allow me to assign the following users: B1F030. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have commented on th… · [link](https://github.com/kubernetes-sigs/kueue/issues/1198#issuecomment-1767759799)
- 2023-10-19T10:57:59Z · @B1F030 referenced in PR [#1225](https://github.com/kubernetes-sigs/kueue/pull/1225)
- 2023-10-26T23:54:23Z · @k8s-ci-robot closed this (completed)
- 2024-02-04T03:20:18Z · @B1F030 referenced in kubernetes/org issue [#4732](https://github.com/kubernetes/org/issues/4732)
