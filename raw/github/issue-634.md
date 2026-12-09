---
kind: issue
number: 634
title: "Avoid unnecessary casting for reconcillers"
url: "https://github.com/kubernetes-sigs/kueue/issues/634"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2023-03-15T14:07:52Z
updated: 2023-06-16T14:30:22Z
closed: 2023-06-16T14:30:22Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["mimowo", "tenzen-y"]
mentioned: ["alculquicondor", "mwielgus"]
issue_type: null
parent: null
sub_issues: []
closed_by: [859]
reactions: 0
comments: 3
---

# Issue #634: Avoid unnecessary casting for reconcillers

## Description

**What would you like to be cleaned**:

There are potentially unnecessary castings in the MPI/Job reconcillers: https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/jobs/job/job_controller.go#L304-L307. 

This was contested in the PR discussions: https://github.com/kubernetes-sigs/kueue/pull/627#discussion_r1135777564.
The use of generics along with https://github.com/kubernetes-sigs/kueue/pull/627#discussion_r1134513118.

However, despite an attempt I couldn't make it work, so it was deferred for later.

**Why is this needed**:

The library code should be as easy to use as possible.

## Timeline

- 2023-03-15T14:07:52Z · @mimowo labels: added `kind/cleanup`

### 2023-03-15T14:08:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/634#issuecomment-1470078025)

cc @alculquicondor @mwielgus

- 2023-06-13T14:30:03Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/634#issuecomment-1589432063)
- 2023-06-13T14:30:05Z · @k8s-ci-robot labels: added `lifecycle/stale`; removed `lifecycle/stale`

### 2023-06-13T14:30:48Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/634#issuecomment-1589433406)

/remove-lifecycle stale

- 2023-06-15T10:17:15Z · @mimowo referenced in PR [#859](https://github.com/kubernetes-sigs/kueue/pull/859)
- 2023-06-16T14:30:22Z · @k8s-ci-robot closed this (completed)
