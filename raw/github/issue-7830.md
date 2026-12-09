---
kind: issue
number: 7830
title: "Prepare build system to build Alpha APIs in a separate yamls"
url: "https://github.com/kubernetes-sigs/kueue/issues/7830"
state: open
author: mimowo
author_association: MEMBER
created: 2025-11-24T08:23:59Z
updated: 2026-11-05T20:43:30Z
closed: null
labels: ["kind/feature", "priority/important-longterm", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["kannon92", "mimowo"]
mentioned: ["charleen-z", "kannon92", "mbobrovskyi", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #7830: Prepare build system to build Alpha APIs in a separate yamls

## Description

**What would you like to be added**:

Prepare the build system so that introduction of the new Alpha APIs is opt-in, and they are in a dedicated yaml.
Also they are installed by helm as opt-in, say installAlphaAPIs=Cohort,Topology etc.

**Why is this needed**:

To prepare for the introduction of the new Alpha APIs as opt-ins.

Making them installed by default caused complications on upgrades, see discussion: https://github.com/kubernetes-sigs/kueue/issues/7743

See also release notes which mention the required installation steps due to that:
https://github.com/kubernetes-sigs/kueue/releases/tag/v0.14.0
https://github.com/kubernetes-sigs/kueue/releases/tag/v0.13.0
https://github.com/kubernetes-sigs/kueue/releases/tag/v0.9.0

## Timeline

- 2025-11-24T08:24:01Z · @mimowo labels: added `kind/feature`

### 2025-11-24T08:24:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7830#issuecomment-3569481505)

cc @tenzen-y @kannon92 @mbobrovskyi @Charleen-z

- 2025-11-24T08:25:10Z · @mimowo referenced in issue [#7743](https://github.com/kubernetes-sigs/kueue/issues/7743)

### 2025-12-19T09:58:37Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7830#issuecomment-3674373689)

/priority important-longterm

- 2025-12-19T09:58:40Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-03-19T10:46:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7830#issuecomment-4089250108)
- 2026-03-19T10:46:25Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-18T11:15:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7830#issuecomment-4273517921)
- 2026-04-18T11:15:56Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-10-27T05:10:51Z · @jigisha620 referenced in PR [#17781](https://github.com/kubernetes-sigs/kueue/pull/17781)

### 2026-11-05T20:43:30Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7830#issuecomment-6668868415)

@mimowo is this still relevant?
