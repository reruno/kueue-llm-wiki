---
kind: issue
number: 1217
title: "Document Dynamic reclaiming"
url: "https://github.com/kubernetes-sigs/kueue/issues/1217"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-10-17T13:26:47Z
updated: 2023-10-24T13:22:44Z
closed: 2023-10-24T13:22:44Z
labels: ["kind/documentation"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "tenzen-y", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1245]
reactions: 0
comments: 2
---

# Issue #1217: Document Dynamic reclaiming

## Description

**What would you like to be cleaned**:

Document how we release quota as pod finish, and how this is calculated for k8s Jobs.
Explain semantics around preemption.

**Why is this needed**:

Improve documentation and clarify expectations, as seen in https://github.com/kubernetes-sigs/kueue/issues/1215

## Timeline

- 2023-10-17T13:26:47Z · @alculquicondor labels: added `kind/cleanup`

### 2023-10-17T13:30:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1217#issuecomment-1766425528)

/remove-kind cleanup
/kind documentation

- 2023-10-17T13:30:52Z · @k8s-ci-robot labels: added `kind/documentation`; removed `kind/cleanup`

### 2023-10-23T12:31:26Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1217#issuecomment-1775089502)

/assign

- 2023-10-23T12:31:28Z · @k8s-ci-robot assigned @trasc
- 2023-10-23T13:11:13Z · @trasc referenced in PR [#1245](https://github.com/kubernetes-sigs/kueue/pull/1245)
- 2023-10-24T13:22:45Z · @k8s-ci-robot closed this (completed)
