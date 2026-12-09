---
kind: issue
number: 1440
title: "Add example for creating CronJob in Kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/1440"
state: closed
state_reason: completed
author: moficodes
author_association: MEMBER
created: 2023-12-11T22:55:15Z
updated: 2024-04-02T16:16:13Z
closed: 2024-04-02T16:16:13Z
labels: ["kind/feature"]
milestone: null
assignees: ["moficodes"]
participants: ["moficodes", "tenzen-y"]
mentioned: ["alizaidis"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1446]
reactions: 0
comments: 3
---

# Issue #1440: Add example for creating CronJob in Kueue

## Description

There is no example creating CronJob in Kueue

**What would you like to be added**:

An example of creating a CronJob controlled by Kueue

**Why is this needed**:

CronJob is a fundamental job type that should be covered by Kueue Docs.

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [X] Docs update

The artifacts should be linked in subsequent comments.

@alizaidis

## Timeline

- 2023-12-11T22:55:15Z · @moficodes labels: added `kind/feature`

### 2023-12-12T18:56:00Z · @moficodes commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1440#issuecomment-1852628985)

/assign

- 2023-12-12T18:56:02Z · @k8s-ci-robot assigned @moficodes
- 2023-12-12T19:41:10Z · @moficodes referenced in PR [#1446](https://github.com/kubernetes-sigs/kueue/pull/1446)
- 2024-03-11T19:24:12Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1440#issuecomment-1989256886)
- 2024-03-11T19:24:46Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-03-11T23:52:09Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1440#issuecomment-1989657764)

/remove-lifecycle stale

- 2024-03-11T23:52:10Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-04-02T16:16:13Z · @k8s-ci-robot closed this (completed)
