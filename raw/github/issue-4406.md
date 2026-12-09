---
kind: issue
number: 4406
title: "Support backoff limit for preemption due to in-cohort reclamation"
url: "https://github.com/kubernetes-sigs/kueue/issues/4406"
state: closed
state_reason: not_planned
author: "eric-higgins-ai"
author_association: CONTRIBUTOR
created: 2025-02-25T22:00:02Z
updated: 2025-07-25T22:32:55Z
closed: 2025-07-25T22:32:55Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["eric-higgins-ai"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #4406: Support backoff limit for preemption due to in-cohort reclamation

## Description

**What would you like to be added**:
We can configure a backoff limit for pods evicted due to a `PodsReadyTimeout`, but would like the ability to also configure a backoff limit for other types of eviction.

**Why is this needed**:
We have users submitting ML training jobs to Kueue, which they then track. The default preemption behavior (retry indefinitely) will be somewhat confusing for these users to track/understand, so we would like the ability to deactivate jobs on preemption.

**Completion requirements**:

- [ ] Design doc
- [ ] API change
- [X] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-02-25T22:00:02Z · @eric-higgins-ai labels: added `kind/feature`
- 2025-05-26T22:04:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4406#issuecomment-2910689859)
- 2025-05-26T22:04:58Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-06-25T22:17:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4406#issuecomment-3006401448)
- 2025-06-25T22:17:50Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-07-25T22:32:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4406#issuecomment-3120570733)
- 2025-07-25T22:32:55Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4406#issuecomment-3120570866)
- 2025-07-25T22:32:55Z · @k8s-ci-robot closed this (not_planned)
