---
kind: issue
number: 4663
title: "Add a \"functional\" test case for the scenario in scheduler_test for issue #2391"
url: "https://github.com/kubernetes-sigs/kueue/issues/4663"
state: closed
state_reason: not_planned
author: mimowo
author_association: MEMBER
created: 2025-03-18T07:56:00Z
updated: 2026-05-21T14:10:47Z
closed: 2026-05-21T14:10:46Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: ["Horiodino"]
participants: ["gabesaba", "Horiodino", "mimowo", "PBundyra", "tenzen-y"]
mentioned: ["gabesaba", "pbundyra", "xiongzubiao"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 18
---

# Issue #4663: Add a "functional" test case for the scenario in scheduler_test for issue #2391

## Description

**What would you like to be cleaned**:

I would like to have a functional test in scheduler_test.go which demonstrates the fix implemented in https://github.com/kubernetes-sigs/kueue/pull/2407 works. 

**Why is this needed**:

Currently, we have tests which only assert the internal state of TriedFlavorIdx added as part of https://github.com/kubernetes-sigs/kueue/pull/2407.

However, we should test for user-observable behavior to allow refactoring of the current solution.

One refactoring is proposed in https://github.com/kubernetes-sigs/kueue/pull/4662, but we may get future requests too. Without the functional test we will be uncertain about the refactorings.

## Timeline

- 2025-03-18T07:56:00Z · @mimowo labels: added `kind/cleanup`
- 2025-03-18T07:56:28Z · @mimowo referenced in PR [#4662](https://github.com/kubernetes-sigs/kueue/pull/4662)

### 2025-03-18T07:56:50Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4663#issuecomment-2732008497)

cc @xiongzubiao @PBundyra @gabesaba

### 2025-03-18T07:59:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4663#issuecomment-2732014412)

Did you see any other lack of functional scheduler tests?

### 2025-03-18T08:19:31Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4663#issuecomment-2732071691)

There are probably some gaps, but I don't have any on the top of my head. 

I would prefer to focus the issue on this specific one, as motivated by the proposed fix and refactoring.

### 2025-03-18T08:25:41Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4663#issuecomment-2732090290)

> I would prefer to focus the issue on this specific one, as motivated by the proposed fix and refactoring.

SGTM

### 2025-03-18T09:56:01Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4663#issuecomment-2732422251)

/retitle Add a "functional" test case for the scenario in scheduler_test for issue #2391

- 2025-03-18T09:56:03Z · @k8s-ci-robot changed the title from "Add a \"funtional\" test case for the scenario in scheduler_test for issue #2391"
- 2025-03-19T16:57:19Z · @xiongzubiao referenced in issue [#4597](https://github.com/kubernetes-sigs/kueue/issues/4597)

### 2025-03-20T06:23:39Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4663#issuecomment-2739336199)

@xiongzubiao If you want to take this one, you can comment with `/assign`.

### 2025-03-22T16:45:38Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4663#issuecomment-2745350977)

/assign

- 2025-03-22T16:45:40Z · @k8s-ci-robot assigned @Horiodino

### 2025-03-22T16:46:37Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4663#issuecomment-2745352129)

`/assign` if no one is working on this. Writing test cases is a great way to understand the internals of the code.

- 2025-03-25T16:38:14Z · @Horiodino referenced in PR [#4789](https://github.com/kubernetes-sigs/kueue/pull/4789)
- 2025-06-24T20:07:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4663#issuecomment-3001723178)
- 2025-06-24T20:07:58Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-25T05:54:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4663#issuecomment-3003430101)

/remove-lifecycle stale

- 2025-06-25T05:55:00Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-09-23T06:36:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4663#issuecomment-3322619374)
- 2025-09-23T06:36:56Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-23T06:48:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4663#issuecomment-3322643827)

/remove-lifecycle stale

- 2025-09-23T06:48:33Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-12-22T07:43:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4663#issuecomment-3680870093)
- 2025-12-22T07:43:09Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-12-22T12:33:46Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4663#issuecomment-3681925218)

/remove-lifecycle stale

- 2025-12-22T12:33:48Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-03-22T13:28:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4663#issuecomment-4106261361)
- 2026-03-22T13:28:23Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-21T14:05:37Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4663#issuecomment-4289165626)
- 2026-04-21T14:05:39Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-05-21T14:10:40Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4663#issuecomment-4509093824)
- 2026-05-21T14:10:46Z · @k8s-ci-robot closed this (not_planned)
- 2026-05-21T14:10:47Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4663#issuecomment-4509094857)
