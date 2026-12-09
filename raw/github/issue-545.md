---
kind: issue
number: 545
title: "Add a condition to LocalQueue when it points to a ClusterQueue that doesn't exist"
url: "https://github.com/kubernetes-sigs/kueue/issues/545"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-02-02T21:14:47Z
updated: 2023-03-17T17:47:19Z
closed: 2023-03-17T17:47:19Z
labels: ["kind/feature"]
milestone: null
assignees: ["tenzen-y"]
participants: ["alculquicondor", "tenzen-y"]
mentioned: ["alculquicondor"]
issue_type: null
parent: null
sub_issues: []
closed_by: [623]
reactions: 0
comments: 4
---

# Issue #545: Add a condition to LocalQueue when it points to a ClusterQueue that doesn't exist

## Description

**What would you like to be added**:

A conditions field in the LocalQueueStatus and add one condition through the LocalQueue that reports if a ClusterQueue doesn't exist.

**Why is this needed**:

Better observability

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [x] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-02-02T21:14:47Z · @alculquicondor labels: added `kind/feature`
- 2023-02-02T21:15:52Z · @alculquicondor referenced in PR [#532](https://github.com/kubernetes-sigs/kueue/pull/532)

### 2023-03-08T16:13:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/545#issuecomment-1460437119)

@alculquicondor Will you take this issue? If not, I'd like to take this one :)

### 2023-03-08T16:20:55Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/545#issuecomment-1460448153)

Sure, go ahead

### 2023-03-08T16:23:05Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/545#issuecomment-1460451303)

> Sure, go ahead

Thanks. First, I will propose the API changes in this issue.

### 2023-03-08T17:05:16Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/545#issuecomment-1460511713)

> A conditions field in the LocalQueueStatus and add one condition through the LocalQueue that reports if a ClusterQueue doesn't exist.

I was misunderstanding the above comment. That means just adding a `[]metav1.condition` field to LocalQueueStatus, similar to ClusterQueue. So we may not need a proposal for API changes in this issue :)

/assign

- 2023-03-08T17:05:27Z · @k8s-ci-robot assigned @tenzen-y
- 2023-03-13T04:22:29Z · @tenzen-y referenced in PR [#623](https://github.com/kubernetes-sigs/kueue/pull/623)
- 2023-03-17T17:47:19Z · @k8s-ci-robot closed this (completed)
