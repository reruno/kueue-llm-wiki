---
kind: issue
number: 208
title: "Add default queue name for not configured workload"
url: "https://github.com/kubernetes-sigs/kueue/issues/208"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2022-04-12T10:28:22Z
updated: 2022-04-13T12:34:45Z
closed: 2022-04-12T19:59:30Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["ahg-g", "alculquicondor", "kerthcet"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #208: Add default queue name for not configured workload

## Description

**What would you like to be added**:
Currently we construct workload in https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/workload/job/job_controller.go#L402-L418, but job's queue name might be empty. we should verify this or add a default one.

**Why is this needed**:

## Timeline

- 2022-04-12T10:28:22Z · @kerthcet labels: added `kind/feature`
- 2022-04-12T10:28:50Z · @kerthcet referenced in PR [#205](https://github.com/kubernetes-sigs/kueue/pull/205)

### 2022-04-12T13:47:23Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/208#issuecomment-1096752710)

Queues are namespaced, so there is no "default" queue that would apply to all workloads.

### 2022-04-12T19:59:20Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/208#issuecomment-1097157581)

Also, if the admin wishes to set defaults, it should happen on object creation via a webhook or policy agent.

/close

- 2022-04-12T19:59:30Z · @k8s-ci-robot (bot): @ahg-g: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/208#issuecomment-1097157748)
- 2022-04-12T19:59:30Z · @k8s-ci-robot closed this (completed)

### 2022-04-12T23:50:21Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/208#issuecomment-1097385253)

Currently we enable `ManageJobsWithoutQueueName` to manage the job controller behavior. But if we set queueName in job's annotations, job controller will also take over. I wonder whether this is as you expected. At least to me, `ManageJobsWithoutQueueName` should own the full control whatever we set queueName of not.

https://github.com/kubernetes-sigs/kueue/blob/0e7406aca14d7ec8faeb387cedb2237d36d8f85d/pkg/controller/workload/job/job_controller.go#L136-L139

### 2022-04-13T12:34:45Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/208#issuecomment-1097998021)

`r.manageJobsWithoutQueueName` is doing what you say. If it's true, the entire conditional is true and the rest of kueue's job controller runs, effectively "taking over".
