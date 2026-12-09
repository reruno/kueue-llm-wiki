---
kind: issue
number: 28
title: "Add support for budgets"
url: "https://github.com/kubernetes-sigs/kueue/issues/28"
state: open
author: "ahg-g"
author_association: MEMBER
created: 2022-02-18T17:51:32Z
updated: 2022-12-01T13:19:46Z
closed: null
labels: ["kind/feature", "priority/backlog", "lifecycle/frozen", "kind/grand-feature"]
milestone: null
assignees: []
participants: ["ahg-g", "alculquicondor"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #28: Add support for budgets

## Description

Currently ClusterQueue supports usage limits at a specific point in time. A common use case is for batch admins to set up budgets, meaning usage limits over periods of time; for example, x cores over over a period of one month.

## Timeline

- 2022-02-18T17:51:32Z · @ahg-g labels: added `priority/backlog`, `size/L`
- 2022-04-13T13:40:54Z · @ahg-g labels: added `kind/grand-feature`; removed `size/L`
- 2022-04-13T13:52:48Z · @ahg-g labels: added `kind/feature`; removed `kind/feature`
- 2022-04-13T13:53:06Z · @ahg-g labels: added `kind/feature`
- 2022-04-15T14:41:57Z · @ahg-g referenced in issue [#222](https://github.com/kubernetes-sigs/kueue/issues/222)
- 2022-08-02T19:51:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/28#issuecomment-1203150119)
- 2022-08-02T19:51:09Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2022-09-01T20:05:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - Afte… · [link](https://github.com/kubernetes-sigs/kueue/issues/28#issuecomment-1234724857)
- 2022-09-01T20:05:10Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2022-09-01T20:08:57Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/28#issuecomment-1234729146)

/remove-lifecycle rotten

- 2022-09-01T20:09:00Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2022-11-30T20:20:59Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/28#issuecomment-1332694086)
- 2022-11-30T20:21:01Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2022-12-01T13:19:45Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/28#issuecomment-1333761272)

/lifecycle frozen

- 2022-12-01T13:19:46Z · @k8s-ci-robot labels: added `lifecycle/frozen`; removed `lifecycle/stale`
- 2022-12-15T14:07:20Z · @denkensk referenced in PR [#438](https://github.com/kubernetes-sigs/kueue/pull/438)
- 2023-03-15T15:59:25Z · @alculquicondor referenced in issue [#636](https://github.com/kubernetes-sigs/kueue/issues/636)
- 2024-03-11T12:19:17Z · @tenzen-y referenced in PR [#1773](https://github.com/kubernetes-sigs/kueue/pull/1773)
- 2025-08-15T03:35:39Z · @kannon92 referenced in issue [#6587](https://github.com/kubernetes-sigs/kueue/issues/6587)
- 2026-11-19T15:39:55Z · @mimowo referenced in issue [#16885](https://github.com/kubernetes-sigs/kueue/issues/16885)
