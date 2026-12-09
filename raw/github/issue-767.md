---
kind: issue
number: 767
title: "Job/MPIJob integration suite recreates the envtest for every test"
url: "https://github.com/kubernetes-sigs/kueue/issues/767"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-05-12T12:05:30Z
updated: 2023-05-31T14:39:47Z
closed: 2023-05-31T14:39:47Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [818]
reactions: 0
comments: 1
---

# Issue #767: Job/MPIJob integration suite recreates the envtest for every test

## Description

**What would you like to be cleaned**:

We should recreate the kueue-manager, but not the envtest.

This requires some refactoring in the integration test framework.

Ex: https://github.com/kubernetes-sigs/kueue/blob/main/test/integration/controller/mpijob/mpijob_controller_test.go#L70
And https://github.com/kubernetes-sigs/kueue/blob/main/test/integration/controller/job/job_controller_test.go#L71

**Why is this needed**:

To speed up the run time of the suite

## Timeline

- 2023-05-12T12:05:30Z · @alculquicondor labels: added `kind/cleanup`

### 2023-05-26T09:49:18Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/767#issuecomment-1564121934)

/assign

- 2023-05-26T09:49:19Z · @k8s-ci-robot assigned @trasc
- 2023-05-29T15:00:37Z · @trasc referenced in PR [#818](https://github.com/kubernetes-sigs/kueue/pull/818)
- 2023-05-31T14:39:47Z · @k8s-ci-robot closed this (completed)
