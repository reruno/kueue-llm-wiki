---
kind: issue
number: 1471
title: "Add a dependency lifecycle policy"
url: "https://github.com/kubernetes-sigs/kueue/issues/1471"
state: closed
state_reason: completed
author: psschwei
author_association: MEMBER
created: 2023-12-15T21:23:08Z
updated: 2026-06-12T18:42:51Z
closed: 2026-06-12T18:42:51Z
labels: ["kind/feature", "help wanted", "sig/release"]
milestone: null
assignees: ["iasolanki"]
participants: ["iasolanki", "psschwei", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [11560]
reactions: 0
comments: 9
---

# Issue #1471: Add a dependency lifecycle policy

## Description

`#SecuritySlam`

**What would you like to be added**:

A dependency lifecycle policy doc

**Why is this needed**:

It is a component of the OSSF Security Insights spec (and shows up in CLOMonitor), so adding this doc would boost the project's score.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] dependency lifecycle policy doc
- [ ] updated SECURITY-INSIGHTS.yml file to include the [relevant section](https://github.com/ossf/security-insights-spec/blob/418f76807d79386262b67a871cfc9281db9c1436/examples/security-insights-sample.yml#L147-L156)

## Timeline

- 2023-12-15T21:23:08Z · @psschwei labels: added `kind/feature`

### 2023-12-15T21:25:24Z · @psschwei commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1471#issuecomment-1858508255)

/sig release

- 2023-12-15T21:25:26Z · @k8s-ci-robot labels: added `sig/release`
- 2024-03-14T22:07:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1471#issuecomment-1998561866)
- 2024-03-14T22:07:54Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-03-14T22:54:59Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1471#issuecomment-1998611964)

/remove-lifecycle stale

- 2024-03-14T22:55:01Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-06-12T23:13:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1471#issuecomment-2164043801)
- 2024-06-12T23:13:54Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-06-13T17:01:09Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1471#issuecomment-2166286043)

/remove-lifecycle stale

- 2024-06-13T17:01:11Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-09-11T17:40:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1471#issuecomment-2344302210)
- 2024-09-11T17:40:35Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-09-17T13:38:55Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1471#issuecomment-2355839839)

/remove-lifecycle stale
/help

- 2024-09-17T13:38:57Z · @k8s-ci-robot labels: added `help wanted`; removed `lifecycle/stale`
- 2024-09-17T13:38:58Z · @k8s-ci-robot (bot): @tenzen-y: This request has been marked as needing help from a contributor. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there a… · [link](https://github.com/kubernetes-sigs/kueue/issues/1471#issuecomment-2355840021)

### 2026-05-23T04:26:50Z · @iasolanki commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1471#issuecomment-4524151046)

/assign

- 2026-05-23T04:26:52Z · @k8s-ci-robot assigned @iasolanki
- 2026-05-23T04:50:18Z · @iasolanki referenced in PR [#11560](https://github.com/kubernetes-sigs/kueue/pull/11560)
- 2026-06-12T18:42:52Z · @k8s-ci-robot closed this (completed)
- 2026-06-12T19:00:29Z · @iasolanki referenced in PR [#12221](https://github.com/kubernetes-sigs/kueue/pull/12221)
- 2026-06-12T19:00:40Z · @iasolanki referenced in PR [#12222](https://github.com/kubernetes-sigs/kueue/pull/12222)
