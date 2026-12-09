---
kind: issue
number: 7060
title: "Significant increase in informer cache list requests to api server from kueue 0.12.8 to 0.13.4 upgrade"
url: "https://github.com/kubernetes-sigs/kueue/issues/7060"
state: closed
state_reason: not_planned
author: amy
author_association: MEMBER
created: 2025-09-29T16:42:11Z
updated: 2026-02-26T18:54:11Z
closed: 2026-02-26T18:54:10Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["amy"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #7060: Significant increase in informer cache list requests to api server from kueue 0.12.8 to 0.13.4 upgrade

## Description

**What would you like to be cleaned**:
Related to: https://github.com/kubernetes-sigs/kueue/issues/6971

If you turn zap logging level up to 8, this will log the full http request and response made by informer cache to apiserver. We noticed a giant spike from 5G to 23Gi when upgrading from 0.12.8 to 0.13.4, both having log level 10. 

We should potentially investigate if there's a bug/regression in controller runtime or k8s with the significant difference in list requests at controller startup. See https://github.com/kubernetes-sigs/kueue/issues/6971 for full context

**Why is this needed**:

Not an immediate issue. Issue create for tracking in case we encounter future related issues. Perhaps down the line we'll see issues with apiserver load on kueue controller restart.

## Timeline

- 2025-09-29T16:42:13Z · @amy labels: added `kind/cleanup`
- 2025-09-29T16:42:35Z · @amy changed the title from "Significant increase in informer cache list requests to api server from 0.12.8 to 0.13.4"
- 2025-12-28T18:52:45Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7060#issuecomment-3694960157)
- 2025-12-28T18:52:48Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-27T18:53:43Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7060#issuecomment-3806929442)
- 2026-01-27T18:53:46Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-02-26T18:54:01Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/7060#issuecomment-3968559685)
- 2026-02-26T18:54:10Z · @k8s-ci-robot closed this (not_planned)
- 2026-02-26T18:54:11Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/7060#issuecomment-3968560513)
