---
kind: issue
number: 2341
title: "Support MultiKueue for Plain Pod Integration"
url: "https://github.com/kubernetes-sigs/kueue/issues/2341"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-06-03T04:59:49Z
updated: 2025-02-19T12:10:28Z
closed: 2025-02-19T12:10:28Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["Bobbins228", "mimowo", "rochaporto", "tenzen-y"]
mentioned: ["bobbins228", "mimowo", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4292]
reactions: 1
comments: 11
---

# Issue #2341: Support MultiKueue for Plain Pod Integration

## Description

**What would you like to be added**:
I'd like to support the MultiKueue for the plain pod the same as the Job and JobSet.

**Why is this needed**:
In general multi tenant clusters not for ML/HPC, we deploy applications (~=Deplyment/Knative Service) and jobs such for DB batch processing into mixed multiple clusters. In such clusters, I'd like to manage quotas in all workloads by the Kueue.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-06-03T04:59:49Z · @tenzen-y labels: added `kind/feature`

### 2024-06-03T11:42:39Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2341#issuecomment-2144981560)

There was also some interest and initial discussion on [wg-batch Slack](https://kubernetes.slack.com/archives/C032ZE66A2X/p1716561964644989)

### 2024-06-03T14:40:47Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2341#issuecomment-2145380182)

> There was also some interest and initial discussion on [wg-batch Slack](https://kubernetes.slack.com/archives/C032ZE66A2X/p1716561964644989)

Thank you for pointing this out! Let me check it.

- 2024-09-01T15:26:28Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2341#issuecomment-2323394434)
- 2024-09-01T15:26:30Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-09-02T18:59:52Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2341#issuecomment-2325209369)

/remove-lifecycle stale

- 2024-09-02T18:59:54Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-11-13T14:28:13Z · @rochaporto commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2341#issuecomment-2473779773)

Adding our interest in this as well.

Two examples:
* We're integrating ContainerSSH with Kueue/MultiKueue (https://github.com/ContainerSSH/ContainerSSH) to offer an ssh service on top of kubernetes. It relies on plain Pods.
* The GitLab CI Kubernetes executor also uses Pods for the execution (https://docs.gitlab.com/runner/executors/kubernetes/)

It could be they can be changed to rely on Jobs as well - but if Pod support is added they would work out of the box.

- 2025-02-11T14:58:08Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2341#issuecomment-2651071218)
- 2025-02-11T14:58:10Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-02-11T15:43:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2341#issuecomment-2651210596)

/remove-lifecycle stale

- 2025-02-11T15:43:55Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-02-11T15:44:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2341#issuecomment-2651213100)

Actually the baseline support is already done in 0.11 by https://github.com/kubernetes-sigs/kueue/pull/4034

- 2025-02-12T15:10:31Z · @mimowo referenced in issue [#4249](https://github.com/kubernetes-sigs/kueue/issues/4249)

### 2025-02-13T08:51:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2341#issuecomment-2655909226)

Before we close the issue, I would like to add some documentation in https://kueue.sigs.k8s.io/docs/tasks/run/multikueue/. Also, showing how to use it in the context of Deployments. 
cc @Bobbins228 @mszadkow are you up to?

### 2025-02-13T09:20:33Z · @Bobbins228 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2341#issuecomment-2655989451)

Sure thing @mimowo I can get working on it tomorrow 👍

### 2025-02-13T09:21:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2341#issuecomment-2655992697)

> Sure thing [@mimowo](https://github.com/mimowo) I can get working on it tomorrow 👍

Thank you!

- 2025-02-17T16:28:16Z · @Bobbins228 referenced in PR [#4292](https://github.com/kubernetes-sigs/kueue/pull/4292)
- 2025-02-19T12:10:28Z · @k8s-ci-robot closed this (completed)
