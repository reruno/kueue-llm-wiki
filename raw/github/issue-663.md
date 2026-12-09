---
kind: issue
number: 663
title: "Introduce possibility to disable protection on /metrics endpoint"
url: "https://github.com/kubernetes-sigs/kueue/issues/663"
state: closed
state_reason: not_planned
author: mikouaj
author_association: NONE
created: 2023-03-27T13:19:37Z
updated: 2024-02-18T03:53:17Z
closed: 2024-02-18T03:53:15Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["alculquicondor", "kerthcet", "mikouaj"]
mentioned: ["mikouaj"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #663: Introduce possibility to disable protection on /metrics endpoint

## Description

**What would you like to be added**:

Make it possible to disable protection on `/metrics` endpoint via configuration.

**Why is this needed**:

This is needed for Google Cloud Managed Service for Prometheus managed data collection.
As for now, GMP scraping does not support authentication on metrics endpoints. Thus, it is not possible to use GMP managed data collection on kueue metrics.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-03-27T13:19:37Z · @mikouaj labels: added `kind/feature`

### 2023-03-28T09:58:22Z · @kerthcet commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/663#issuecomment-1486561258)

Do we, I think we didn't enable the authentication.

### 2023-03-28T13:48:41Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/663#issuecomment-1486926246)

IIRC, you can try removing this patch https://github.com/kubernetes-sigs/kueue/blob/main/config/default/manager_auth_proxy_patch.yaml

and point GMP to the 8080 port of the pods.

- 2023-06-26T15:09:01Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/663#issuecomment-1607686211)
- 2023-06-26T15:09:03Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2023-06-27T02:51:56Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/663#issuecomment-1608657786)

Any feedbacks? @mikouaj

- 2024-01-19T03:00:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/663#issuecomment-1899566254)
- 2024-01-19T03:00:52Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2024-01-19T11:50:47Z · @woehrl01 referenced in issue [#1619](https://github.com/kubernetes-sigs/kueue/issues/1619)
- 2024-02-18T03:53:12Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/663#issuecomment-1950933605)
- 2024-02-18T03:53:15Z · @k8s-ci-robot closed this (not_planned)
- 2024-02-18T03:53:16Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/663#issuecomment-1950933710)
- 2026-09-23T01:21:10Z · @ankushbbbr referenced in issue [#16029](https://github.com/kubernetes-sigs/kueue/issues/16029)
