---
kind: issue
number: 8602
title: "MultiKueue: a mechanism to give up at some point"
url: "https://github.com/kubernetes-sigs/kueue/issues/8602"
state: closed
state_reason: not_planned
author: mimowo
author_association: MEMBER
created: 2026-01-15T10:06:03Z
updated: 2026-07-16T12:10:50Z
closed: 2026-07-16T12:10:50Z
labels: ["kind/feature", "lifecycle/rotten", "area/multikueue"]
milestone: null
assignees: []
participants: ["mimowo", "olekzabl"]
mentioned: ["mwielgus", "yaroslava-serdiuk"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 2
comments: 6
---

# Issue #8602: MultiKueue: a mechanism to give up at some point

## Description

**What would you like to be added**:

I would like to have a mechanism which allows you to handle gracefully situations when the Workload is stuck forever because it can never get admitted on any of the workload clusters.

Some scenarios:
- the workload fits in the manager quota, but will not fit in quota for any of the worker clusters
- there is no worker cluster which requires provisioning enough nodes for the workload

I'm thinking about a time-based solution which would deactivate the workloads after a while, say 1h. The mechanism could be either specific for MultiKueue, but we may also consider something more generic for any AdmissionCheck.

**Why is this needed**:

To avoid workloads getting stuck and holding quota on the management cluster indefinitely.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-01-15T10:06:04Z · @mimowo labels: added `kind/feature`

### 2026-01-15T10:06:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8602#issuecomment-3753926084)

cc @yaroslava-serdiuk @mwielgus

### 2026-02-16T10:50:26Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8602#issuecomment-3907770251)

/area multikueue

- 2026-02-16T10:50:28Z · @k8s-ci-robot labels: added `area/multikueue`
- 2026-05-17T11:20:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8602#issuecomment-4470413680)
- 2026-05-17T11:20:54Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-06-16T12:01:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/8602#issuecomment-4718492815)
- 2026-06-16T12:01:27Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-07-16T12:10:44Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/8602#issuecomment-4991655369)
- 2026-07-16T12:10:50Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/8602#issuecomment-4991656311)
- 2026-07-16T12:10:50Z · @kubernetes-prow closed this (not_planned)
