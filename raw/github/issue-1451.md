---
kind: issue
number: 1451
title: "Unable to delete pod group before admission"
url: "https://github.com/kubernetes-sigs/kueue/issues/1451"
state: closed
state_reason: completed
author: achernevskii
author_association: NONE
created: 2023-12-13T21:03:38Z
updated: 2024-03-08T15:37:14Z
closed: 2024-03-08T15:36:52Z
labels: ["kind/bug"]
milestone: null
assignees: ["alculquicondor"]
participants: ["achernevskii", "alculquicondor"]
mentioned: ["achernevskii", "alculquicondor"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1573]
reactions: 0
comments: 6
---

# Issue #1451: Unable to delete pod group before admission

## Description

**What happened**:

If I create 3 pods for a pod group of size 4 and then decide to delete it, there's no way for me to manually delete pods in the group, since all of the pods contain the finalizer.

**What you expected to happen**:

If all of the pods in the group have a deletion timestamp, the group is not finished, and there's no related workload, the pods should be finalized.

**How to reproduce it (as minimally and precisely as possible)**:

1. Create 3 pods with `kueue.x-k8s.io/pod-group-total-count=4`:
   ```yaml
   apiVersion: v1
   kind: Pod
   metadata:
     generateName: kueue-sleep-
     annotations:
       kueue.x-k8s.io/pod-group-total-count: "4"
     labels:
       kueue.x-k8s.io/queue-name: user-queue
       kueue.x-k8s.io/pod-group-name: example-group
   spec:
     containers:
       - name: sleep
          image: busybox
          command:
           - sleep
         args:
           - 5m
         resources:
           requests:
             cpu: 1m
   ```

2. Delete all pods in the group:
   ```
   kubectl delete -l kueue.x-k8s.io/pod-group-name=example-group -n default
   ```

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`): v1.28.3
- Kueue version (use `git describe --tags --dirty --always`): 
- Cloud provider or hardware configuration: 
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2023-12-13T21:03:38Z · @achernevskii labels: added `kind/bug`

### 2023-12-13T21:03:50Z · @achernevskii commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1451#issuecomment-1854697272)

cc @alculquicondor

### 2023-12-13T21:13:33Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1451#issuecomment-1854709236)

I think if a Pod is deleted before the number of pods equals the group size and a Workload doesn't exist, we might be ok finalizing it.

### 2023-12-14T02:35:16Z · @achernevskii commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1451#issuecomment-1855016151)

/assign

- 2023-12-14T02:35:18Z · @k8s-ci-robot assigned @achernevskii
- 2024-03-08T15:36:35Z · @alculquicondor referenced in PR [#1573](https://github.com/kubernetes-sigs/kueue/pull/1573)

### 2024-03-08T15:36:48Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1451#issuecomment-1985910352)

/close

Fixed by https://github.com/kubernetes-sigs/kueue/pull/1573

- 2024-03-08T15:36:52Z · @k8s-ci-robot closed this (completed)
- 2024-03-08T15:36:53Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1451#issuecomment-1985910484)

### 2024-03-08T15:37:11Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1451#issuecomment-1985911009)

/unassign @achernevskii 
/assign

- 2024-03-08T15:37:13Z · @k8s-ci-robot unassigned @achernevskii
- 2024-03-08T15:37:14Z · @k8s-ci-robot assigned @alculquicondor
