---
kind: issue
number: 4804
title: "LeaderWorkerSet does not work when manageJobsWithoutQueuename is used"
url: "https://github.com/kubernetes-sigs/kueue/issues/4804"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-03-27T06:08:30Z
updated: 2025-04-11T16:32:45Z
closed: 2025-04-11T16:32:45Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4808]
reactions: 1
comments: 1
---

# Issue #4804: LeaderWorkerSet does not work when manageJobsWithoutQueuename is used

## Description

**What happened**:

LeaderWorkerSet does not work properly when manageJobsWithoutQueuename is used:
1. it does not run worker pods when queue-name is specified
2. it bypasses quota checks and runs leader pods when queue-name is not specified

**What you expected to happen**:

All pods are scheduling gated.

**How to reproduce it (as minimally and precisely as possible)**:

1. enable LWS integration and configure manageJobsWithoutQueuename: true
2. 
Create LWS:
```
apiVersion: leaderworkerset.x-k8s.io/v1
kind: LeaderWorkerSet
metadata:
  name: leaderworkerset-multi-template
  labels:
    kueue.x-k8s.io/queue-name: user-queue
spec:
  replicas: 3
  leaderWorkerTemplate:
    leaderTemplate:
      spec:
        containers:
        - name: nginx2
          image: nginx:1.14.2
          resources:
            limits:
              cpu: "100m"
            requests:
              cpu: "50m"
          ports:
          - containerPort: 8080
    size: 4
    workerTemplate:
      spec:
        containers:
        - name: nginx
          image: nginx:1.14.2
          resources:
            limits:
              cpu: "100m"
            requests:
              cpu: "50m"
          ports:
          - containerPort: 8080
```

Issue: 
Pods don't run properly
```
> k get pods
NAME                                 READY   STATUS            RESTARTS   AGE
leaderworkerset-multi-template-0     1/1     Running           0          58s
leaderworkerset-multi-template-0-1   0/1     SchedulingGated   0          58s
leaderworkerset-multi-template-0-2   0/1     SchedulingGated   0          58s
leaderworkerset-multi-template-0-3   0/1     SchedulingGated   0          58s
leaderworkerset-multi-template-1     1/1     Running           0          58s
leaderworkerset-multi-template-1-1   0/1     SchedulingGated   0          58s
leaderworkerset-multi-template-1-2   0/1     SchedulingGated   0          58s
leaderworkerset-multi-template-1-3   0/1     SchedulingGated   0          58s
leaderworkerset-multi-template-2     1/1     Running           0          58s
leaderworkerset-multi-template-2-1   0/1     SchedulingGated   0          58s
leaderworkerset-multi-template-2-2   0/1     SchedulingGated   0          58s
leaderworkerset-multi-template-2-3   0/1     SchedulingGated   0          58s
```

Also, workloads look wrong:
```
> k get wl  
NAME                                                     QUEUE        RESERVED IN     ADMITTED   FINISHED   AGE
leaderworkerset-leaderworkerset-multi-template-0-49843   user-queue   cluster-queue   True                  7s
leaderworkerset-leaderworkerset-multi-template-1-0a62f   user-queue   cluster-queue   True                  7s
leaderworkerset-leaderworkerset-multi-template-2-67d82   user-queue   cluster-queue   True                  7s
pod-leaderworkerset-multi-template-0-1-b8d19                                                                7s
pod-leaderworkerset-multi-template-0-1deeb                                                                  7s
pod-leaderworkerset-multi-template-0-2-672ba                                                                7s
pod-leaderworkerset-multi-template-0-3-6a4d3                                                                7s
pod-leaderworkerset-multi-template-1-1-c39e1                                                                7s
pod-leaderworkerset-multi-template-1-2-b8ca2                                                                7s
pod-leaderworkerset-multi-template-1-3-aaf70                                                                7s
pod-leaderworkerset-multi-template-1-9472f                                                                  7s
pod-leaderworkerset-multi-template-2-1-1ec4c                                                                7s
pod-leaderworkerset-multi-template-2-2-e8505                                                                7s
pod-leaderworkerset-multi-template-2-3-8a7dc                                                                7s
pod-leaderworkerset-multi-template-2-b0301                                                                  7s
```

**Anything else we need to know?**:

I also tested without setting queueName, and this is also wrong - the leader pods start bypassing the quota checks.

## Timeline

- 2025-03-27T06:08:30Z · @mimowo labels: added `kind/bug`

### 2025-03-27T06:08:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4804#issuecomment-2756842419)

/assign @mbobrovskyi 
tentatively

- 2025-03-27T06:08:43Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-03-27T15:02:50Z · @mbobrovskyi referenced in PR [#4808](https://github.com/kubernetes-sigs/kueue/pull/4808)
- 2025-03-28T16:29:09Z · @mbobrovskyi referenced in PR [#4824](https://github.com/kubernetes-sigs/kueue/pull/4824)
- 2025-04-07T09:00:54Z · @mimowo referenced in PR [#4876](https://github.com/kubernetes-sigs/kueue/pull/4876)
- 2025-04-11T16:32:45Z · @k8s-ci-robot closed this (completed)
