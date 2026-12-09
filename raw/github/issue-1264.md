---
kind: issue
number: 1264
title: "Adding toleration to the job doesn't trigger workload change."
url: "https://github.com/kubernetes-sigs/kueue/issues/1264"
state: closed
state_reason: completed
author: "yaroslava-serdiuk"
author_association: MEMBER
created: 2023-10-26T09:36:54Z
updated: 2024-01-16T05:49:30Z
closed: 2024-01-16T05:49:30Z
labels: ["kind/support"]
milestone: null
assignees: ["stuton"]
participants: ["alculquicondor", "stuton", "trasc", "yaroslava-serdiuk"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1304]
reactions: 0
comments: 2
---

# Issue #1264: Adding toleration to the job doesn't trigger workload change.

## Description

Due to [documentation](https://kubernetes.io/docs/concepts/workloads/controllers/job/#mutable-scheduling-directives) 
> The fields in a Job's pod template that can be updated are node affinity, node selector, tolerations, labels, annotations and scheduling gates

However modifying those fields doesn't trigger any change in job reconciler, because workload identified as matched to the updated job (https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/jobframework/reconciler.go#L409)

We already have a todo to fix this https://github.com/kubernetes-sigs/kueue/blob/main/pkg/util/equality/podset.go#L27

## Timeline

- 2023-10-26T09:36:54Z · @yaroslava-serdiuk labels: added `kind/support`
- 2023-10-26T10:54:58Z · @yaroslava-serdiuk referenced in PR [#1223](https://github.com/kubernetes-sigs/kueue/pull/1223)

### 2023-10-26T12:11:36Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1264#issuecomment-1780989006)

> We already have a todo to fix this https://github.com/kubernetes-sigs/kueue/blob/main/pkg/util/equality/podset.go#L27

Indeed, at least for tolerations which could influence the flavor assigned, we should update the podsets, however the toleratoins can also be changed (in the job) by Kueue on startJob()/stopJob(), this should be taken into account and propagate the change only when the workload is not reserving quota.

### 2023-10-26T17:56:41Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1264#issuecomment-1781579070)

/assign stuton

- 2023-10-26T17:56:43Z · @k8s-ci-robot assigned @stuton
- 2023-11-02T14:14:00Z · @stuton referenced in PR [#1304](https://github.com/kubernetes-sigs/kueue/pull/1304)
- 2024-01-16T05:49:30Z · @k8s-ci-robot closed this (completed)
