---
kind: issue
number: 4681
title: "Support webhook reinvocationPolicy configuration in kueue helm chart"
url: "https://github.com/kubernetes-sigs/kueue/issues/4681"
state: closed
state_reason: completed
author: "yuvalaz99"
author_association: CONTRIBUTOR
created: 2025-03-19T09:49:22Z
updated: 2025-06-20T04:31:02Z
closed: 2025-06-20T04:31:01Z
labels: ["kind/feature", "lifecycle/stale"]
milestone: null
assignees: ["yuvalaz99"]
participants: ["mimowo", "tenzen-y", "yuvalaz99"]
mentioned: ["mbobrovskyi", "mszadkow", "mykysha"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 2
comments: 5
---

# Issue #4681: Support webhook reinvocationPolicy configuration in kueue helm chart

## Description

**What would you like to be added**:
An option in the Helm chart to configure the webhook with `reinvocationPolicy: IfNeeded`
Currently, Kueue does not configure `reinvocationPolicy` in the chart, so it defaults to `Never`.

**Why is this needed**:
In our setup, we configure Kueue to manage only workloads with the `kueue.x-k8s.io/queue-name` label.
We use mutation webhooks (e.g., Kyverno) to add fields to objects, including `kueue.x-k8s.io/queue-name`.

To ensure that Kueue’s mutation webhook is invoked after our own webhooks and can properly manage those workloads, we need a robust solution. If Kueue’s webhook runs before our webhook (which adds the label), it will not be able to manage any workload.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-03-19T09:49:22Z · @yuvalaz99 labels: added `kind/feature`

### 2025-03-19T09:59:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4681#issuecomment-2736001973)

cc @mbobrovskyi @mszadkow @mykysha

### 2025-03-20T10:18:48Z · @yuvalaz99 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4681#issuecomment-2739859771)

/assign

- 2025-03-20T10:18:50Z · @k8s-ci-robot assigned @yuvalaz99
- 2025-03-20T13:32:22Z · @yuvalaz99 referenced in PR [#4715](https://github.com/kubernetes-sigs/kueue/pull/4715)
- 2025-04-06T11:10:47Z · @yuvalaz99 referenced in PR [#4871](https://github.com/kubernetes-sigs/kueue/pull/4871)
- 2025-04-22T08:06:30Z · @yuvalaz99 referenced in PR [#5063](https://github.com/kubernetes-sigs/kueue/pull/5063)
- 2025-06-18T11:11:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4681#issuecomment-2983762581)
- 2025-06-18T11:11:24Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-20T04:30:57Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4681#issuecomment-2989763545)

This has been done by https://github.com/kubernetes-sigs/kueue/pull/5063

/close

- 2025-06-20T04:31:02Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4681#issuecomment-2989763638)
- 2025-06-20T04:31:02Z · @k8s-ci-robot closed this (completed)
- 2025-09-08T19:32:44Z · @akshayv referenced in silogen/cluster-forge PR [#395](https://github.com/silogen/cluster-forge/pull/395)
- 2025-09-09T04:52:43Z · @akshayv referenced in silogen/kaiwo PR [#297](https://github.com/silogen/kaiwo/pull/297)
