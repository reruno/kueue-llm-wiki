---
kind: issue
number: 2437
title: "Deprecate the `retryDelayMinutes` from the AdmissionCheck API"
url: "https://github.com/kubernetes-sigs/kueue/issues/2437"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2024-06-18T12:25:09Z
updated: 2024-10-09T10:50:24Z
closed: 2024-10-09T10:50:24Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "PBundyra", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [3203]
reactions: 1
comments: 4
---

# Issue #2437: Deprecate the `retryDelayMinutes` from the AdmissionCheck API

## Description

**What would you like to be added**:
Deprecate the `retryDelayMinutes` from the AdmissionCheck API

**Why is this needed**:
It is not used anywhere in the codebase

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-06-18T12:25:09Z · @PBundyra labels: added `kind/feature`
- 2024-06-18T12:26:24Z · @PBundyra referenced in issue [#768](https://github.com/kubernetes-sigs/kueue/issues/768)
- 2024-09-16T13:15:36Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2437#issuecomment-2352891078)
- 2024-09-16T13:15:39Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-09-16T13:32:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2437#issuecomment-2352937379)

/remove-lifecycle stale

- 2024-09-16T13:33:01Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-09-17T13:31:01Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2437#issuecomment-2355811701)

I'm wondering if we can provide the v1beta2 AdmissionCheck API since we can easily provide the conversion webhooks between v1beta1 and v1beta2 AdmissionChecks.

### 2024-10-07T07:27:17Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2437#issuecomment-2396130492)

/assign

- 2024-10-07T07:27:20Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-10-07T07:34:33Z · @mimowo referenced in issue [#3192](https://github.com/kubernetes-sigs/kueue/issues/3192)
- 2024-10-09T10:13:07Z · @mbobrovskyi referenced in PR [#3203](https://github.com/kubernetes-sigs/kueue/pull/3203)
- 2024-10-09T10:50:24Z · @k8s-ci-robot closed this (completed)
