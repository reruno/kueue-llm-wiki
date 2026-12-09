---
kind: issue
number: 1841
title: "Move logic to evict on Workload deactivation to the Workload controller"
url: "https://github.com/kubernetes-sigs/kueue/issues/1841"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-03-14T16:11:37Z
updated: 2024-05-06T19:45:42Z
closed: 2024-05-06T19:45:42Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["tenzen-y"]
participants: ["alculquicondor", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2131]
reactions: 0
comments: 3
---

# Issue #1841: Move logic to evict on Workload deactivation to the Workload controller

## Description

**What would you like to be cleaned**:

The logic is currently in the job reconciler:
https://github.com/kubernetes-sigs/kueue/blob/a96927de470d985f17b03a328c33bb8547eae9a4/pkg/controller/jobframework/reconciler.go#L422-L429

**Why is this needed**:

1. The logic is fully independent of the job
2. If an integration decides not to use the job reconciler framework, they would have to re-implement this logic.

## Timeline

- 2024-03-14T16:11:37Z · @alculquicondor labels: added `kind/cleanup`
- 2024-03-14T16:12:11Z · @alculquicondor referenced in PR [#1838](https://github.com/kubernetes-sigs/kueue/pull/1838)

### 2024-03-14T16:27:23Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1841#issuecomment-1997851418)

/assign

- 2024-03-14T16:27:24Z · @k8s-ci-robot assigned @tenzen-y

### 2024-03-14T16:28:22Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1841#issuecomment-1997853349)

First of all, I will try to investigate the reason why we added this logic to the jobs controller.

### 2024-03-28T17:56:51Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1841#issuecomment-2025801929)

> kueue/pkg/controller/jobframework/reconciler.go

I sought https://github.com/kubernetes-sigs/kueue/pull/1252, but I could not find any reasonable reason to put this logic on the job framework-controller.

So, I'll try to move it to the workload-controller.

- 2024-05-05T12:55:45Z · @tenzen-y referenced in PR [#2131](https://github.com/kubernetes-sigs/kueue/pull/2131)
- 2024-05-06T19:45:42Z · @k8s-ci-robot closed this (completed)
