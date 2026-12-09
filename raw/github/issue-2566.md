---
kind: issue
number: 2566
title: "JobReconciler does not retry to reset start time and restore info after error on stop job."
url: "https://github.com/kubernetes-sigs/kueue/issues/2566"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-07-09T16:43:40Z
updated: 2024-07-10T19:11:24Z
closed: 2024-07-10T19:11:24Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi"]
mentioned: ["alculquicondor", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2567]
reactions: 0
comments: 2
---

# Issue #2566: JobReconciler does not retry to reset start time and restore info after error on stop job.

## Description

**What happened**:
`JobReconciler` does not retry to reset start time and restore info after error on stop job. This happening if the job was successfully suspended but on reset start time https://github.com/kubernetes-sigs/kueue/blob/dc73a33849ce6b76093eca1aade29cfe390d63a5/pkg/controller/jobs/job/job_controller.go#L179 or restore info https://github.com/kubernetes-sigs/kueue/blob/dc73a33849ce6b76093eca1aade29cfe390d63a5/pkg/controller/jobs/job/job_controller.go#L187 an error occurs. 

On this case re-try will not be attempted because `JobReconciler` skipping all not suspended jobs https://github.com/kubernetes-sigs/kueue/blob/dc73a33849ce6b76093eca1aade29cfe390d63a5/pkg/controller/jobframework/reconciler.go#L600.

**What you expected to happen**:
Retry to reset start time and restore info after error on stop job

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

- 2024-07-09T16:43:40Z · @mbobrovskyi labels: added `kind/bug`

### 2024-07-09T16:44:23Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2566#issuecomment-2218201253)

/cc @alculquicondor @mimowo

- 2024-07-09T16:44:54Z · @mbobrovskyi referenced in PR [#2553](https://github.com/kubernetes-sigs/kueue/pull/2553)

### 2024-07-09T16:45:29Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2566#issuecomment-2218205032)

/assign

- 2024-07-09T16:45:30Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-07-09T19:56:41Z · @mbobrovskyi referenced in PR [#2567](https://github.com/kubernetes-sigs/kueue/pull/2567)
- 2024-07-10T19:11:24Z · @k8s-ci-robot closed this (completed)
