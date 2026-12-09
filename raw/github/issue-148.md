---
kind: issue
number: 148
title: "Pending workloads not updated in ClusterQueue status at creation"
url: "https://github.com/kubernetes-sigs/kueue/issues/148"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-03-24T15:43:19Z
updated: 2022-03-25T19:16:01Z
closed: 2022-03-25T19:16:01Z
labels: ["kind/bug"]
milestone: null
assignees: ["alculquicondor"]
participants: ["alculquicondor"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [153]
reactions: 0
comments: 1
---

# Issue #148: Pending workloads not updated in ClusterQueue status at creation

## Description

**What happened**:

When workloads are created, we are not updating the corresponding CQ status.

**What you expected to happen**:

The status to be up to date

**How to reproduce it (as minimally and precisely as possible)**:

Repro: https://github.com/alculquicondor/kueue/commit/1ae8618cb687956bcc6fc361ea839490164faa29

**Anything else we need to know?**:

This is because we are only queueing the clusterqueue for admitted workloads in assignedWorkloadHandler https://github.com/kubernetes-sigs/kueue/blob/27b05145f94ac528ff92790efc70d62d8c9feafc/pkg/controller/core/clusterqueue_controller.go#L145

**Environment**:
- Kueue version (use `git describe --tags --dirty --always`): main

## Timeline

- 2022-03-24T15:43:19Z · @alculquicondor labels: added `kind/bug`
- 2022-03-24T15:44:04Z · @alculquicondor referenced in PR [#125](https://github.com/kubernetes-sigs/kueue/pull/125)

### 2022-03-24T21:07:47Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/148#issuecomment-1078307024)

/assign

- 2022-03-24T21:07:48Z · @k8s-ci-robot assigned @alculquicondor
- 2022-03-25T18:04:21Z · @alculquicondor referenced in PR [#153](https://github.com/kubernetes-sigs/kueue/pull/153)
- 2022-03-25T19:16:01Z · @k8s-ci-robot closed this (completed)
