---
kind: issue
number: 652
title: "Can we use tfjob or pytorchjob in kueue?"
url: "https://github.com/kubernetes-sigs/kueue/issues/652"
state: closed
state_reason: completed
author: "KunWuLuan"
author_association: MEMBER
created: 2023-03-20T11:46:55Z
updated: 2023-03-29T02:20:29Z
closed: 2023-03-20T12:06:04Z
labels: ["kind/support"]
milestone: null
assignees: []
participants: ["alculquicondor", "KunWuLuan", "tenzen-y"]
mentioned: ["kunwuluan"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #652: Can we use tfjob or pytorchjob in kueue?

## Description

Kueue automatically creates a Workload for MPI Job and Job. Will it create workload for tfjob or pytorchjob?

## Timeline

- 2023-03-20T11:46:55Z · @KunWuLuan labels: added `kind/support`

### 2023-03-20T12:05:59Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/652#issuecomment-1476105843)

@KunWuLuan Thank you for creating this issue!

We haven’t supported TFJob and PyTorchJob, yet.
You can keep tracking the feature in #297.

/close

- 2023-03-20T12:06:04Z · @k8s-ci-robot closed this (completed)
- 2023-03-20T12:06:05Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/652#issuecomment-1476105958)

### 2023-03-20T13:20:57Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/652#issuecomment-1476223766)

We are currently blocked on this https://github.com/kubeflow/common/pull/196

### 2023-03-29T02:20:29Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/652#issuecomment-1487854058)

Ok, thanks for help : )
