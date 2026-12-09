---
kind: issue
number: 5676
title: "Allow custom bucket sizes to be defined for kueue_admission_wait_time_seconds_bucket"
url: "https://github.com/kubernetes-sigs/kueue/issues/5676"
state: closed
state_reason: not_planned
author: nikhilym
author_association: NONE
created: 2025-06-17T16:17:43Z
updated: 2025-11-14T17:55:15Z
closed: 2025-11-14T17:55:14Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["nikhilym"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 4
---

# Issue #5676: Allow custom bucket sizes to be defined for kueue_admission_wait_time_seconds_bucket

## Description

**What would you like to be added**:

The current bucket sizes defined in the kueue admission wait time metrics [here](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/metrics/metrics.go#L436) are statically generated. Requesting to allow custom bucket ranges to be provided for metric generation, so that the users can have better analytics built over the metrics.

It would also be great if we can provide these bucket ranges either through helm values or through env variables when configuring Kueue.

**Why is this needed**:

To build better analytics and observability over Kueue metrics, based on the custom usecases

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-06-17T16:17:44Z · @nikhilym labels: added `kind/feature`
- 2025-09-15T16:35:40Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5676#issuecomment-3293028206)
- 2025-09-15T16:35:42Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-10-15T17:17:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5676#issuecomment-3407493569)
- 2025-10-15T17:17:48Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-11-14T17:55:09Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5676#issuecomment-3533911833)
- 2025-11-14T17:55:14Z · @k8s-ci-robot closed this (not_planned)
- 2025-11-14T17:55:15Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5676#issuecomment-3533912109)
