---
kind: issue
number: 2056
title: "Ungating pods should use patch/apply instead of update"
url: "https://github.com/kubernetes-sigs/kueue/issues/2056"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-04-24T15:28:33Z
updated: 2024-04-26T16:55:58Z
closed: 2024-04-26T16:55:58Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["alculquicondor", "mbobrovskyi", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2074]
reactions: 1
comments: 4
---

# Issue #2056: Ungating pods should use patch/apply instead of update

## Description

**What happened**:

When there are new fields in the Pod API, and Kueue is using an old k8s library versions, it is possible for it to drop fields that it doesn't know about when using update.

The simple solution is to use patch or server-side-apply instead.

**What you expected to happen**:

The pod integration to be resilient to k8s upgrades.

**How to reproduce it (as minimally and precisely as possible)**:

- Use k8s 1.30, kueue v0.6.x
- Enable pod integration
- Create a pod using annotation `container.apparmor.security.beta.kubernetes.io/main`

**Anything else we need to know?**:

Found in #2029

**Environment**:
- Kubernetes version (use `kubectl version`): 1.30
- Kueue version (use `git describe --tags --dirty --always`): 0.6
- Cloud provider or hardware configuration: any
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-04-24T15:28:33Z · @alculquicondor labels: added `kind/bug`
- 2024-04-24T15:29:21Z · @alculquicondor referenced in issue [#2029](https://github.com/kubernetes-sigs/kueue/issues/2029)

### 2024-04-24T16:27:34Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2056#issuecomment-2075370389)

One example of patching
https://github.com/kubernetes-sigs/kueue/commit/dddbf3db029beeee63a7417b294b2393fa5f7e5c

### 2024-04-24T16:27:55Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2056#issuecomment-2075371018)

/assign @trasc

- 2024-04-24T16:27:57Z · @k8s-ci-robot assigned @trasc

### 2024-04-25T11:38:38Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2056#issuecomment-2076980366)

/assign

- 2024-04-25T11:38:40Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-04-25T14:55:55Z · @trasc unassigned @trasc

### 2024-04-25T15:14:31Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2056#issuecomment-2077537252)

/unassign trasc

- 2024-04-26T08:51:21Z · @mbobrovskyi referenced in PR [#2074](https://github.com/kubernetes-sigs/kueue/pull/2074)
- 2024-04-26T16:55:58Z · @k8s-ci-robot closed this (completed)
