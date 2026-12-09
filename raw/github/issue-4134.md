---
kind: issue
number: 4134
title: "Differentiate usage by previous podsets and current podsets in messages presented to user"
url: "https://github.com/kubernetes-sigs/kueue/issues/4134"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2025-02-03T14:13:04Z
updated: 2025-10-16T10:36:05Z
closed: 2025-10-16T10:36:05Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["iomarsayed"]
participants: ["gabesaba", "iomarsayed", "tenzen-y"]
mentioned: ["gabesaba", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7232]
reactions: 0
comments: 9
---

# Issue #4134: Differentiate usage by previous podsets and current podsets in messages presented to user

## Description

**What would you like to be cleaned**:
During flavor assignment, we pass assigned podset usage - `assignmentUsage[fr]` - and current podset usage -`val` - to fitsResourceQuota - [code](https://github.com/kubernetes-sigs/kueue/blob/14e2ca76af24ac576bb21808dd2538971de6ced3/pkg/scheduler/flavorassigner/flavorassigner.go#L475). We may consider separating these for logging purposes. Note the confusing condition message in https://github.com/kubernetes-sigs/kueue/issues/3909#issue-2758429752: 

```
couldn't assign flavors to pod set master
...
insufficient quota for nvidia.com/gpu in flavor single-node-h100, request > maximum capacity (24 > 16)
```
While this podset only requests 8 GPUs.

**Why is this needed**:
Misleading messages presented to user

/cc @mimowo

## Timeline

- 2025-02-03T14:13:05Z · @gabesaba labels: added `kind/cleanup`

### 2025-02-04T23:04:09Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4134#issuecomment-2635260451)

+1

- 2025-05-05T23:19:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4134#issuecomment-2852635377)
- 2025-05-05T23:19:19Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-06T06:04:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4134#issuecomment-2853373497)

/remove-lifecycle stale

- 2025-05-06T06:04:44Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-08-04T07:02:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4134#issuecomment-3149379747)
- 2025-08-04T07:02:37Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-09-03T07:04:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4134#issuecomment-3247953301)
- 2025-09-03T07:04:37Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-09-08T12:56:22Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4134#issuecomment-3266187654)

/remove-lifecycle rotten

- 2025-09-08T12:56:24Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2025-09-30T13:15:20Z · @iomarsayed commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4134#issuecomment-3352096201)

/assign

- 2025-09-30T13:15:23Z · @k8s-ci-robot assigned @iomarsayed

### 2025-10-08T07:20:54Z · @iomarsayed commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4134#issuecomment-3380092295)

@gabesaba I have reproduced the scenario similar to what's reported in here:
https://github.com/kubernetes-sigs/kueue/issues/3909#issue-2758429752

Things were a bit confusing so I want to make sure I am understanding correctly the following:
1. The issue reports that preemption doesn't happen, while it is not reported here. I reviewed actual logs to discover that preemption is working as expected. so there is nothing to fix other than misleading log messages.
2. We need to modify the messages, such that to output pod-set quota and not the total workload quota, is that correct?

### 2025-10-08T08:08:50Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4134#issuecomment-3380240094)

Correct, the scope is just to fix the log message. The other bug is out of scope (and not reproducible?)

I would suggest presenting both quantities: the podset total, and the workload total, something like:

```
insufficient quota for nvidia.com/gpu in flavor single-node-h100, previous requests (16) + current podset request (8)  > maximum capacity (16)
```

- 2025-10-13T09:17:29Z · @iomarsayed referenced in PR [#7232](https://github.com/kubernetes-sigs/kueue/pull/7232)
- 2025-10-16T10:36:05Z · @k8s-ci-robot closed this (completed)
