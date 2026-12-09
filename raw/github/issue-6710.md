---
kind: issue
number: 6710
title: "[AFS] Introduce cache that stores `.admissionFairSharingStatus.ConsumedResources` values"
url: "https://github.com/kubernetes-sigs/kueue/issues/6710"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-09-03T07:49:43Z
updated: 2025-11-26T14:12:39Z
closed: 2025-11-26T14:12:39Z
labels: ["kind/bug", "kind/feature"]
milestone: null
assignees: []
participants: ["mimowo", "PBundyra"]
mentioned: ["mimowo", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7780]
reactions: 0
comments: 3
---

# Issue #6710: [AFS] Introduce cache that stores `.admissionFairSharingStatus.ConsumedResources` values

## Description

**What would you like to be added**:
Currently, `admissionFairSharingStatus.ConsumedResources` is only stored in controller runtime informer. I'd like to add a field that represents it in cache.

**Why is this needed**:
With the present implementation it's hard to synchronize usage of this fields across different controllers.
E.g. Let's assume we have a thread that rebuilds the heap and it uses the `.consumedResources` field. It may rebuild a half of the heap but in the meantime some other thread updates the field. This can result in inconsistent sorting a thus, a wrong Workload is picked to be scheduled

Besides the race condition, the change will also make sorting/scheduling process faster

## Timeline

- 2025-09-03T07:49:44Z · @PBundyra labels: added `kind/feature`

### 2025-09-26T10:14:35Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6710#issuecomment-3337916748)

/kind bug

- 2025-09-26T10:14:37Z · @k8s-ci-robot labels: added `kind/bug`

### 2025-09-26T10:15:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6710#issuecomment-3337921572)

> E.g. Let's assume we have a thread that rebuilds the heap and it uses the .consumedResources field. It may rebuild a half of the heap but in the meantime some other thread updates the field. This can result in inconsistent sorting a thus, a wrong Workload is picked to be scheduled

@PBundyra is this phenomemon possible currently? If so I would call the issue a bug. If there is no bug, it is rather a cleanup. I would assume this might be prevented by locks. Or if it exists, then the question is why our tests don't flake due to it.

### 2025-09-29T08:59:30Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6710#issuecomment-3345795221)

I've synced with @mimowo and we agreed that it is a bug but because of it's nature it's hard to test it - mainly because the data race happens of controller-runtime informer layer and we have little leverage on provoking particular behaviors. That's why we don't have tests for it and it will be hard to even prove locally that it was mitigated. However, after we implement the changes we will be able to test if there are any race conditions as we would have better control over provoking some behaviors. I'll post more guidance on implementing this soon

- 2025-09-29T15:26:00Z · @PBundyra referenced in issue [#7059](https://github.com/kubernetes-sigs/kueue/issues/7059)
- 2025-11-19T14:05:07Z · @PBundyra referenced in issue [#7688](https://github.com/kubernetes-sigs/kueue/issues/7688)
- 2025-11-19T14:18:52Z · @PBundyra referenced in issue [#7693](https://github.com/kubernetes-sigs/kueue/issues/7693)
- 2025-11-20T11:34:27Z · @IrvingMg referenced in PR [#7780](https://github.com/kubernetes-sigs/kueue/pull/7780)
- 2025-11-26T14:12:39Z · @k8s-ci-robot closed this (completed)
