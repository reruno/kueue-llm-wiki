---
kind: issue
number: 1470
title: "Add dependencies/sbom section to SECURITY-INSIGHTS.yml"
url: "https://github.com/kubernetes-sigs/kueue/issues/1470"
state: closed
state_reason: completed
author: psschwei
author_association: MEMBER
created: 2023-12-15T21:11:14Z
updated: 2024-06-21T18:54:56Z
closed: 2024-06-21T18:54:56Z
labels: ["good first issue", "help wanted", "kind/cleanup", "sig/release"]
milestone: null
assignees: ["mwysokin"]
participants: ["mwysokin", "psschwei", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2443]
reactions: 0
comments: 11
---

# Issue #1470: Add dependencies/sbom section to SECURITY-INSIGHTS.yml

## Description

`#SecuritySlam`

**What would you like to be cleaned**:

When the SECURITY-INSIGHTS.yml file was initially created in #1469, the dependencies/sbom section was omitted, as the project was not creating sboms at that time. Once sboms are being created, the SECURITY-INSIGHTS.yml file should be updated to include this section.

**Why is this needed**:

Adding this section will improve the project's score on the CLOMonitor site.

## Timeline

- 2023-12-15T21:11:14Z · @psschwei labels: added `kind/cleanup`

### 2023-12-15T21:14:50Z · @psschwei commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1470#issuecomment-1858497429)

/sig release

- 2023-12-15T21:14:52Z · @k8s-ci-robot labels: added `sig/release`

### 2023-12-15T22:50:01Z · @psschwei commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1470#issuecomment-1858580754)

xref #1467

- 2024-03-14T23:07:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1470#issuecomment-1998623398)
- 2024-03-14T23:07:53Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-03-15T02:39:01Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1470#issuecomment-1998839732)

/remove-lifecycle stale

- 2024-03-15T02:39:03Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-06-13T03:17:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1470#issuecomment-2164281281)
- 2024-06-13T03:17:55Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-06-13T16:50:33Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1470#issuecomment-2166230515)

/remove-lifecycle stale
/help

see also: https://github.com/ossf/security-insights-spec/blob/main/specification.md#dependencies

- 2024-06-13T16:50:35Z · @k8s-ci-robot (bot): @tenzen-y: This request has been marked as needing help from a contributor. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there a… · [link](https://github.com/kubernetes-sigs/kueue/issues/1470#issuecomment-2166230722)
- 2024-06-13T16:50:35Z · @k8s-ci-robot labels: added `help wanted`, `good first issue`; removed `lifecycle/stale`

### 2024-06-13T16:50:55Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1470#issuecomment-2166232052)

/good-first-issue

- 2024-06-13T16:50:58Z · @k8s-ci-robot (bot): @tenzen-y: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any… · [link](https://github.com/kubernetes-sigs/kueue/issues/1470#issuecomment-2166232217)
- 2024-06-19T10:40:56Z · @mwysokin referenced in PR [#2443](https://github.com/kubernetes-sigs/kueue/pull/2443)

### 2024-06-19T10:53:45Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1470#issuecomment-2178377246)

Hi Everyone!

Please excuse my ignorance as I'm completely new to the project and I might not understand fully the scope for this task 🙇 
Is there anything else that needs to be done other than #2443 since #1467 has been completed. The necessary artifact is present on the release page https://github.com/kubernetes-sigs/kueue/releases/tag/v0.7.0.

### 2024-06-21T15:31:50Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1470#issuecomment-2182975728)

/assign

- 2024-06-21T15:31:51Z · @k8s-ci-robot assigned @mwysokin
- 2024-06-21T18:54:56Z · @k8s-ci-robot closed this (completed)
