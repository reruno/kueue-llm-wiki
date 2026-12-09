---
kind: issue
number: 3637
title: "Provide the validation enhancements for all Jobs without queue-name as alternative of manageJobsWithoutQueueName"
url: "https://github.com/kubernetes-sigs/kueue/issues/3637"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-11-25T15:41:36Z
updated: 2025-06-26T16:21:46Z
closed: 2025-06-26T16:21:45Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["dgrove-oss", "tenzen-y"]
mentioned: ["dgrove-oss"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #3637: Provide the validation enhancements for all Jobs without queue-name as alternative of manageJobsWithoutQueueName

## Description

**What would you like to be added**:
I would like to provide the validation feature for all Jobs without queue-name (`requiredJobsWithQueueName`), which rejects the Jobs without queue-name. 
However, the validations will be implemented as VAPs, and we never implement the custom validation mechanism as webhook and other APIs.

If the cluster administrator enables the `requiredJobsWithQueueName` in the Kueue Configuration API, the kueue-controller-manager will create the VAPs for all enabled Jobs.

**Why is this needed**:
The manageJobsWithoutQueueName automatically suspends all Jobs without queue-name to avoid the quota violation.
But the feature does not have good UX since it's challenging for batch users to find the reason why their Jobs are not runnable.

So, I would like to provide a way that they can easily find the reason when they submit Jobs.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-11-25T15:41:36Z · @tenzen-y labels: added `kind/feature`

### 2024-11-25T15:41:51Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3637#issuecomment-2498367147)

This is under discussion. So, anyone can not take this one.

- 2024-11-25T16:27:33Z · @tenzen-y referenced in PR [#3595](https://github.com/kubernetes-sigs/kueue/pull/3595)
- 2025-02-23T16:32:13Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3637#issuecomment-2676974668)
- 2025-02-23T16:32:16Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-02-23T16:36:04Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3637#issuecomment-2676976755)

/remove-lifecycle stale

- 2025-02-23T16:36:06Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-05-24T16:51:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3637#issuecomment-2906927473)
- 2025-05-24T16:51:56Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-27T14:52:50Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3637#issuecomment-2912827056)

I think LocalQueueDefaulting provides an alternate approach to solving the UX issue.  And properly dealing with child/ancestor jobs is more complex than we realized and probably beyond the scope of a VAP.  Therefore I'd suggest closing this issue as a path we are no longer planning to pursue.

- 2025-06-26T15:23:49Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3637#issuecomment-3008879177)
- 2025-06-26T15:23:53Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-06-26T16:21:40Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3637#issuecomment-3009048382)

> I think LocalQueueDefaulting provides an alternate approach to solving the UX issue. And properly dealing with child/ancestor jobs is more complex than we realized and probably beyond the scope of a VAP. Therefore I'd suggest closing this issue as a path we are no longer planning to pursue.

@dgrove-oss Good point. I wanted to remove validation and enforcing mechanisms from Kueue code base to avoid violating the Kueue principle (Kueue does not implement the overwrapping features with Kube core features and famous defact OSS tools like OPA/Gatekeeper, cluster-autoscaler).

However, as you mentioned, today's Kueue manages the nested ancestors across Jobs. So, I guess that VAP can not resolve this problem. Hence, I'm closing this one for now.

/close

- 2025-06-26T16:21:45Z · @k8s-ci-robot closed this (completed)
- 2025-06-26T16:21:46Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3637#issuecomment-3009048630)
