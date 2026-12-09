---
kind: issue
number: 2068
title: "Support for sidecar containers"
url: "https://github.com/kubernetes-sigs/kueue/issues/2068"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-04-25T17:15:39Z
updated: 2024-05-07T15:11:51Z
closed: 2024-05-07T15:11:50Z
labels: ["kind/bug"]
milestone: null
assignees: ["IrvingMg", "trasc"]
participants: ["alculquicondor", "IrvingMg", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2099]
reactions: 0
comments: 3
---

# Issue #2068: Support for sidecar containers

## Description

**What happened**:

We are currently treating sidecar containers as regular initContainers. However, sidecar containers continue running until the pod completes https://kubernetes.io/docs/concepts/workloads/pods/sidecar-containers/

Note that this feature is beta since kubernetes v1.29

**What you expected to happen**:

To account for the usage of sidecar containers.

**Anything else we need to know?**:

The function should look similar to this: https://github.com/kubernetes/kubernetes/blob/ae02f87bb47cd3e10e702ffe19225ff2dba73578/pkg/api/v1/resource/helpers.go#L50

However, we should not directly use that function, as it doesn't have stability guarantees and the kubernetes module might have non-trivial dependencies.

We could, in parallel, start a different effort to move this function to some other place more reusable, like https://github.com/kubernetes/kubernetes/tree/master/staging/src/k8s.io/component-helpers/scheduling

**Environment**:
- Kubernetes version (use `kubectl version`): v.129
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-04-25T17:15:39Z · @alculquicondor labels: added `kind/bug`

### 2024-04-25T17:15:56Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2068#issuecomment-2077780680)

/assign @trasc

- 2024-04-25T17:15:58Z · @k8s-ci-robot assigned @trasc

### 2024-04-25T17:26:10Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2068#issuecomment-2077796560)

I opened the issue upstream https://github.com/kubernetes/kubernetes/issues/124537

### 2024-04-26T11:52:06Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2068#issuecomment-2079236630)

/assign

- 2024-04-26T11:52:07Z · @k8s-ci-robot assigned @IrvingMg
- 2024-04-29T14:42:24Z · @IrvingMg referenced in PR [#2099](https://github.com/kubernetes-sigs/kueue/pull/2099)
- 2024-05-07T15:11:51Z · @k8s-ci-robot closed this (completed)
