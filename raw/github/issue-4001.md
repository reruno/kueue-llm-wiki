---
kind: issue
number: 4001
title: "Use Fake / More integration for integration unit tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/4001"
state: closed
state_reason: not_planned
author: mimowo
author_association: MEMBER
created: 2025-01-17T17:34:00Z
updated: 2025-06-16T18:49:27Z
closed: 2025-06-16T18:49:26Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mimowo"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #4001: Use Fake / More integration for integration unit tests

## Description

**What would you like to be cleaned**:

We have the following unit tests recently added in , like this: https://github.com/kubernetes-sigs/kueue/blob/8e63a6e2485f0521c15ee9ea43379bd3c00829b4/pkg/controller/jobs/statefulset/statefulset_webhook_test.go#L402-L419.

In this test we want to check the behavior when the CRD is owned by another CRD managed by Kueue. 

For now we used AppWrapper as the owner integration, but it would be better to use a fake one.

**Why is this needed**:

The use of AppWrapper integration in the unit tests is not ideal, because: 
- it makes unnecessary coupling between the integrations to AppWrapper
- the tests could not be cherry-picked to 0.10

## Timeline

- 2025-01-17T17:34:00Z · @mimowo labels: added `kind/cleanup`

### 2025-01-17T17:34:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4001#issuecomment-2598860665)

/cc @mbobrovskyi

- 2025-04-17T17:45:42Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4001#issuecomment-2813653145)
- 2025-04-17T17:45:44Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-05-17T18:45:38Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4001#issuecomment-2888534224)
- 2025-05-17T18:45:40Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-06-16T18:49:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4001#issuecomment-2977712043)
- 2025-06-16T18:49:26Z · @k8s-ci-robot closed this (not_planned)
- 2025-06-16T18:49:27Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4001#issuecomment-2977712326)
