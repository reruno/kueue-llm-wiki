---
kind: issue
number: 7342
title: "v1beta2: change the API for Workload's spec.priorityClassSource"
url: "https://github.com/kubernetes-sigs/kueue/issues/7342"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-22T14:33:10Z
updated: 2025-11-07T12:22:54Z
closed: 2025-11-07T12:22:54Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [7540]
reactions: 0
comments: 5
---

# Issue #7342: v1beta2: change the API for Workload's spec.priorityClassSource

## Description

**What would you like to be cleaned**:

Two possibilities are disucssed:
1. `priorityClassSource` field as *string.
2. `priorityClassRef`

**Why is this needed**:

Part of https://github.com/kubernetes-sigs/kueue/issues/7113

The field is causing troubles when conversion webhooks are enabled: https://github.com/kubernetes-sigs/kueue/pull/7318#discussion_r2450893646

Also, ptr (optional) would better reflect the intention since the field may not necessarily be specified.

## Timeline

- 2025-10-22T14:33:11Z · @mimowo labels: added `kind/cleanup`
- 2025-10-22T14:33:29Z · @mimowo referenced in PR [#7318](https://github.com/kubernetes-sigs/kueue/pull/7318)
- 2025-10-22T15:19:11Z · @mimowo changed the title from "v1beta2: change priorityClassSource as *string"

### 2025-10-23T12:24:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7342#issuecomment-3436655589)

/retitle v1beta2: change the API for Workload's spec.priorityClassSource

The priorityClassSource is located in spec.

- 2025-10-23T12:24:30Z · @k8s-ci-robot changed the title from "v1beta2: change the API for Workload's status.priorityClassSource "
- 2025-10-23T12:26:18Z · @mimowo referenced in issue [#7113](https://github.com/kubernetes-sigs/kueue/issues/7113)

### 2025-10-23T12:27:33Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7342#issuecomment-3436667656)

Let me expand (2) here a bit more
The original motivation is to align with the Kubernetes API recommendation: https://github.com/kubernetes/community/blob/master/contributors/devel/sig-architecture/api-conventions.md#multiple-resource-reference

We can consider the following new structure:

```yaml
spec:
  priority: 123456
  priorityClassRef:
    group: kueue.x-k8s.io | scheduling.k8s.io
    kind: PriorityClass | WorkloadPriorityClass
    name: high
```

If we select the above objectRef pattern, we will remove `.spec.priorityClassName` since the name will be included in the `.spec.priorityClassRef.name`.

Initially posted in https://github.com/kubernetes-sigs/kueue/pull/7318#issuecomment-3432748098

### 2025-10-23T12:36:01Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7342#issuecomment-3436698628)

+1, the only consideration I think is that when we convert in webhooks from v1beta1, then we will not be able to populate `priorityClassRef.name` directly based on the old object. 

Some options I can see:
1. keep the `name ` as ptr for this reason
2. don't use ptr, but just add comment / docs disclaimer that for workloads created in v1beta1 it may be empty string "" (which may not be accurate)
3. lookup the priority class name

I think we can safely exclude (3.). I think (2.) makes sense actually because this is a problem only in transition period.

### 2025-10-23T12:47:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7342#issuecomment-3436741572)

> I think we can safely exclude (3.). I think (2.) makes sense actually because this is a problem only in transition period.

LGTM for opt (2).

### 2025-11-05T08:06:40Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7342#issuecomment-3489846260)

/assign

- 2025-11-05T08:06:42Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-11-05T10:42:22Z · @mbobrovskyi referenced in PR [#7540](https://github.com/kubernetes-sigs/kueue/pull/7540)
- 2025-11-07T12:22:54Z · @k8s-ci-robot closed this (completed)
