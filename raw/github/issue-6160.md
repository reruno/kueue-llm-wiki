---
kind: issue
number: 6160
title: "Support specifying resource requests via annotation for non-schedulable resources"
url: "https://github.com/kubernetes-sigs/kueue/issues/6160"
state: closed
state_reason: not_planned
author: "woehrl01"
author_association: CONTRIBUTOR
created: 2025-07-24T08:36:16Z
updated: 2025-12-22T16:37:12Z
closed: 2025-12-22T16:37:11Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["kannon92", "woehrl01"]
mentioned: ["kannon92"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #6160: Support specifying resource requests via annotation for non-schedulable resources

## Description

**What would you like to be added**:

Support for specifying resource requests via pod annotations, so that Kueue can manage resources like licenses that are not tied to node-level capacity. For example:

```yaml
metadata:
  annotations:
    kueue.x-k8s.io/requested-resources: |
      licenses.mycompany.com/foo: "1"
```

**Why is this needed:**

Some resources, like commercial licenses, are globally limited and I want to manage by Kueue but not advertise by any node. Using `resources.requests` for such resources results in pods being unschedulable because the scheduler expects the resource to be present in node capacity. Allowing resource requests via annotations would let Kueue enforce global quotas without interfering with the scheduler.

## Timeline

- 2025-07-24T08:36:17Z · @woehrl01 labels: added `kind/feature`

### 2025-07-25T15:13:48Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6160#issuecomment-3118482938)

Thinking about this, maybe the resourceTransformations feature would be useful for you.

https://github.com/kubernetes-sigs/kueue/tree/main/keps/2937-resource-transformer#story-2

I don't think annotations would be right here as Kueue computes resources based on the requests. 

I do have some questions for you though:

Its also not clear to me if your licenses are at container level or pod level. If I have a pod with 5 containers that call your application, does that require 5 licenses?

Another possiblity could be to limit pods. You could maybe consider a combination of resource flavors with ClusterQueue on quota limiting pods.

### 2025-07-25T15:28:07Z · @woehrl01 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6160#issuecomment-3118635805)

@kannon92 thanks, I already stumbled over the transformer, but the docs aren't exactly clear where in the process it sits. Would I add the requests as "license" on the requests and remove it via the transformer?

If I look it from the kep you sent it seems that it's more the other way around, to merge requests, so that you don't have to overcomplicate the flavours.

To your questions, I now see the possible mismatch. But in our case it would map to the pod, not container level

- 2025-10-23T16:26:29Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6160#issuecomment-3437954846)
- 2025-10-23T16:26:32Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-11-22T16:27:18Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6160#issuecomment-3566860162)
- 2025-11-22T16:27:20Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-12-22T16:37:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/6160#issuecomment-3682851943)
- 2025-12-22T16:37:11Z · @k8s-ci-robot closed this (not_planned)
- 2025-12-22T16:37:12Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/6160#issuecomment-3682852212)
