---
kind: issue
number: 7382
title: "[flaky e2e test 0.14] MultiKueue [AfterEach] when Creating a multikueue admission check Should run a kubeflow PyTorchJob on worker if admitted"
url: "https://github.com/kubernetes-sigs/kueue/issues/7382"
state: closed
state_reason: completed
author: pajakd
author_association: MEMBER
created: 2025-10-24T09:44:19Z
updated: 2025-10-24T10:47:37Z
closed: 2025-10-24T10:47:37Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["pajakd"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [7381]
reactions: 0
comments: 0
---

# Issue #7382: [flaky e2e test 0.14] MultiKueue [AfterEach] when Creating a multikueue admission check Should run a kubeflow PyTorchJob on worker if admitted

## Description

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7379/pull-kueue-test-e2e-multikueue-release-0-14/1981647678282403840

**What happened**:
error 

**What you expected to happen**:
no error

**How to reproduce it (as minimally and precisely as possible)**:

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-10-24T09:44:20Z · @pajakd labels: added `kind/bug`
- 2025-10-24T09:45:05Z · @pajakd referenced in PR [#7379](https://github.com/kubernetes-sigs/kueue/pull/7379)
- 2025-10-24T09:47:44Z · @mimowo referenced in PR [#7381](https://github.com/kubernetes-sigs/kueue/pull/7381)
- 2025-10-24T09:47:56Z · @mimowo referenced in issue [#7326](https://github.com/kubernetes-sigs/kueue/issues/7326)
- 2025-10-24T10:47:37Z · @k8s-ci-robot closed this (completed)
