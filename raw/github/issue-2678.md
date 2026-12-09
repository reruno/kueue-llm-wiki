---
kind: issue
number: 2678
title: "Overadmission after deleting resource from borrowing CQ"
url: "https://github.com/kubernetes-sigs/kueue/issues/2678"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2024-07-23T10:12:28Z
updated: 2024-08-22T18:10:08Z
closed: 2024-08-22T18:10:08Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["alculquicondor", "gabesaba", "mbobrovskyi", "mimowo"]
mentioned: ["alculquicondor"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2873]
reactions: 0
comments: 4
---

# Issue #2678: Overadmission after deleting resource from borrowing CQ

## Description

Consider the following scenario. We have two CQs in the same Cohort:
```
CQ1:
  1 CPU, 1 Memory
CQ2:
  2 CPU, 1 Memory
```

First, create WL1 in CQ1 which uses (2 CPU, 2 Memory)
Next, create WL2 in CQ2 which uses (1 CPU, 1 Memory). WL2 is initially suspended, as there is no available Memory.

Update the CQ definitions so that CQ1 no longer provides Memory
```
CQ1:
  1 CPU
CQ2:
  2 CPU, 1 Memory
```
WL2 admits, while WL1 is still running. We have admitted (3 CPU, 3 Memory), while the Cohort has total of (3 CPU, 1 Memory).

We filter out usage of no longer existing `FlavorResources` [here](https://github.com/kubernetes-sigs/kueue/blob/d6cbd8c77e9a37fd172452960bd7a87f89b3be47/pkg/cache/clusterqueue.go#L170-L171)

## Timeline

- 2024-07-23T10:12:28Z · @gabesaba labels: added `kind/bug`

### 2024-07-25T13:47:33Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2678#issuecomment-2250368218)

/assign

- 2024-07-25T13:47:36Z · @k8s-ci-robot assigned @mbobrovskyi

### 2024-07-29T09:04:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2678#issuecomment-2255391861)

Just to clarify, the issue is about making sure no workloads get admitted in the scenario (WL2 does not get admitted). 

It is ok to let WL1 continue running. Eviction of over-committed workloads is out-of-scope of this issue. It could happen even when the capacity of a single CQ is reduced. We will handle / prioritize this independently.

### 2024-08-15T06:19:17Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2678#issuecomment-2290744013)

Is this a valid use case? Should we support this case? Or maybe we should prohibit user to do that on webhooks? 

@alculquicondor WDYT?

### 2024-08-15T13:08:04Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2678#issuecomment-2291236669)

No, reducing or removing resources from a CQ is a valid use case

- 2024-08-21T15:04:12Z · @mbobrovskyi referenced in PR [#2873](https://github.com/kubernetes-sigs/kueue/pull/2873)
- 2024-08-22T18:10:08Z · @k8s-ci-robot closed this (completed)
