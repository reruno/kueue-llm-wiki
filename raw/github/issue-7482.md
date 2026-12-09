---
kind: issue
number: 7482
title: "Trainer v2: Remove temporary `runtimeInfo` wrapper"
url: "https://github.com/kubernetes-sigs/kueue/issues/7482"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-10-31T12:03:35Z
updated: 2025-11-12T10:32:59Z
closed: 2025-11-12T10:32:59Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow", "tenzen-y"]
mentioned: ["kaisoz", "mimowo", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7607]
reactions: 2
comments: 3
---

# Issue #7482: Trainer v2: Remove temporary `runtimeInfo` wrapper

## Description

**What would you like to be cleaned**:
I would like to remove the temporary `runtimeInfo` wrapper defined in https://github.com/kubernetes-sigs/kueue/blob/efda8192893ade0cda832c5e88e34f4585a63b9d/pkg/controller/jobs/trainjob/trainjob_controller.go#L189-L194 once we upgrade the Trainer dependency version to v2.1.

**Why is this needed**:

We introduced the function in https://github.com/kubernetes-sigs/kueue/pull/7132 so that we can bypass the thread-safe problems: https://github.com/kubeflow/trainer/issues/2873

However, we resolved the problem in https://github.com/kubeflow/trainer/pull/2877, then it will be shipped as part of the next Trainer v2.1

## Timeline

- 2025-10-31T12:03:36Z · @tenzen-y labels: added `kind/cleanup`

### 2025-10-31T12:04:16Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7482#issuecomment-3472784029)

cc @mszadkow @mimowo @kaisoz

### 2025-10-31T12:12:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7482#issuecomment-3472812800)

Awesome!

### 2025-11-10T13:23:09Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7482#issuecomment-3511628151)

/assign

- 2025-11-10T13:23:11Z · @k8s-ci-robot assigned @mszadkow
- 2025-11-12T09:28:28Z · @mszadkow referenced in PR [#7607](https://github.com/kubernetes-sigs/kueue/pull/7607)
- 2025-11-12T10:32:59Z · @k8s-ci-robot closed this (completed)
