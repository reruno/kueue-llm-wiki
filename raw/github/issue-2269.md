---
kind: issue
number: 2269
title: "Kueue might lose fields when admitting jobs"
url: "https://github.com/kubernetes-sigs/kueue/issues/2269"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-05-23T15:41:14Z
updated: 2024-07-11T20:30:37Z
closed: 2024-07-11T20:30:37Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["alculquicondor", "mbobrovskyi", "mimowo", "PBundyra", "tenzen-y"]
mentioned: ["mbobrovskyi", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2501, 2553]
reactions: 2
comments: 10
---

# Issue #2269: Kueue might lose fields when admitting jobs

## Description

**What happened**:

Whenever Kueue APIs are a version behind the latest version for a particular job type, there is the risk of dropping fields, because of the use of `Update`.

We should be using `Patch` instead.

**What you expected to happen**:

Kueue to be resilient to upgrades of Job CRDs.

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

- 2024-05-23T15:41:14Z · @alculquicondor labels: added `kind/bug`

### 2024-05-23T15:41:22Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2269#issuecomment-2127452578)

/assign @PBundyra

- 2024-05-23T15:41:24Z · @k8s-ci-robot assigned @PBundyra

### 2024-05-23T17:13:08Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2269#issuecomment-2127671065)

As a hotfix for jobset integration, we need to bump the version of jobset in the release-0.6 branch.

We might have to do it manually https://github.com/kubernetes-sigs/kueue/pull/1984

- 2024-05-23T17:44:54Z · @alculquicondor referenced in PR [#2271](https://github.com/kubernetes-sigs/kueue/pull/2271)

### 2024-05-24T18:25:48Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2269#issuecomment-2130129465)

intersting. Which job types did you observe this issue?

### 2024-05-24T18:42:00Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2269#issuecomment-2130153330)

jobset

### 2024-05-24T18:47:43Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2269#issuecomment-2130160361)

I see. It's only JobSet. Thanks.

### 2024-05-24T18:50:42Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2269#issuecomment-2130166045)

It could be anything, but jobset is the only API that is changing quite fast.

### 2024-05-24T18:54:41Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2269#issuecomment-2130173509)

> It could be anything, but jobset is the only API that is changing quite fast.

That makes sense.

### 2024-06-25T14:17:52Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2269#issuecomment-2189091700)

/assign @mbobrovskyi 
/unassign @PBundyra

- 2024-06-25T14:17:54Z · @k8s-ci-robot unassigned @PBundyra
- 2024-06-25T14:17:55Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-06-28T15:26:38Z · @mbobrovskyi referenced in PR [#2501](https://github.com/kubernetes-sigs/kueue/pull/2501)
- 2024-07-08T08:28:29Z · @k8s-ci-robot closed this (completed)

### 2024-07-09T15:08:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2269#issuecomment-2217979517)

/reopen
Let's keep it open to keep track of the outstanding work in https://github.com/kubernetes-sigs/kueue/pull/2553 which is not just cleanup but also semantic change from non-strict to strict patches.

- 2024-07-09T15:09:01Z · @k8s-ci-robot reopened this
- 2024-07-09T15:09:02Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2269#issuecomment-2217979655)
- 2024-07-09T15:22:21Z · @mbobrovskyi referenced in PR [#2553](https://github.com/kubernetes-sigs/kueue/pull/2553)
- 2024-07-09T20:24:01Z · @alculquicondor referenced in PR [#2565](https://github.com/kubernetes-sigs/kueue/pull/2565)
- 2024-07-11T20:30:37Z · @k8s-ci-robot closed this (completed)
