---
kind: issue
number: 1503
title: "Support Kubeflow Jobs type for resource quota reclaim"
url: "https://github.com/kubernetes-sigs/kueue/issues/1503"
state: closed
state_reason: completed
author: "panpan0000"
author_association: MEMBER
created: 2023-12-21T08:57:16Z
updated: 2023-12-29T08:29:21Z
closed: 2023-12-27T13:27:53Z
labels: ["kind/support"]
milestone: null
assignees: []
participants: ["anishasthana", "B1F030", "kerthcet", "panpan0000", "tenzen-y"]
mentioned: ["b1f030", "kerthcet", "panpan0000", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 10
---

# Issue #1503: Support Kubeflow Jobs type for resource quota reclaim

## Description

**What would you like to be added**:

reclaim the resource quota when kubeflow jobs(PytorchJob, TFJobs...etc) completed.
so far, when the Job CRD existing while the pod completed, the queue's flavorUsage will still be occupied , and stop incoming pods/jobs . 

```
#(1) show queue usage before job running 
kubectl  get localqueue -o yaml
    flavorUsage:
    - name: default-flavor
      resources:
      - name: cpu
        total: "1"
      - name: memory
        total: 2Gi
      - name: nvidia.com/gpu
        total: "1"

#(2) run a Pytorchjob with 3 pods which sleep for 1s, requesting 4c-2g-1GPU for each.
 kubectl  get po  -w
NAME                 READY   STATUS      RESTARTS   AGE
job-sleep-master-0   0/1     Completed   0          14s
job-sleep-worker-0   0/1     Completed   0          16s
job-sleep-worker-1   0/1     Completed   0          15s

 kubectl  get pytorchjob
NAME        STATE       AGE
job-sleep   Succeeded   4m32s

#(3)show queue usage again after job completed 
kubectl  get localqueue -o yaml
    flavorUsage:
    - name: default-flavor
      resources:
      - name: cpu
        total: "13"
      - name: memory
        total: 8Gi
      - name: nvidia.com/gpu
        total: "4"

```

**Why is this needed**:

it makes no sense to kill the xxjob right after finish, we still need the Pytorchjob CRD for some reason.
but kueue should reclaim the resource to reduce the `flavorUsage` after job completed.

relevant issue : https://github.com/kubernetes-sigs/kueue/issues/1149

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-12-21T08:57:16Z · @panpan0000 labels: added `kind/feature`

### 2023-12-21T09:29:36Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1503#issuecomment-1865933999)

cc @kerthcet  @B1F030

### 2023-12-21T14:39:40Z · @anishasthana commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1503#issuecomment-1866388548)

@panpan0000 Do you have a sample job CR I could use for testing? I'd be happy to take a stab at this.

### 2023-12-22T02:11:17Z · @panpan0000 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1503#issuecomment-1867143528)

it's very easy to reproduce the issue but requires training-operator from kubeflow instsalled:
```
apiVersion: kubeflow.org/v1
kind: PyTorchJob
metadata:
  annotations:
  labels:
    kueue.x-k8s.io/queue-name: $YOUR_LOCAL_QUEUE_NAME_HERE
  name: echo-job
  namespace: default
spec:
  pytorchReplicaSpecs:
    Worker:
      replicas: 3
      template:
        metadata: {}
        spec:
          containers:
          - command: ["sleep", "1"]
            image: python:3.12.0
            name: pytorch
            resources:
              limits:
                cpu: "1"
                memory: 1Gi
                nvidia.com/gpu: 1
              requests:
                cpu: "1"
                memory: 1Gi
                nvidia.com/gpu: 1
  runPolicy:
    suspend: false
```

### 2023-12-22T05:09:49Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1503#issuecomment-1867247294)

@panpan0000 I could not reproduce this issue. How to install kueue and training-operator? Also, which versions do you use kueue, training-operator, and kubernetes?

### 2023-12-27T08:53:34Z · @panpan0000 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1503#issuecomment-1870087567)

kueue 0.5.1
training-operator: v1.7.0
k8s: v1.27.5

### 2023-12-27T09:01:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1503#issuecomment-1870093594)

> kueue 0.5.1 training-operator: v1.7.0 k8s: v1.27.5

Also, how did you install those components? Could you provide reproducing steps?

### 2023-12-27T13:27:53Z · @panpan0000 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1503#issuecomment-1870307358)

It's wired ... I just tried again the issue gone ...
maybe I was using kueue 0.5.0 at that time...
sorry for the confusion. I will reopen if the issue happen again.....

sorry again @tenzen-y

- 2023-12-27T13:27:53Z · @panpan0000 closed this (completed)

### 2023-12-27T14:04:48Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1503#issuecomment-1870336511)

> It's wired ... I just tried again the issue gone ... maybe I was using kueue 0.5.0 at that time... sorry for the confusion. I will reopen if the issue happen again.....
> 
> sorry again @tenzen-y

No problem :)

/remove-kind feature
/kind support

- 2023-12-27T14:04:50Z · @k8s-ci-robot labels: added `kind/support`; removed `kind/feature`

### 2023-12-29T08:27:41Z · @B1F030 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1503#issuecomment-1871835963)

I tried in kubernetes `v1.27.3`
To install kubeflow:
`kubectl apply -k "github.com/kubeflow/training-operator/manifests/overlays/standalone"`
Under both kueue `v0.5.0` and `v0.5.1`, I fail to reproduce it, the resource quota reclaim works well.
Maybe this situation is caused by other configuration, so I'm going to just record this process here.

### 2023-12-29T08:29:20Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1503#issuecomment-1871836820)

> I tried in kubernetes `v1.27.3` To install kubeflow: `kubectl apply -k "github.com/kubeflow/training-operator/manifests/overlays/standalone"` Under both kueue `v0.5.0` and `v0.5.1`, I fail to reproduce it, the resource quota reclaim works well. Maybe this situation is caused by other configuration, so I'm going to just record this process here.

It's a great recording :) Thanks.

- 2024-02-04T03:20:18Z · @B1F030 referenced in kubernetes/org issue [#4732](https://github.com/kubernetes/org/issues/4732)
