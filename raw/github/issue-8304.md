---
kind: issue
number: 8304
title: "[LWS] E2E tests for Failure Handling and Restart Policies"
url: "https://github.com/kubernetes-sigs/kueue/issues/8304"
state: closed
state_reason: completed
author: "anahas-redhat"
author_association: MEMBER
created: 2025-12-17T14:57:08Z
updated: 2026-01-16T05:15:12Z
closed: 2026-01-16T05:15:12Z
labels: ["kind/cleanup", "priority/important-longterm"]
milestone: null
assignees: ["anahas-redhat"]
participants: ["anahas-redhat", "kannon92", "mimowo"]
mentioned: ["kannon92"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8613]
reactions: 2
comments: 6
---

# Issue #8304: [LWS] E2E tests for Failure Handling and Restart Policies

## Description

**What would you like to be cleaned**: I'd like to ask if E2E tests for Failure Handling and Restart Policies can be added for LeaderWorkerSet.
I'm asking this because, by checking LeaderWorkerSet test suite - test/e2e/singlecluster/leaderworkerset_test.go - I was not able to find any test related to restartPolicy. 

**Why is this needed**: I have manually checked this with [Kueue Operator ](https://github.com/openshift/kueue-operator) and, it seems to be working fine. However, it would be good to have restartPolicy being checked as part of automation suite, so we won't need to do manual testing to check it.

Thank you.
cc @kannon92

## Timeline

- 2025-12-17T14:57:09Z · @anahas-redhat labels: added `kind/cleanup`

### 2025-12-17T15:01:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8304#issuecomment-3665750050)

sgtm, would you like to have some list of scenarios you would like to cover?

### 2025-12-17T15:04:48Z · @anahas-redhat commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8304#issuecomment-3665765679)

I think if we can add two:

- restartPolicy: RecreateGroupOnPodRestart - Simulate a failure in a pod and check if the whole group is restarted.
- restartPolicy: None - Simulate a failure in a pod and check if only the pod that is presenting a problem is restarted.

I can help automating this scenarios, if it sounds good.

### 2025-12-17T15:35:53Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8304#issuecomment-3665915615)

sgtm, would you prefer testing with TAS or just quota based? Asking cause in case of failures TAS also has the NodeHotSwap which could be at play in some scenarios

### 2025-12-17T15:47:12Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8304#issuecomment-3665963487)

> sgtm, would you prefer testing with TAS or just quota based? Asking cause in case of failures TAS also has the NodeHotSwap which could be at play in some scenarios

We still haven't figured out how to enable TAS in our cloud environments so for now it would be quota based.

### 2025-12-17T17:06:40Z · @anahas-redhat commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8304#issuecomment-3666315686)

/assign

- 2025-12-17T17:06:42Z · @k8s-ci-robot assigned @anahas-redhat

### 2025-12-19T08:31:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8304#issuecomment-3674092431)

/priority important-longterm

- 2025-12-19T08:31:12Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-01-15T14:21:21Z · @anahas-redhat referenced in PR [#8613](https://github.com/kubernetes-sigs/kueue/pull/8613)
- 2026-01-16T05:15:12Z · @k8s-ci-robot closed this (completed)
- 2026-10-30T12:55:45Z · @anahas-redhat referenced in kubernetes/org issue [#6773](https://github.com/kubernetes/org/issues/6773)
