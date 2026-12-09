---
kind: issue
number: 1159
title: "Docs on using queue visibility feature for cluster queues"
url: "https://github.com/kubernetes-sigs/kueue/issues/1159"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2023-09-25T08:21:09Z
updated: 2023-09-29T16:40:45Z
closed: 2023-09-29T16:40:45Z
labels: ["kind/documentation"]
milestone: null
assignees: ["stuton"]
participants: ["mimowo", "stuton", "tenzen-y"]
mentioned: ["alculquicondor", "stuton", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1168]
reactions: 0
comments: 7
---

# Issue #1159: Docs on using queue visibility feature for cluster queues

## Description

A new docs page for the feature: https://github.com/kubernetes-sigs/kueue/issues/168

I think it could go under the tasks page: https://kueue.sigs.k8s.io/docs/tasks/, say "Monitor pending workloads in queue status". 

This could focus on the "done" part for now - the cluster queues. It would be extended for local queues in the future.

## Timeline

### 2023-09-25T08:21:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1159#issuecomment-1733154774)

FYI @stuton

### 2023-09-25T08:21:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1159#issuecomment-1733155551)

FYI @tenzen-y @alculquicondor 
For thoughts

### 2023-09-25T08:22:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1159#issuecomment-1733157026)

xref: https://github.com/kubernetes-sigs/kueue/issues/168

### 2023-09-25T08:41:27Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1159#issuecomment-1733185822)

How about "Monitor pending workloads"? We use `queue` as a shorter name for localQueue. So, it would be better to avoid using `queue` as a part of the title.

https://github.com/kubernetes-sigs/kueue/blob/4aea01deffc41a0c190df6608000ba2f6ab9a9c9/apis/kueue/v1beta1/localqueue_types.go#L95

### 2023-09-25T11:46:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1159#issuecomment-1733504708)

> How about "Monitor pending workloads"? 

sgtm

### 2023-09-25T13:44:16Z · @stuton commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1159#issuecomment-1733742608)

/assign

- 2023-09-25T13:44:18Z · @k8s-ci-robot assigned @stuton

### 2023-09-26T02:57:16Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1159#issuecomment-1734751098)

/kind documentation

- 2023-09-26T02:57:18Z · @k8s-ci-robot labels: added `kind/documentation`
- 2023-09-28T10:11:46Z · @stuton referenced in PR [#1168](https://github.com/kubernetes-sigs/kueue/pull/1168)
- 2023-09-29T16:40:45Z · @k8s-ci-robot closed this (completed)
