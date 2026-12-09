---
kind: issue
number: 2138
title: "[kueuectl] Add resume LocalQueue command"
url: "https://github.com/kubernetes-sigs/kueue/issues/2138"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-05-06T07:22:22Z
updated: 2024-06-17T18:29:20Z
closed: 2024-06-17T18:29:20Z
labels: ["kind/feature"]
milestone: null
assignees: ["rainfd"]
participants: ["mbobrovskyi", "rainfd"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2415]
reactions: 0
comments: 1
---

# Issue #2138: [kueuectl] Add resume LocalQueue command

## Description

**What would you like to be added**:
Add resume LocalQueue command.

**Why is this needed**:
To resumes admission of Workloads coming from the given LocalQueue. This requires adding StopPolicy to LocalQueue and enforcing its changes in ClusterQueue (#2109).

Design details https://github.com/kubernetes-sigs/kueue/tree/main/keps/2076-kueuectl#resume-localqueue.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-05-06T07:22:22Z · @mbobrovskyi labels: added `kind/feature`
- 2024-05-06T07:31:43Z · @mbobrovskyi referenced in issue [#2076](https://github.com/kubernetes-sigs/kueue/issues/2076)

### 2024-06-11T22:52:40Z · @rainfd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2138#issuecomment-2161729118)

/assign

- 2024-06-11T22:52:42Z · @k8s-ci-robot assigned @rainfd
- 2024-06-16T02:05:04Z · @rainfd referenced in PR [#2415](https://github.com/kubernetes-sigs/kueue/pull/2415)
- 2024-06-17T18:29:20Z · @k8s-ci-robot closed this (completed)
