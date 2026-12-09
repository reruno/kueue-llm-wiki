---
kind: issue
number: 9606
title: "Create a Headlamp plugin for Kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/9606"
state: closed
state_reason: not_planned
author: "kannon92"
author_association: MEMBER
created: 2026-03-01T19:54:25Z
updated: 2026-10-29T09:15:07Z
closed: 2026-10-17T02:50:05Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["danylott", "kannon92", "kimminw00", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #9606: Create a Headlamp plugin for Kueue

## Description

Headlamp is gaining traction for Kueue and it seems there is external interest for a plugin.

I'm not sure this is any action from Kueue folks but I wanted to create this issue to inform Kueue community.

Headlamp request kueue request: https://github.com/kubernetes-sigs/headlamp/issues/4678

WIP PR: https://github.com/headlamp-k8s/plugins/pull/530

One thing that may be worth considering is if we can consolidate efforts on Kueue-Viz and headlamp.

## Timeline

- 2026-03-01T19:56:00Z · @kannon92 referenced in kubernetes-sigs/headlamp issue [#4678](https://github.com/kubernetes-sigs/headlamp/issues/4678)

### 2026-03-02T05:59:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9606#issuecomment-3982310838)

/kind feature

- 2026-03-02T05:59:24Z · @k8s-ci-robot labels: added `kind/feature`

### 2026-03-04T14:41:20Z · @kimminw00 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9606#issuecomment-3997977085)

I opened this issue because, from  a Kubernates engineer's perspective, we prefer a centralized dashboard  over deploying and maintaining separate web UIs for every single component.

Managing cross-cutting concerns like authentication (OIDC/SSO), and authorization (RBAC) individually for each component's dashboard creates significant operational overhead and security complexity. It is much more efficient to solve these problems once in a unified platform like Headlamp.

Instead of the Kueue team needing to reinvent the wheel for a web server and auth layer, integrating with Headlamp allows them to focus purely on the visualization logic while leveraging the platform's existing security and management features.

### 2026-03-04T18:56:25Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9606#issuecomment-3999522565)

> I opened this issue because, from a Kubernates engineer's perspective, we prefer a centralized dashboard over deploying and maintaining separate web UIs for every single component.

This makes sense to me. In Openshift we also have some challenges using kueue-viz because it doesn't integrate with our console stack.

- 2026-06-02T19:07:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9606#issuecomment-4606144166)
- 2026-06-02T19:08:00Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-07-02T20:02:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/9606#issuecomment-4870007603)
- 2026-07-02T20:02:55Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-10-17T02:49:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/9606#issuecomment-6228698600)
- 2026-10-17T02:50:05Z · @kubernetes-prow closed this (not_planned)
- 2026-10-17T02:50:06Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/9606#issuecomment-6228699677)

### 2026-10-29T09:15:07Z · @danylott commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9606#issuecomment-6492725314)

There is already one btw:
https://github.com/headlamp-k8s/plugins/tree/main/kueue
