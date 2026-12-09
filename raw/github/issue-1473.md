---
kind: issue
number: 1473
title: "Add in-scope/out-scope subsections to SECURITY-INSIGHTS.yml"
url: "https://github.com/kubernetes-sigs/kueue/issues/1473"
state: closed
state_reason: completed
author: psschwei
author_association: MEMBER
created: 2023-12-15T21:35:58Z
updated: 2026-07-20T06:54:12Z
closed: 2026-07-20T06:54:12Z
labels: ["help wanted", "kind/cleanup", "sig/release"]
milestone: null
assignees: []
participants: ["iacker", "psschwei", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [13069]
reactions: 0
comments: 8
---

# Issue #1473: Add in-scope/out-scope subsections to SECURITY-INSIGHTS.yml

## Description

`#SecuritySlam`

**What would you like to be cleaned**:

When the SECURITY-INSIGHTS.yml file was initially created in https://github.com/kubernetes-sigs/kueue/pull/1469, the in-scope / out-scope subsections of the vulnerability-reporting section were omitted, as it was not entirely clear which of the [OWASP Top 10](https://owasp.org/Top10/) were in/out of scope. Someone with more knowledge of the project should update the SECURITY-INSIGHTS.yml file to include this section.

**Why is this needed**:

Adding this section will improve the project's score on the CLOMonitor site.

/sig release

## Timeline

- 2023-12-15T21:35:58Z · @psschwei labels: added `kind/cleanup`
- 2023-12-15T21:36:01Z · @k8s-ci-robot labels: added `sig/release`
- 2024-03-14T22:07:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1473#issuecomment-1998561899)
- 2024-03-14T22:07:54Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-03-14T22:55:12Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1473#issuecomment-1998612156)

/remove-lifecycle stale

- 2024-03-14T22:55:14Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-06-12T23:13:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1473#issuecomment-2164043812)
- 2024-06-12T23:13:56Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-06-13T17:00:47Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1473#issuecomment-2166282737)

/remove-lifecycle stale

- 2024-06-13T17:00:49Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-09-11T17:40:32Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1473#issuecomment-2344302193)
- 2024-09-11T17:40:35Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-09-18T15:46:08Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1473#issuecomment-2358829365)

/remove-lifecycle stale
/help

- 2024-09-18T15:46:10Z · @k8s-ci-robot (bot): @tenzen-y: This request has been marked as needing help from a contributor. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there a… · [link](https://github.com/kubernetes-sigs/kueue/issues/1473#issuecomment-2358829438)
- 2024-09-18T15:46:10Z · @k8s-ci-robot labels: added `help wanted`; removed `lifecycle/stale`
- 2026-06-30T23:19:23Z · @iacker referenced in PR [#12669](https://github.com/kubernetes-sigs/kueue/pull/12669)

### 2026-06-30T23:31:39Z · @iacker commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1473#issuecomment-4848770580)

I've opened #12669 to add the `in-scope` and `out-of-scope` subsections to the `vulnerability-reporting` section, scoped to Kueue's controller-manager and webhooks, multi-tenant isolation across ClusterQueues/LocalQueues/Cohorts, the shipped RBAC/Helm defaults, and the optional KueueViz dashboard, with Kubernetes-core issues delegated to the upstream security process. Feedback on the exact reporting scope from a maintainer would be very welcome.

- 2026-07-15T10:49:00Z · @iacker referenced in PR [#13069](https://github.com/kubernetes-sigs/kueue/pull/13069)
- 2026-07-20T06:54:12Z · @kubernetes-prow closed this (completed)
