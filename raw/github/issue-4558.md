---
kind: issue
number: 4558
title: "Enable e2e testing  in a user opt-in namespace"
url: "https://github.com/kubernetes-sigs/kueue/issues/4558"
state: closed
state_reason: completed
author: sohankunkerkar
author_association: MEMBER
created: 2025-03-11T14:31:01Z
updated: 2025-06-20T14:10:53Z
closed: 2025-06-20T14:10:53Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["mimowo", "sohankunkerkar"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [5647]
reactions: 0
comments: 4
---

# Issue #4558: Enable e2e testing  in a user opt-in namespace

## Description

**What would you like to be cleaned**:

Currently, Kueue’s e2e tests are hardcoded to run in the `kueue-system` namespace, limiting flexibility for users/downstream contributors, who may want to test in other namespaces. There should be a mechanism to allow e2e tests to run in any namespace by providing a configuration option to specify a namespace.

**Why is this needed**:

This change would enhance usability and adaptability of the e2e testing in the downstream forks.

## Timeline

- 2025-03-11T14:31:01Z · @sohankunkerkar labels: added `kind/cleanup`

### 2025-03-11T14:31:29Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4558#issuecomment-2714541873)

/assign sohankunkerkar

- 2025-03-11T14:31:31Z · @k8s-ci-robot assigned @sohankunkerkar

### 2025-03-11T14:37:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4558#issuecomment-2714566842)

+1, you can also consider using the customconfigs suite for that, if the main one is problematic.

- 2025-06-09T14:50:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4558#issuecomment-2956029733)
- 2025-06-09T14:50:19Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-09T16:14:04Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4558#issuecomment-2956258205)

/remove-lifecycle stale

- 2025-06-09T16:14:07Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-06-14T00:35:27Z · @sohankunkerkar referenced in PR [#5647](https://github.com/kubernetes-sigs/kueue/pull/5647)
- 2025-06-20T14:10:54Z · @k8s-ci-robot closed this (completed)
