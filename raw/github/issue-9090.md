---
kind: issue
number: 9090
title: "Add logs and metrics around API conversion webhooks"
url: "https://github.com/kubernetes-sigs/kueue/issues/9090"
state: closed
state_reason: not_planned
author: mwielgus
author_association: MEMBER
created: 2026-02-10T12:00:25Z
updated: 2026-07-11T10:15:38Z
closed: 2026-07-11T10:15:37Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mimowo", "mwielgus", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #9090: Add logs and metrics around API conversion webhooks

## Description

**What would you like to be added**:

Add metrics and logs in conversion webhooks.

**Why is this needed**:

At this moment there is no visibility into how much conversions are going on, leading to issues with troubleshooting Kueue on large clusters. 

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-02-10T12:00:26Z · @mwielgus labels: added `kind/feature`

### 2026-02-10T13:03:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9090#issuecomment-3877474351)

It might be that controller-runtime is already logging the received conversion webhook requests, just on a deep logging level. Maybe it also has some metrics which we could surface / document better instead of adding new. I'm not sure, but worth investigating what is already in controller-runtime wrt conversion webhooks.

### 2026-02-11T08:36:22Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9090#issuecomment-3883035799)

If we want to fully handle conversion loggings, we need to stop relying on auto-generation. Fully scratch conversion webhook could control everything, but implementation and maintaining costs will be huge...

- 2026-02-11T17:00:59Z · @mimowo referenced in kubernetes/kubernetes issue [#136950](https://github.com/kubernetes/kubernetes/issues/136950)
- 2026-05-12T08:55:37Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9090#issuecomment-4428887290)
- 2026-05-12T08:55:40Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-06-11T09:44:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/9090#issuecomment-4679255492)
- 2026-06-11T09:44:20Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-07-11T10:15:31Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/9090#issuecomment-4944807728)
- 2026-07-11T10:15:37Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/9090#issuecomment-4944809002)
- 2026-07-11T10:15:37Z · @kubernetes-prow closed this (not_planned)
