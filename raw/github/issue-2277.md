---
kind: issue
number: 2277
title: "enabling manageJobsWithoutQueueName breaks OpenShift clusters"
url: "https://github.com/kubernetes-sigs/kueue/issues/2277"
state: closed
state_reason: completed
author: "dgrove-oss"
author_association: MEMBER
created: 2024-05-24T18:54:29Z
updated: 2024-06-25T20:32:37Z
closed: 2024-06-25T20:32:35Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["alculquicondor", "dgrove-oss"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #2277: enabling manageJobsWithoutQueueName breaks OpenShift clusters

## Description

**What happened**:
Deploying Kueue with `manageJobsWithoutQueueName` set to true on an OpenShift cluster broke core system functionality. 
In particular,  batchv1/Jobs that are used by OpenShift operators to perform administrative operations were suspended indefinitely resulting in degraded system functionality. 

See #2119 for discussion of some alternative solutions, such as namespace-level configuration of `manageJobsWithoutQueueName`, namespace-level configuration of the `batch/jobs` integration, and removal of the `manageJobsWithoutQueueName` functionality entirely. 

**What you expected to happen**:
In the short run, we should at least document that this configuration is ill-advised.  Ideally, we should dynamically flag it as a configuration error.

In the longer run, we should implement one of the alternatives discussed in #2119. 

**How to reproduce it (as minimally and precisely as possible)**:

Deploy Kueue with `manageJobsWithoutQueueName` true and the `batch/jobs` integration enabled.  Deploy an operator that uses Jobs (for example the Node Feature Discovery Operator) and observe that the operator does not work as intended.

**Anything else we need to know?**:

**Environment**:
An OpenShift 2.14 cluster with Kueue configured to enable `manageJobsWithoutQueueName`.

## Timeline

- 2024-05-24T18:54:29Z · @dgrove-oss labels: added `kind/bug`

### 2024-05-24T19:57:06Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2277#issuecomment-2130268066)

Feel free to send a documentation PR warning about the use of the setting. But I'm still on the fence about adding more policy-like features in the Kueue.

- 2024-05-24T20:17:59Z · @dgrove-oss referenced in PR [#2279](https://github.com/kubernetes-sigs/kueue/pull/2279)

### 2024-06-25T20:32:31Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2277#issuecomment-2189917006)

/close
with #2279

- 2024-06-25T20:32:35Z · @k8s-ci-robot closed this (completed)
- 2024-06-25T20:32:36Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2277#issuecomment-2189917119)
