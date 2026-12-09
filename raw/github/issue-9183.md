---
kind: issue
number: 9183
title: "Bump python from 3.12-slim to 3.14-slim in /hack/testing/ray"
url: "https://github.com/kubernetes-sigs/kueue/issues/9183"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-12T17:10:23Z
updated: 2026-06-08T15:44:05Z
closed: 2026-06-08T15:44:05Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["mimowo", "skools-here", "vladikkuzn"]
mentioned: ["mbobrovskyi", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [11978]
reactions: 0
comments: 8
---

# Issue #9183: Bump python from 3.12-slim to 3.14-slim in /hack/testing/ray

## Description

**What would you like to be cleaned**:

To unblock upgrade by dependabot: https://github.com/kubernetes-sigs/kueue/pull/9148

**Why is this needed**:

To enable future upgrades by dependabot

## Timeline

- 2026-02-12T17:10:25Z · @mimowo labels: added `kind/cleanup`
- 2026-02-12T17:11:05Z · @mimowo referenced in PR [#9148](https://github.com/kubernetes-sigs/kueue/pull/9148)
- 2026-02-16T17:43:52Z · @k8s-ci-robot assigned @skools-here

### 2026-02-16T17:47:02Z · @skools-here commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9183#issuecomment-3909770747)

/unassign

- 2026-02-16T17:47:04Z · @k8s-ci-robot unassigned @skools-here

### 2026-02-20T14:23:59Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9183#issuecomment-3935165514)

/assign

- 2026-02-20T14:24:01Z · @k8s-ci-robot assigned @vladikkuzn

### 2026-03-03T05:12:07Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9183#issuecomment-3988704203)

There's still no support in https://github.com/ray-project/ray

### 2026-03-03T05:17:05Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9183#issuecomment-3988716926)

There is no support for what? Is it maybe already present on the main btanch, and we are waiting for release? 

If there is some library the kuberay needs to buno then please open an issue in KubeRay and work with the maintainers of the project. cc @vladikkuzn @mbobrovskyi

### 2026-03-03T05:51:28Z · @vladikkuzn commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9183#issuecomment-3988815338)

Python lib ray (which is built upon) currently supports all versions up to python 3.13, we must wait until they release it [here](https://pypi.org/project/ray/#files) for cPython314 interpreter. Kuberay already supports latest version of ray though, so I think we can bump to 3.13-slim

### 2026-03-03T05:53:51Z · @vladikkuzn commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9183#issuecomment-3988822263)

Here's the issue: https://github.com/ray-project/ray/issues/56434
They are actively working on it

- 2026-05-15T08:16:20Z · @vladikkuzn referenced in PR [#11216](https://github.com/kubernetes-sigs/kueue/pull/11216)
- 2026-06-01T06:49:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9183#issuecomment-4590204565)
- 2026-06-01T06:49:49Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-06-05T21:27:12Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9183#issuecomment-4635653796)

/remove-lifecycle stale

- 2026-06-05T21:27:13Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-06-08T08:37:49Z · @vladikkuzn referenced in PR [#11978](https://github.com/kubernetes-sigs/kueue/pull/11978)
- 2026-06-08T15:44:05Z · @k8s-ci-robot closed this (completed)
