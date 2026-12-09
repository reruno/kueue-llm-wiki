---
kind: issue
number: 2609
title: "Add a column to workload indicating if it is finished"
url: "https://github.com/kubernetes-sigs/kueue/issues/2609"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-07-15T07:26:09Z
updated: 2024-07-16T00:39:11Z
closed: 2024-07-16T00:39:11Z
labels: ["kind/feature"]
milestone: null
assignees: ["highpon"]
participants: ["highpon", "mimowo"]
mentioned: ["highpon", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2615]
reactions: 2
comments: 3
---

# Issue #2609: Add a column to workload indicating if it is finished

## Description

**What would you like to be added**:

A column indicating if a workload is finished. Similarly as we do for Admitted column. I think it is relevant enough that it does not need to be under "wide".

**Why is this needed**:

Currently using `kubectl get wl -owide` I cannot tell quickly if the reserving workloads are finished or not.

Example output, here 3/6 "admitted" workloads are actually finished: 

```
> k get wl -owide                                                             
NAME                        QUEUE        RESERVED IN     ADMITTED   AGE
job-sample-job4qjzj-f764e   user-queue                              4m24s
job-sample-jobc64zt-36632   user-queue   cluster-queue   True       5m48s
job-sample-jobdlx8d-a7632   user-queue   cluster-queue   True       5m24s
job-sample-jobdzsxc-c59bb   user-queue   cluster-queue   True       5m9s
job-sample-jobjnnfc-02e58   user-queue                              4m15s
job-sample-jobllnr5-b9c9b   user-queue   cluster-queue   True       5m26s
job-sample-jobshpdq-4abf0   user-queue   cluster-queue   True       5m49s
job-sample-jobxjqdx-135e1   user-queue   cluster-queue   True       5m25s
job-sample-jobxzqqn-a74a9   user-queue                              4m7s
job-sample-jobzdjwb-b9051   user-queue                              4m41s
```

## Timeline

- 2024-07-15T07:26:09Z · @mimowo labels: added `kind/feature`

### 2024-07-15T12:30:25Z · @highpon commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2609#issuecomment-2228392947)

@mimowo 
Very interesting feature!
I would like to implement this feature if you allow me.

### 2024-07-15T12:43:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2609#issuecomment-2228418062)

@highpon feel free to propose a PR

### 2024-07-15T12:45:13Z · @highpon commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2609#issuecomment-2228421342)

Thanks!

/assign

- 2024-07-15T12:45:16Z · @k8s-ci-robot assigned @highpon
- 2024-07-15T16:05:18Z · @highpon referenced in PR [#2615](https://github.com/kubernetes-sigs/kueue/pull/2615)
- 2024-07-16T00:39:11Z · @k8s-ci-robot closed this (completed)
