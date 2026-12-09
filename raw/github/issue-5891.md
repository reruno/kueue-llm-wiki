---
kind: issue
number: 5891
title: "MultiKueue the admission check remains Pending and workload is not Admitted for Pod integration"
url: "https://github.com/kubernetes-sigs/kueue/issues/5891"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-07-07T11:30:27Z
updated: 2025-12-16T16:14:11Z
closed: 2025-12-16T16:14:11Z
labels: ["kind/bug"]
milestone: null
assignees: ["IrvingMg"]
participants: ["amy", "IrvingMg", "mimowo"]
mentioned: ["bobbins228", "mbobrovskyi", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8189]
reactions: 0
comments: 4
---

# Issue #5891: MultiKueue the admission check remains Pending and workload is not Admitted for Pod integration

## Description

**What happened**:

When using Pod groups with MultiKueue the admission check remains "Pending", and the workload does not get the "Admitted" condition.

This misleading for cluster admins, because it does not show the workload as "Admitted". 

```
NAME                                    QUEUE        RESERVED IN     ADMITTED   FINISHED   AGE
workload.kueue.x-k8s.io/sample-group1   user-queue   cluster-queue              True       5m52s
workload.kueue.x-k8s.io/sample-group2   user-queue   cluster-queue              True       5m42s
```

This also means that the metrics for workloads are not accounted correctly (don't count running workloads as admitted). Further, WaitForPodsReady does not work.

**What you expected to happen**:

The workload is marked as "Admitted", and the admission check as "Ready".

**How to reproduce it (as minimally and precisely as possible)**:

1. Setup multikueue environment as https://kueue.sigs.k8s.io/docs/tasks/manage/setup_multikueue/
2. Create a pod group as follows:

```yaml
---
apiVersion: v1
kind: Pod
metadata:
  generateName: sample-leader-
  labels:
    kueue.x-k8s.io/queue-name: user-queue
    kueue.x-k8s.io/pod-group-name: "sample-group1"
  annotations:
    kueue.x-k8s.io/pod-group-total-count: "3"
spec:
  restartPolicy: Never
  containers:
  - name: sleep
    image: busybox
    command: ["sh", "-c", 'echo "hello world from the leader pod" && sleep 60']
    resources:
      requests:
        cpu: 1
        memory: "1Gi"
---
apiVersion: v1
kind: Pod
metadata:
  generateName: sample-worker1-
  labels:
    kueue.x-k8s.io/queue-name: user-queue
    kueue.x-k8s.io/pod-group-name: "sample-group1"
  annotations:
    kueue.x-k8s.io/pod-group-total-count: "3"
spec:
  restartPolicy: Never
  containers:
  - name: sleep
    image: busybox
    command: ["sh", "-c", 'echo "hello world from the worker pod" && sleep 60']
    resources:
      requests:
        cpu: 1
        memory: "1Gi"
---
apiVersion: v1
kind: Pod
metadata:
  generateName: sample-worker2-
  labels:
    kueue.x-k8s.io/queue-name: user-queue
    kueue.x-k8s.io/pod-group-name: "sample-group1"
  annotations:
    kueue.x-k8s.io/pod-group-total-count: "3"
spec:
  restartPolicy: Never
  containers:
  - name: sleep
    image: busybox
    command: ["sh", "-c", 'echo "hello world from the worker pod" && sleep 60']
    resources:
      requests:
        cpu: 1
        memory: "1Gi"
```

**Anything else we need to know?**:

The culprit is here: https://github.com/kubernetes-sigs/kueue/blob/d15581acbb5ebb10de1db19f4bec4495c022d3e1/pkg/controller/jobs/pod/pod_multikueue_adapter.go#L90

This is probably not marked as false, because otherwise, when the workload was admitted, the Pod scheduling gate is removed.

One potential solution should be to just skip deleting the feature gate in the pod_controller code https://github.com/kubernetes-sigs/kueue/blob/d15581acbb5ebb10de1db19f4bec4495c022d3e1/pkg/controller/jobs/pod/pod_controller.go#L1373 when the workload has a multiKueue Admission check in its status.

Alternatively we could introduce a dedicated scheduling gate, such as "multikueue", but this seems more involving and not necessary.

## Timeline

- 2025-07-07T11:30:29Z · @mimowo labels: added `kind/bug`

### 2025-07-07T11:30:50Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5891#issuecomment-3044601563)

cc @tenzen-y @mwysokin @mbobrovskyi @Bobbins228

### 2025-07-16T16:38:08Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5891#issuecomment-3079404945)

/assign

- 2025-07-16T16:38:09Z · @k8s-ci-robot assigned @amy

### 2025-09-12T15:33:54Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5891#issuecomment-3285747622)

/unassign

- 2025-09-12T15:33:56Z · @k8s-ci-robot unassigned @amy

### 2025-12-05T09:16:06Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5891#issuecomment-3615950736)

/assign

- 2025-12-05T09:16:08Z · @k8s-ci-robot assigned @IrvingMg
- 2025-12-11T18:14:37Z · @IrvingMg referenced in PR [#8189](https://github.com/kubernetes-sigs/kueue/pull/8189)
- 2025-12-16T16:14:11Z · @k8s-ci-robot closed this (completed)
- 2025-12-17T09:47:20Z · @IrvingMg referenced in PR [#8295](https://github.com/kubernetes-sigs/kueue/pull/8295)
