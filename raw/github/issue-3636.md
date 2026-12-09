---
kind: issue
number: 3636
title: "Re-Implement manageJobsWithoutQueueName as MutatingAdmissionPolicies (MAP) generator"
url: "https://github.com/kubernetes-sigs/kueue/issues/3636"
state: closed
state_reason: not_planned
author: "tenzen-y"
author_association: MEMBER
created: 2024-11-25T15:08:48Z
updated: 2025-10-24T16:38:36Z
closed: 2025-10-24T16:38:35Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["dgrove-oss", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 2
comments: 9
---

# Issue #3636: Re-Implement manageJobsWithoutQueueName as MutatingAdmissionPolicies (MAP) generator

## Description

**What would you like to be added**:
I would like to re-implement the manageJobsWithoutQueueName as MAPs generator.
So, if cluster admins enable the feature, the kueue-controller-manager just creates the MAPs for enabled Jobs,
and then we will remove the current webhook mechanism.

**Why is this needed**:
The current manageJobsWithoutQueueName is implemented as a webhook, and the webhook will be called many times based on the Jobs creation. In the large cluster, the many webhook calls increase the kube-apiserver load, and it will make the cluster slow down.

So, I would recommend re-implement the mechanism as a MAP generator since the MAPs are evaluated within the kube-apiserver and will not all external webhook servers (kueue-controller-manager).

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

Note that MutatingAdmisionPolicy is still alpha in v1.32 (https://github.com/kubernetes/enhancements/issues/3962). So, we can consider this after the Beta graduation.

## Timeline

- 2024-11-25T15:08:48Z · @tenzen-y labels: added `kind/feature`
- 2024-11-25T16:27:33Z · @tenzen-y referenced in PR [#3595](https://github.com/kubernetes-sigs/kueue/pull/3595)
- 2025-02-23T15:32:15Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3636#issuecomment-2676928031)
- 2025-02-23T15:32:18Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-02-23T15:33:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3636#issuecomment-2676928560)

/remove-lifecycle stale

- 2025-02-23T15:33:39Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-05-24T15:50:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3636#issuecomment-2906901415)
- 2025-05-24T15:50:57Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-26T14:28:39Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3636#issuecomment-2909938611)

/remove-lifecycle stale

- 2025-05-26T14:28:41Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-05-27T14:49:23Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3636#issuecomment-2912815670)

Since this issue was originally created there have been two relevant changes:
1. We've realized that we need to do a fairly intricate traversal  "up" the ownership links to implement the desired semantics for child jobs.
2. There was a recent improvement in #5323 that scopes webhooks only to the namespaces that Kueue is actually managing. 

Therefore, I'd suggest to close this issue as a path we are no longer planning to pursue.

- 2025-08-25T15:31:00Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3636#issuecomment-3220748201)
- 2025-08-25T15:31:03Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-09-24T16:11:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3636#issuecomment-3329714620)
- 2025-09-24T16:11:55Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-10-24T16:38:31Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3636#issuecomment-3444033308)
- 2025-10-24T16:38:35Z · @k8s-ci-robot closed this (not_planned)
- 2025-10-24T16:38:36Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3636#issuecomment-3444033545)
