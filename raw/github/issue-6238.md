---
kind: issue
number: 6238
title: "MK Dispatcher: provide example implementation of a dispatcher under cmd/experimental"
url: "https://github.com/kubernetes-sigs/kueue/issues/6238"
state: closed
state_reason: not_planned
author: mimowo
author_association: MEMBER
created: 2025-07-29T12:16:07Z
updated: 2025-12-26T15:18:15Z
closed: 2025-12-26T15:18:14Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #6238: MK Dispatcher: provide example implementation of a dispatcher under cmd/experimental

## Description

**What would you like to be added**:

Provide an example implementation of a MK dispatcher which could be easily copied and adapted by users. 

**Why is this needed**:

To demonstrate to users how to write such an external dispatcher. It should be accompanied by documentation describing how to write such a dispatcher.

## Timeline

- 2025-07-29T12:16:07Z · @mimowo labels: added `kind/feature`
- 2025-07-29T12:16:26Z · @mimowo referenced in issue [#6179](https://github.com/kubernetes-sigs/kueue/issues/6179)

### 2025-07-29T12:28:23Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6238#issuecomment-3132275545)

If we accommodate the dispatcher as a separate example, why do we not have a separate one for AdmissionCheck and JobFramework?

### 2025-07-29T12:40:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6238#issuecomment-3132338808)

I think the only reason is the work needed, I would love to have examples for JobFramework and AdmissionCheck. 

For JobFramework the role of the example played for a while AppWrapper, but not it is integrated in.

Also, I think MK dispatcher is signifficantly harder to write than a Job controller so this is additional argument to have an example.

### 2025-07-29T12:45:46Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6238#issuecomment-3132360985)

> I think the only reason is the work needed, I would love to have examples for JobFramework and AdmissionCheck.
> 
> For JobFramework the role of the example played for a while AppWrapper, but not it is integrated in.
> 
> Also, I think MK dispatcher is signifficantly harder to write than a Job controller so this is additional argument to have an example.

In that case, I would like to combine all examples into one manager, which means a single example manager has a custom JobFramework controller, AdmissionCheck controller, and Dispatcher. A single manager would be maintainable more.

### 2025-07-29T13:06:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6238#issuecomment-3132461402)

sgtm as a long term goal, but we could start gradually just with one, then extending the example.

### 2025-07-29T13:09:54Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6238#issuecomment-3132471796)

> sgtm as a long term goal, but we could start gradually just with one, then extending the example.

SGTM, we could focus on Dispathcer for this issue.

- 2025-08-21T13:50:37Z · @mszadkow referenced in PR [#6601](https://github.com/kubernetes-sigs/kueue/pull/6601)
- 2025-10-27T13:59:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6238#issuecomment-3451437088)
- 2025-10-27T13:59:37Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-11-26T14:59:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6238#issuecomment-3581714528)
- 2025-11-26T14:59:24Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-12-26T15:18:10Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/6238#issuecomment-3693003867)
- 2025-12-26T15:18:14Z · @k8s-ci-robot closed this (not_planned)
- 2025-12-26T15:18:15Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/6238#issuecomment-3693003948)
