---
kind: issue
number: 1416
title: "Add a corresponding table between features and integrated jobs to documentation"
url: "https://github.com/kubernetes-sigs/kueue/issues/1416"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2023-12-06T14:14:21Z
updated: 2024-08-30T21:08:46Z
closed: 2024-08-30T21:08:46Z
labels: ["kind/documentation"]
milestone: null
assignees: []
participants: ["tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2926]
reactions: 0
comments: 4
---

# Issue #1416: Add a corresponding table between features and integrated jobs to documentation

## Description

**What would you like to be added**:
We should add a corresponding table between features and integrated jobs to the documentation.

/kind documentation

**Why is this needed**:
It is hard to find which integrated jobs support which kueue's user-facing features.
For example, the PartialAdmission is supported only for the batch/job.

- PartialAdmission
    - batch/job
- DynamicallyReclaimingResources
    - batch/job
    - jobset.x-k8s.io/jobset

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-12-06T14:14:24Z · @k8s-ci-robot labels: added `kind/documentation`
- 2024-03-05T14:50:31Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1416#issuecomment-1978947102)
- 2024-03-05T14:50:34Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-03-05T14:51:43Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1416#issuecomment-1978949645)

/remove-lifecycle stale

- 2024-03-05T14:51:45Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-06-03T15:43:28Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1416#issuecomment-2145547100)
- 2024-06-03T15:43:29Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-06-03T15:47:10Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1416#issuecomment-2145554015)

/remove-lifecycle stale

- 2024-06-03T15:47:12Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-08-28T13:08:33Z · @mbobrovskyi referenced in PR [#2926](https://github.com/kubernetes-sigs/kueue/pull/2926)
- 2024-08-30T21:08:46Z · @k8s-ci-robot closed this (completed)
