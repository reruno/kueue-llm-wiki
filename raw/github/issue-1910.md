---
kind: issue
number: 1910
title: "sample-pytorchjob should update to cuda12+ and pytorch 2.0"
url: "https://github.com/kubernetes-sigs/kueue/issues/1910"
state: closed
state_reason: completed
author: "village-way"
author_association: CONTRIBUTOR
created: 2024-03-26T01:59:25Z
updated: 2024-04-19T12:49:29Z
closed: 2024-04-19T12:49:29Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["kannon92", "tenzen-y", "village-way"]
mentioned: ["village-way"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1992]
reactions: 0
comments: 4
---

# Issue #1910: sample-pytorchjob should update to cuda12+ and pytorch 2.0

## Description

**What would you like to be added**:

sample-pytorchjob should update cuda and pytorch version, the image in the `examples/jobs/sample-pytorchjob.yaml` is too old. 

**Why is this needed**:

the sample pytorchjob failed to run on ubuntu 22.04 with cuda12.3

**Completion requirements**:

This enhancement requires the following artifacts:
the image `docker.io/kubeflowkatib/pytorch-mnist:v1beta1-45c5727` is from kubeflowkatib and the dockerfile is updated by https://github.com/kubeflow/katib/pull/2278 

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-03-26T01:59:25Z · @village-way labels: added `kind/feature`

### 2024-04-15T17:12:34Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1910#issuecomment-2057424923)

@village-way would you be willing to submit a PR? Generally, we should use examples from kubeflow.

### 2024-04-15T19:05:09Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1910#issuecomment-2057612282)

@village-way I'd be happy to review the opened PR :)

### 2024-04-16T01:02:21Z · @village-way commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1910#issuecomment-2058054550)

> @village-way I'd be happy to review the opened PR :)

I'm very excited to do this. I'll submit the PR a little later.

- 2024-04-17T02:45:57Z · @village-way referenced in PR [#1992](https://github.com/kubernetes-sigs/kueue/pull/1992)

### 2024-04-17T12:53:33Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1910#issuecomment-2061192761)

Thank you @village-way for picking this up!

- 2024-04-19T12:49:29Z · @k8s-ci-robot closed this (completed)
