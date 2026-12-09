---
kind: issue
number: 5561
title: "Don't trigger second scheduling pass for Finished or Evicted workloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/5561"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-06-09T09:12:20Z
updated: 2025-06-10T05:59:12Z
closed: 2025-06-10T05:59:10Z
labels: ["kind/bug"]
milestone: null
assignees: ["mimowo"]
participants: ["mimowo", "tenzen-y"]
mentioned: ["pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #5561: Don't trigger second scheduling pass for Finished or Evicted workloads

## Description

**What happened**:

Currently second pass of scheduling might be triggered for Evicted or Finished workloads. This occasionally happens in case of https://github.com/kubernetes-sigs/kueue/issues/5511

**What you expected to happen**:

evicted or finished workloads, or without quota reservation never trigger second pass.

**How to reproduce it (as minimally and precisely as possible)**:

There is no easy repro, but running the test in https://github.com/kubernetes-sigs/kueue/issues/5511 reproduces it occasionally when the workload is evicted, but the annotation is still present (because the annotation is removed in the follow up request).

This would not be happening if the annotation was replaced by status field as described here: https://github.com/kubernetes-sigs/kueue/issues/5560

## Timeline

- 2025-06-09T09:12:21Z · @mimowo labels: added `kind/bug`

### 2025-06-09T09:12:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5561#issuecomment-2955172315)

cc @PBundyra 
/assign 
tentatively

- 2025-06-09T09:12:39Z · @k8s-ci-robot assigned @mimowo
- 2025-06-09T09:22:16Z · @mimowo referenced in issue [#5511](https://github.com/kubernetes-sigs/kueue/issues/5511)

### 2025-06-09T10:33:05Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5561#issuecomment-2955392358)

What does `second scheduling pass` mean?

### 2025-06-09T11:37:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5561#issuecomment-2955535680)

It means that the scheduler makes another pass on the workload to adjust the "admission". Currently we have 2 use cases:
- TAS after new infra nodes are created after ProvisioiningRequest
- node replacement for TAS for failed nodes

### 2025-06-10T05:52:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5561#issuecomment-2957764582)

> It means that the scheduler makes another pass on the workload to adjust the "admission". Currently we have 2 use cases:
> 
> * TAS after new infra nodes are created after ProvisioiningRequest
> * node replacement for TAS for failed nodes

Ah, I see. That makes sense. Thank you.

### 2025-06-10T05:59:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5561#issuecomment-2957775162)

/close 
as https://github.com/kubernetes-sigs/kueue/pull/5585 is merged. I forgot to add the issue to PR description.

- 2025-06-10T05:59:10Z · @k8s-ci-robot closed this (completed)
- 2025-06-10T05:59:11Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5561#issuecomment-2957775305)
