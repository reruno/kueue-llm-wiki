---
kind: issue
number: 2258
title: "Show fair share of a CQ in status and a metric"
url: "https://github.com/kubernetes-sigs/kueue/issues/2258"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-05-22T14:58:20Z
updated: 2024-05-27T17:13:30Z
closed: 2024-05-27T17:13:30Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["alculquicondor", "mbobrovskyi", "trasc"]
mentioned: ["alculquicondor", "gabesaba", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2276]
reactions: 0
comments: 11
---

# Issue #2258: Show fair share of a CQ in status and a metric

## Description

**What would you like to be added**:

A metric `cluster_queue_weighted_share` and a field in the ClusterQueue status that shows the live calculation of https://github.com/kubernetes-sigs/kueue/blob/a7ca2acc2042b047137a769bfcb1e6b749eba469/pkg/cache/clusterqueue.go#L673

The API could look like:

```yaml
status:
  fairSharing:
    rawShare: 50
    weightedShare: 25
```

Note that the comment in the function needs to be updated. rawShares can be 0 to 1000, but weightedShare can be up to 1M (because the smallest possible value for the weight is 0.001).

**Why is this needed**:

For visibility and debugability

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-05-22T14:58:20Z · @alculquicondor labels: added `kind/feature`

### 2024-05-22T14:58:28Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2258#issuecomment-2125018740)

/assign @trasc

- 2024-05-22T14:58:30Z · @k8s-ci-robot assigned @trasc

### 2024-05-22T14:58:33Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2258#issuecomment-2125018966)

cc @gabesaba

### 2024-05-23T08:05:06Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2258#issuecomment-2126484539)

/assign

- 2024-05-23T08:05:07Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-05-23T11:07:35Z · @trasc unassigned @trasc

### 2024-05-23T12:11:59Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2258#issuecomment-2126955368)

@alculquicondor Is I correct understood that in the context of 

https://github.com/kubernetes-sigs/kueue/blob/a7ca2acc2042b047137a769bfcb1e6b749eba469/pkg/cache/clusterqueue.go#L719-L722

drs before L720 is rawShare and after that it's the weightedShare?

### 2024-05-23T15:16:13Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2258#issuecomment-2127399277)

correct.

### 2024-05-23T15:16:36Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2258#issuecomment-2127400290)

That said, I'm not convinced that `rawShare` is the best name for it. I'm open to suggestions.

### 2024-05-23T16:34:40Z · @trasc commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2258#issuecomment-2127597559)

> That said, I'm not convinced that `rawShare` is the best name for it. I'm open to suggestions.

In my opinion, if there is no  plan to change the weight algorithm, one of the two fields can be skipped ,one multiply and one division  (with 1000 and a spec field) should not be that hard to extract the one from the other.

### 2024-05-23T16:56:55Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2258#issuecomment-2127641950)

The only value that is actually used in algorithms is `weightedShare`, so that would have to definitely be included.

The other one just increases debuggability, as it directly summarizes what the "usage" of a ClusterQueue is. But we can skip it for now and wait for user feedback if it's needed in the future.

### 2024-05-23T18:08:07Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2258#issuecomment-2127760594)

@alculquicondor should we add this metric only if `metrics.enableClusterQueueResources` is enabled?

### 2024-05-23T18:14:06Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2258#issuecomment-2127770271)

Yes, that sounds like a good call

### 2024-05-23T18:14:59Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2258#issuecomment-2127771642)

Also, if fairSharing is enabled.

- 2024-05-24T15:14:46Z · @mbobrovskyi referenced in PR [#2276](https://github.com/kubernetes-sigs/kueue/pull/2276)
- 2024-05-27T17:13:30Z · @k8s-ci-robot closed this (completed)
