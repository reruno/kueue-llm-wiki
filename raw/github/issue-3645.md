---
kind: issue
number: 3645
title: "TAS: CQ is not deactivated when there is no Topology"
url: "https://github.com/kubernetes-sigs/kueue/issues/3645"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-11-26T08:16:17Z
updated: 2024-12-11T16:48:05Z
closed: 2024-12-11T16:48:05Z
labels: ["kind/bug"]
milestone: null
assignees: ["mimowo"]
participants: ["mimowo"]
mentioned: ["mbobrovskyi", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3770]
reactions: 0
comments: 1
---

# Issue #3645: TAS: CQ is not deactivated when there is no Topology

## Description

**What happened**:

When a user creates a CQ pointing to TAS RF without Topology, then the CQ is not deactivated.

There is no way to know the Topology is missing other than creating a workload, but even then the error message is unclear; 

**What you expected to happen**:

Deactivate the CQ, similarly as we deactivate it for other mis-configuration issues, such as a missing RF.

**How to reproduce it (as minimally and precisely as possible)**:

Create the TAS structure without Topology, then create a workload targeting the CQ

## Timeline

- 2024-11-26T08:16:17Z · @mimowo labels: added `kind/bug`

### 2024-11-26T08:16:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3645#issuecomment-2499950967)

cc @tenzen-y @mbobrovskyi @PBundyra 
/assign

- 2024-11-26T08:17:00Z · @k8s-ci-robot assigned @mimowo
- 2024-11-28T09:11:49Z · @mimowo referenced in issue [#3599](https://github.com/kubernetes-sigs/kueue/issues/3599)
- 2024-12-09T11:53:49Z · @mimowo referenced in PR [#3770](https://github.com/kubernetes-sigs/kueue/pull/3770)
- 2024-12-11T16:48:06Z · @k8s-ci-robot closed this (completed)
