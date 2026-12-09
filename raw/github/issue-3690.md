---
kind: issue
number: 3690
title: "Rolling update does not work for StatefulSet integration"
url: "https://github.com/kubernetes-sigs/kueue/issues/3690"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-11-29T13:34:46Z
updated: 2024-12-04T13:43:02Z
closed: 2024-12-04T13:43:02Z
labels: ["kind/bug", "kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["gabesaba", "mbobrovskyi", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3684]
reactions: 1
comments: 4
---

# Issue #3690: Rolling update does not work for StatefulSet integration

## Description

/kind bug
/kind feature

**What happened**:

When doing a rolling update of StatefulSet it gets stuck after stopping the first pod. 

**What you expected to happen**:

The rolling update of STS is supported as this is a common operation for serving workloads.

**How to reproduce it (as minimally and precisely as possible)**:

1. Create the STS as here: 

```yaml
apiVersion: apps/v1
kind: StatefulSet
metadata:
  name: nginx-statefulset
  labels:
    app: nginx
    kueue.x-k8s.io/queue-name: user-queue
spec:
  replicas: 3
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
        - name: nginx
          image: registry.k8s.io/nginx-slim:0.26
          ports:
            - containerPort: 80
          resources:
            requests:
              cpu: "100m"
  serviceName: "nginx"
```

2. trigger STS rolling update with:

```sh
kubectl set image statefulset/nginx-statefulset nginx=registry.k8s.io/nginx-slim:0.27
```
issue: The update gets stuck, and the pods are:
```
> k get pods      
NAME                  READY   STATUS      RESTARTS   AGE
nginx-statefulset-0   1/1     Running     0          3m33s
nginx-statefulset-1   1/1     Running     0          3m30s
nginx-statefulset-2   0/1     Completed   0          3m29s
```

**Anything else we need to know?**:

After deleting the finalizer from `nginx-statefulset-2` pod manually, the STS update is still stuck, the pods:

```
> k get pods                            
NAME                  READY   STATUS            RESTARTS   AGE
nginx-statefulset-0   1/1     Running           0          5m51s
nginx-statefulset-1   1/1     Running           0          5m48s
nginx-statefulset-2   0/1     SchedulingGated   0          3s
```

## Timeline

- 2024-11-29T13:34:46Z · @mimowo labels: added `kind/bug`

### 2024-11-29T13:34:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3690#issuecomment-2507834058)

/assign @mbobrovskyi

- 2024-11-29T13:34:56Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-11-29T13:35:47Z · @mbobrovskyi referenced in PR [#3684](https://github.com/kubernetes-sigs/kueue/pull/3684)

### 2024-11-29T13:37:00Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3690#issuecomment-2507838171)

@mimowo thanks!

- 2024-11-29T13:46:49Z · @mimowo referenced in issue [#3683](https://github.com/kubernetes-sigs/kueue/issues/3683)

### 2024-11-29T13:52:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3690#issuecomment-2507864395)

cc @gabesaba who recently is getting familiar with the inference support

### 2024-11-29T14:47:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3690#issuecomment-2507958135)

/kind feature
I mark it both as bug and feature. As bug, because from the end-user perspective this is a bug, but since the fix requires new API (the serving annotation), I would also call it a feature.

- 2024-11-29T14:47:54Z · @k8s-ci-robot labels: added `kind/feature`
- 2024-11-29T18:03:32Z · @mimowo referenced in PR [#3692](https://github.com/kubernetes-sigs/kueue/pull/3692)
- 2024-12-04T13:43:02Z · @k8s-ci-robot closed this (completed)
