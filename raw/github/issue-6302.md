---
kind: issue
number: 6302
title: "Decouple cfg and options customization logic from main function"
url: "https://github.com/kubernetes-sigs/kueue/issues/6302"
state: closed
state_reason: not_planned
author: "tenzen-y"
author_association: MEMBER
created: 2025-07-30T17:42:16Z
updated: 2026-11-16T16:22:04Z
closed: 2026-11-16T16:22:03Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: ["Horiodino"]
participants: ["Horiodino", "tenzen-y"]
mentioned: ["mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 2
comments: 14
---

# Issue #6302: Decouple cfg and options customization logic from main function

## Description

**What would you like to be cleaned**:

I would like to decouple cfg and options customization logic from the following main function and move those to a dedicated package:

https://github.com/kubernetes-sigs/kueue/blob/c50b245b2099293d1f468bf7069a753b9b6ebd7f/cmd/kueue/main.go#L107

**Why is this needed**:

We have a lot of non-well-tested logic in the main function, which is not ideal software architecture.
So, we should refactor the main logic to verify the behavior well in unit tests.

## Timeline

- 2025-07-30T17:42:17Z · @tenzen-y labels: added `kind/cleanup`

### 2025-07-30T17:42:23Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6302#issuecomment-3137283626)

cc @mimowo

- 2025-07-30T17:42:36Z · @tenzen-y referenced in PR [#6300](https://github.com/kubernetes-sigs/kueue/pull/6300)

### 2025-08-13T13:43:51Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6302#issuecomment-3183991903)

/assign

- 2025-08-13T13:43:54Z · @k8s-ci-robot assigned @Horiodino
- 2025-08-15T08:27:43Z · @Horiodino referenced in PR [#6589](https://github.com/kubernetes-sigs/kueue/pull/6589)
- 2025-11-11T14:39:08Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6302#issuecomment-3517227415)
- 2025-11-11T14:39:10Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-12-11T15:34:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6302#issuecomment-3642494595)
- 2025-12-11T15:34:37Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-01-10T16:05:04Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/6302#issuecomment-3733101169)
- 2026-01-10T16:05:09Z · @k8s-ci-robot closed this (not_planned)
- 2026-01-10T16:05:10Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/6302#issuecomment-3733101761)

### 2026-01-11T09:26:54Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6302#issuecomment-3734296650)

/reopen
/remove-lifecycle rotten

- 2026-01-11T09:26:58Z · @k8s-ci-robot reopened this
- 2026-01-11T09:26:59Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6302#issuecomment-3734296784)
- 2026-01-11T09:27:00Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-04-11T09:43:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6302#issuecomment-4229208901)
- 2026-04-11T09:43:27Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-13T09:34:15Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6302#issuecomment-4235356621)

/remove-lifecycle stale

- 2026-04-13T09:34:17Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-07-12T09:39:31Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6302#issuecomment-4950714319)
- 2026-07-12T09:39:33Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-10-17T15:22:03Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6302#issuecomment-6235671066)
- 2026-10-17T15:22:05Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-11-16T16:21:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/6302#issuecomment-6922173753)
- 2026-11-16T16:22:03Z · @kubernetes-prow closed this (not_planned)
- 2026-11-16T16:22:04Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/6302#issuecomment-6922177266)
