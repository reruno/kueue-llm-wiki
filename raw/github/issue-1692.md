---
kind: issue
number: 1692
title: "Only requeue workloads in cohort when space frees up"
url: "https://github.com/kubernetes-sigs/kueue/issues/1692"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-02-06T13:57:31Z
updated: 2024-02-26T16:41:45Z
closed: 2024-02-26T16:41:44Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["alculquicondor", "Bharadwajshivam28", "tenzen-y"]
mentioned: ["alculquicondor"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #1692: Only requeue workloads in cohort when space frees up

## Description

**What would you like to be added**:

When something happens in the cluster that frees up space, like:
- Workload finishing
- Workload partial reclaim
- ClusterQueue resize,

only requeue the Workloads that are in the same cohort as the event

**Why is this needed**:

This would avoid unnecessary admission attempts for Workloads that don't fit.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-02-06T13:57:31Z · @alculquicondor labels: added `kind/feature`

### 2024-02-06T13:59:17Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1692#issuecomment-1929726356)

Oops, this is actually what is currently implemented https://github.com/kubernetes-sigs/kueue/blob/892d85c35a94c875005d6b547710ad06704bccf9/pkg/queue/manager.go#L371-L377

### 2024-02-26T10:04:45Z · @Bharadwajshivam28 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1692#issuecomment-1963741941)

Hey @alculquicondor I can try it but I need some steps to get started

### 2024-02-26T14:15:49Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1692#issuecomment-1964248426)

@alculquicondor As I checked [this comment](https://github.com/kubernetes-sigs/kueue/issues/1692#issuecomment-1929726356), this had already completed, right?

### 2024-02-26T16:41:40Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1692#issuecomment-1964608743)

Oh yes, sorry, I forgot to close

/close

- 2024-02-26T16:41:44Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1692#issuecomment-1964609007)
- 2024-02-26T16:41:44Z · @k8s-ci-robot closed this (completed)
