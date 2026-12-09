---
kind: issue
number: 7852
title: "Kueue-populator: re-use Kueue configuration to restrict the namespaces"
url: "https://github.com/kubernetes-sigs/kueue/issues/7852"
state: closed
state_reason: completed
author: "j-skiba"
author_association: MEMBER
created: 2025-11-24T14:18:50Z
updated: 2026-05-19T09:17:10Z
closed: 2026-05-19T09:17:10Z
labels: ["kind/feature", "priority/important-longterm"]
milestone: null
assignees: ["MatteoFari"]
participants: ["j-skiba", "MatteoFari", "mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [11218]
reactions: 0
comments: 6
---

# Issue #7852: Kueue-populator: re-use Kueue configuration to restrict the namespaces

## Description

**What would you like to be added**:

I would like the `kueue-populator` to use the configuration used by Kueue for `managedJobsNamespaceSelector` instead of defining its own. This would allow the populator to respect the same namespace restrictions as the main Kueue manager without requiring duplicate configuration.

**Why is this needed**:

- Consistency: Ensures that both kueue-populator and the main Kueue controller target the exact same set of namespaces.
- Simplicity

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Code changes to make populator read Kueue config
- [ ] Update `kueue-populator` helm chart values.yaml
- [ ] Docs update (if applicable)

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-11-24T14:18:51Z · @j-skiba labels: added `kind/feature`

### 2025-11-24T14:19:04Z · @j-skiba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7852#issuecomment-3571018196)

https://github.com/kubernetes-sigs/kueue/pull/7814#discussion_r2555792803

### 2025-12-19T09:57:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7852#issuecomment-3674369449)

/priority important-longterm

- 2025-12-19T09:57:36Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-03-19T10:46:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7852#issuecomment-4089250054)
- 2026-03-19T10:46:24Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-18T11:15:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7852#issuecomment-4273517907)
- 2026-04-18T11:15:55Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-04-20T08:06:18Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7852#issuecomment-4278886234)

/remove-lifecycle rotten

- 2026-04-20T08:06:20Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2026-05-14T08:04:33Z · @MatteoFari commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7852#issuecomment-4448860996)

/assign

- 2026-05-14T08:04:36Z · @k8s-ci-robot assigned @MatteoFari
- 2026-05-15T09:11:59Z · @MatteoFari referenced in PR [#11218](https://github.com/kubernetes-sigs/kueue/pull/11218)
- 2026-05-19T09:17:10Z · @k8s-ci-robot closed this (completed)
