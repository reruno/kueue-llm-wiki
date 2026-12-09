---
kind: issue
number: 1335
title: "Support Kuberay v1 CRDs"
url: "https://github.com/kubernetes-sigs/kueue/issues/1335"
state: closed
state_reason: completed
author: andrewsykim
author_association: MEMBER
created: 2023-11-15T16:03:13Z
updated: 2024-04-02T17:50:12Z
closed: 2024-04-02T17:50:12Z
labels: ["kind/feature"]
milestone: null
assignees: ["astefanutti"]
participants: ["andrewsykim", "astefanutti", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1802]
reactions: 0
comments: 6
---

# Issue #1335: Support Kuberay v1 CRDs

## Description

**What would you like to be added**:

Kuberay released v1.0.0 last week, which introduces v1 version for their CRDs. We should ensure that v1 RayJobs (and soon RayClusters) can be supported with Kueue.

**Why is this needed**:

To support future versions of kuberay APIs

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [X] API change
- [X] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-11-15T16:03:13Z · @andrewsykim labels: added `kind/feature`

### 2023-11-15T16:04:47Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1335#issuecomment-1812815803)

Does kuberay provide conversion webhooks?

### 2023-11-15T16:34:24Z · @andrewsykim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1335#issuecomment-1812873541)

> Does kuberay provide conversion webhooks?

No it does not :(

### 2023-11-15T16:45:41Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1335#issuecomment-1812893302)

> > Does kuberay provide conversion webhooks?
> 
> No it does not :(

I see... Maybe, we need to implement a job controller for RayJob v1 separate from v1alpha1 :(

### 2023-12-07T16:25:18Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1335#issuecomment-1845649641)

/assign

- 2023-12-07T16:25:21Z · @k8s-ci-robot assigned @astefanutti
- 2023-12-11T15:59:33Z · @astefanutti referenced in PR [#1435](https://github.com/kubernetes-sigs/kueue/pull/1435)
- 2024-03-05T09:58:04Z · @astefanutti referenced in PR [#1802](https://github.com/kubernetes-sigs/kueue/pull/1802)
- 2024-03-06T17:06:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1335#issuecomment-1981370512)
- 2024-03-06T17:06:55Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-03-06T17:32:09Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1335#issuecomment-1981420568)

/remove-lifecycle stale

- 2024-03-06T17:32:11Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-04-02T17:50:12Z · @k8s-ci-robot closed this (completed)
