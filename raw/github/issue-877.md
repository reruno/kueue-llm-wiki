---
kind: issue
number: 877
title: "Not allowed create job if integration is disabled"
url: "https://github.com/kubernetes-sigs/kueue/issues/877"
state: closed
state_reason: completed
author: stuton
author_association: CONTRIBUTOR
created: 2023-06-19T15:43:35Z
updated: 2023-06-23T16:37:26Z
closed: 2023-06-23T16:37:26Z
labels: ["kind/bug"]
milestone: null
assignees: ["stuton"]
participants: ["stuton"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [883]
reactions: 0
comments: 1
---

# Issue #877: Not allowed create job if integration is disabled

## Description

**What happened**:
When we apply any job from an integration (JobSet, MPIJob, etc) with a local queue specified in the metadata.labels section and this integration is disabled in the queue controller configuration, we can see the uncontrolled behavior of creating / deleting jobs.

**What you expected to happen**:
When applying a job with ```kueue.x-k8s.io/queue-name``` label, get an error saying that integration is not enabled

**How to reproduce it (as minimally and precisely as possible)**:

1. Deploy Kueue controller manager with default configuration
2. Deploy Jobset controller manager
3. Create local queue
4. Apply one of JobSet examples with defined ```kueue.x-k8s.io/queue-name``` label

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

- 2023-06-19T15:43:35Z · @stuton labels: added `kind/bug`

### 2023-06-19T15:43:46Z · @stuton commented · [link](https://github.com/kubernetes-sigs/kueue/issues/877#issuecomment-1597404681)

/assign

- 2023-06-19T15:43:47Z · @k8s-ci-robot assigned @stuton
- 2023-06-21T12:26:35Z · @stuton referenced in PR [#883](https://github.com/kubernetes-sigs/kueue/pull/883)
- 2023-06-23T16:37:26Z · @k8s-ci-robot closed this (completed)
- 2023-10-25T14:41:29Z · @stuton referenced in kubernetes/org issue [#4543](https://github.com/kubernetes/org/issues/4543)
