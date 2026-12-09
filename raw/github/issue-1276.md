---
kind: issue
number: 1276
title: "[Job] Job could not borrow quota from the next Flavor"
url: "https://github.com/kubernetes-sigs/kueue/issues/1276"
state: closed
state_reason: completed
author: "B1F030"
author_association: MEMBER
created: 2023-10-27T10:24:36Z
updated: 2023-10-30T02:47:33Z
closed: 2023-10-30T02:47:33Z
labels: ["kind/bug", "triage/needs-information"]
milestone: null
assignees: []
participants: ["alculquicondor", "B1F030"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #1276: [Job] Job could not borrow quota from the next Flavor

## Description

**What happened**:
![image](https://github.com/kubernetes-sigs/kueue/assets/77265354/ffa6aa27-7337-44d0-8271-718cfa957499)
When there is not enough nominal quota of resources in a ResourceFlavor, the incoming Workload could not borrow quota in the ClusterQueue or Cohort.

**What you expected to happen**:
The incoming Workload should borrow quota and turn to Running.

**How to reproduce it (as minimally and precisely as possible)**:
Here is my clusterQueue yaml:
```
apiVersion: kueue.x-k8s.io/v1beta1
kind: ClusterQueue
metadata:
  name: "flavor-fungibility-cq"
spec:
  namespaceSelector: {} # match all.
  resourceGroups:
  - coveredResources: ["cpu", "memory"]
    flavors:
    - name: "x86"
      resources:
      - name: "cpu"
        nominalQuota: 500m
      - name: "memory"
        nominalQuota: 2Gi
    - name: "arm"
      resources:
      - name: "cpu"
        nominalQuota: 500m
      - name: "memory"
        nominalQuota: 2Gi
  flavorFungibility:
    whenCanBorrow: TryNextFlavor
    whenCanPreempt: Preempt
```
and my job yaml:
```
apiVersion: batch/v1
kind: Job
metadata:
  generateName: sample-job-
  labels:
    kueue.x-k8s.io/queue-name: flavor-fungibility-queue
spec:
  suspend: true
  template:
    spec:
      containers:
      - name: dummy-job
        image: gcr.io/k8s-staging-perf-tests/sleep:latest
        imagePullPolicy: IfNotPresent
        args: ["60s"]
        resources:
          requests:
            cpu: 500m
            memory: "500Mi"
      restartPolicy: Never
```

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
Client Version: v1.26.0
Kustomize Version: v4.5.7
Server Version: v1.26.0
- Kueue version (use `git describe --tags --dirty --always`):
v0.5.0
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
manifests.yaml
- Others:

## Timeline

- 2023-10-27T10:24:36Z · @B1F030 labels: added `kind/bug`

### 2023-10-27T13:39:54Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1276#issuecomment-1782939201)

I don't see a cohort defined for this ClusterQueue. And do you have a 2nd ClusterQueue?

### 2023-10-27T13:40:05Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1276#issuecomment-1782939476)

/triage needs-information

- 2023-10-27T13:40:06Z · @k8s-ci-robot labels: added `triage/needs-information`

### 2023-10-28T05:55:31Z · @B1F030 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1276#issuecomment-1783714186)

Thanks! I thought this "borrowing" can happen in one ClusterQueue without cohort...
Now I tried this on two ClusterQueue within one cohort, and it works!
By the way i can paste my yaml on, in case somebody else meet this situation as i do.

### 2023-10-28T05:58:55Z · @B1F030 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1276#issuecomment-1783714838)

`# cat arch-arm-cq.yaml`
```
apiVersion: kueue.x-k8s.io/v1beta1
kind: ClusterQueue
metadata:
  name: "arch-arm-cq"
spec:
  namespaceSelector: {} # match all.
  cohort: "arch"
  resourceGroups:
  - coveredResources: ["cpu", "memory"]
    flavors:
    - name: "arm"
      resources:
      - name: "cpu"
        nominalQuota: 500m
        borrowingLimit: 500m
      - name: "memory"
        nominalQuota: 2Gi
        borrowingLimit: 2Gi
    - name: "x86"
      resources:
      - name: "cpu"
        nominalQuota: 500m
        borrowingLimit: 500m
      - name: "memory"
        nominalQuota: 2Gi
        borrowingLimit: 2Gi
  flavorFungibility:
    whenCanBorrow: TryNextFlavor
    whenCanPreempt: Preempt
```
`# cat arch-x86-cq.yaml`
```
apiVersion: kueue.x-k8s.io/v1beta1
kind: ClusterQueue
metadata:
  name: "arch-x86-cq"
spec:
  namespaceSelector: {} # match all.
  cohort: "arch"
  resourceGroups:
  - coveredResources: ["cpu", "memory"]
    flavors:
    - name: "x86"
      resources:
      - name: "cpu"
        nominalQuota: 500m
        borrowingLimit: 500m
      - name: "memory"
        nominalQuota: 2Gi
        borrowingLimit: 2Gi
    - name: "arm"
      resources:
      - name: "cpu"
        nominalQuota: 500m
        borrowingLimit: 500m
      - name: "memory"
        nominalQuota: 2Gi
        borrowingLimit: 2Gi
  flavorFungibility:
    whenCanBorrow: TryNextFlavor
    whenCanPreempt: Preempt
```
`# cat sample-job.yaml `
```
apiVersion: batch/v1
kind: Job
metadata:
  generateName: sample-job-
  labels:
    kueue.x-k8s.io/queue-name: arch-arm-queue
spec:
  suspend: true
  template:
    spec:
      containers:
      - name: dummy-job
        image: gcr.io/k8s-staging-perf-tests/sleep:latest
        imagePullPolicy: IfNotPresent
        args: ["60s"]
        resources:
          requests:
            cpu: 500m
            memory: "100Mi"
      restartPolicy: Never
```

### 2023-10-28T06:03:14Z · @B1F030 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1276#issuecomment-1783715634)

![16984723334843](https://github.com/kubernetes-sigs/kueue/assets/77265354/2431c4c2-3e3f-4757-ae5f-7cdb251585d4)
It works now, with correct yaml, Job can borrow quota from the next Flavor.
Thanks again for inspiring me! I think this issue has been resolved, can be closed anytime.

- 2023-10-30T02:47:33Z · @B1F030 closed this (completed)
- 2024-02-04T03:20:18Z · @B1F030 referenced in kubernetes/org issue [#4732](https://github.com/kubernetes/org/issues/4732)
