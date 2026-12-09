---
kind: issue
number: 5544
title: "Configure ResourceTransformations via Singleton CRD"
url: "https://github.com/kubernetes-sigs/kueue/issues/5544"
state: closed
state_reason: completed
author: "dgrove-oss"
author_association: MEMBER
created: 2025-06-06T15:49:55Z
updated: 2025-09-08T16:38:25Z
closed: 2025-09-08T16:38:24Z
labels: ["kind/feature", "lifecycle/stale"]
milestone: null
assignees: []
participants: ["dgrove-oss", "mimowo", "tenzen-y"]
mentioned: ["dgrove-oss", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 2
comments: 7
---

# Issue #5544: Configure ResourceTransformations via Singleton CRD

## Description

We didn't think of the "singleton" CRD, when designing the ResourceTransformation API, but looking at this back, it would also be a good fit there, as we now require Kueue restart. cc @dgrove-oss

_Originally posted by @mimowo in https://github.com/kubernetes-sigs/kueue/pull/5149#discussion_r2132389836_

## Timeline

### 2025-06-06T15:51:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5544#issuecomment-2949714812)

cc @tenzen-y

### 2025-06-06T19:52:11Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5544#issuecomment-2950618842)

I want to know the use cases and situations where we want to change the parameters dynamically.

### 2025-06-06T19:52:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5544#issuecomment-2950620078)

/kind feature

- 2025-06-06T19:52:22Z · @k8s-ci-robot labels: added `kind/feature`

### 2025-06-10T16:01:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5544#issuecomment-2959827448)

> I want to know the use cases and situations where we want to change the parameters dynamically.

For example you didn't have ResourceTransformations set, and you would like to set it. 

Currently we require restart of Kueue, which many admins don't like as it brings risk. If all goes smoothly, then it is just seconds, but an admin makes a mistake in the configuration, then the downtime can be longer during debugging.

I also got similar request regarding the WaitForPodsReady, where admins don't like to need to restart Kueue to configure it.

- 2025-09-08T16:30:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5544#issuecomment-3267082044)
- 2025-09-08T16:30:54Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-08T16:38:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5544#issuecomment-3267105674)

/close
There is no point to refactor just for this feature I think. 

Let's track the discussion here about the possibility of refactoring: https://github.com/kubernetes-sigs/kueue/issues/5646

- 2025-09-08T16:38:24Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5544#issuecomment-3267106211)
- 2025-09-08T16:38:24Z · @k8s-ci-robot closed this (completed)
