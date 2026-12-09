---
kind: issue
number: 1359
title: "Add integration test to show that Job continues when ProvisioningRequest is deleted"
url: "https://github.com/kubernetes-sigs/kueue/issues/1359"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2023-11-22T16:22:30Z
updated: 2023-12-15T15:52:40Z
closed: 2023-12-15T15:52:40Z
labels: ["good first issue", "help wanted", "triage/accepted"]
milestone: null
assignees: ["B1F030"]
participants: ["alculquicondor", "B1F030", "mimowo"]
mentioned: ["alculquicondor"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1423]
reactions: 0
comments: 5
---

# Issue #1359: Add integration test to show that Job continues when ProvisioningRequest is deleted

## Description

We need to ensure this scenario is covered. It is experimentally verified to be the case, but we need to prevent regressions here.

The ProvisioningRequest can be deleted, and the job is able to run because Cluster Autoscaler does not collect nodes with bound pods.

## Timeline

### 2023-11-22T16:23:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1359#issuecomment-1823085445)

cc @alculquicondor

### 2023-11-22T16:27:53Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1359#issuecomment-1823092871)

/triage accepted

- 2023-11-22T16:27:56Z · @k8s-ci-robot labels: added `triage/accepted`

### 2023-11-22T16:28:04Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1359#issuecomment-1823093166)

/good-first-issue

- 2023-11-22T16:28:06Z · @k8s-ci-robot (bot): @alculquicondor: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are the… · [link](https://github.com/kubernetes-sigs/kueue/issues/1359#issuecomment-1823093230)
- 2023-11-22T16:28:07Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`

### 2023-11-23T09:52:10Z · @B1F030 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1359#issuecomment-1824092305)

/assign
I'm glad to help. Planning to do this after [KEP-1224](https://github.com/kubernetes-sigs/kueue/pull/1331).

- 2023-11-23T09:52:12Z · @k8s-ci-robot assigned @B1F030
- 2023-12-08T07:39:37Z · @B1F030 referenced in PR [#1423](https://github.com/kubernetes-sigs/kueue/pull/1423)
- 2023-12-15T15:52:41Z · @k8s-ci-robot closed this (completed)
- 2024-02-04T03:20:18Z · @B1F030 referenced in kubernetes/org issue [#4732](https://github.com/kubernetes/org/issues/4732)
