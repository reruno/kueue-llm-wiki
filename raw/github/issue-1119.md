---
kind: issue
number: 1119
title: "Commonize KubeflowJob Tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/1119"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2023-09-14T08:27:08Z
updated: 2023-11-16T13:27:30Z
closed: 2023-11-16T13:27:30Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["stuton"]
participants: ["alculquicondor", "stuton", "tenzen-y", "yaroslava-serdiuk"]
mentioned: ["stuton", "yaroslava-serdiuk"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1310]
reactions: 1
comments: 3
---

# Issue #1119: Commonize KubeflowJob Tests

## Description

**What would you like to be cleaned**:
We should commonize integration tests for KubeflowJobs and move test cases depending on kubeflow frameworks (TFJob, PyTorchJob...) to unit tests.

Follow-up: https://github.com/kubernetes-sigs/kueue/pull/1114#discussion_r1324240711

**Why is this needed**:
The KubeflowJobs's reconciler is commonized in https://github.com/kubernetes-sigs/kueue/blob/e5692d83fd841a57e9b41c50b48ba6776c7c134e/pkg/controller/jobs/kubeflow/kubeflowjob/kubeflowjob_controller.go, and some integration test cases are overkill.

## Timeline

- 2023-09-14T08:27:08Z · @tenzen-y labels: added `kind/cleanup`
- 2023-09-14T08:28:26Z · @tenzen-y referenced in PR [#1114](https://github.com/kubernetes-sigs/kueue/pull/1114)

### 2023-10-03T13:09:04Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1119#issuecomment-1744947091)

/assign

- 2023-10-03T13:09:06Z · @k8s-ci-robot assigned @yaroslava-serdiuk
- 2023-10-20T20:04:47Z · @tenzen-y referenced in PR [#1191](https://github.com/kubernetes-sigs/kueue/pull/1191)

### 2023-10-27T13:55:44Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1119#issuecomment-1782962561)

/unassign @yaroslava-serdiuk
/assign @stuton 
Anton, could you follow up with the rest of the Kubeflow integration tests, in a similar manner to #1191 ?

- 2023-10-27T13:55:46Z · @k8s-ci-robot unassigned @yaroslava-serdiuk
- 2023-10-27T13:55:47Z · @k8s-ci-robot assigned @stuton

### 2023-10-27T14:12:43Z · @stuton commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1119#issuecomment-1782988367)

For sure, I will have a look

- 2023-11-06T19:03:10Z · @stuton referenced in PR [#1310](https://github.com/kubernetes-sigs/kueue/pull/1310)
- 2023-11-16T13:27:31Z · @k8s-ci-robot closed this (completed)
