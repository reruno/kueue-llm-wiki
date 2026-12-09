---
kind: issue
number: 2389
title: "ProvisioningRequestNotSchedulableInNodepool for Pod with Generic Ephemeral Volume"
url: "https://github.com/kubernetes-sigs/kueue/issues/2389"
state: closed
state_reason: completed
author: mruoss
author_association: NONE
created: 2024-06-10T13:52:18Z
updated: 2025-03-06T12:40:00Z
closed: 2024-06-25T21:16:20Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["alculquicondor", "mruoss", "trasc"]
mentioned: ["mruoss"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #2389: ProvisioningRequestNotSchedulableInNodepool for Pod with Generic Ephemeral Volume

## Description

**What happened**:

We are using Kueue with GKE's [Dynamic Workload Scheduler](https://cloud.google.com/kubernetes-engine/docs/how-to/provisioningrequest). It works great but as soon as we try to attach a [generic ephemeral volume](https://cloud.google.com/kubernetes-engine/docs/how-to/provisioningrequest) to the pod, it won't get provisioned anymore.

Workload and a provisioning request are created. However, after a while, the provisioning request is marked as failed. Its status looks as follows. Note the error message `Provisioning Request's pods cannot be scheduled in the nodepool, affected nodepools: **REDACTED_LIST_OF_NODEPOOLS**`. 

```
Status:
  Conditions:
    Last Transition Time:  2024-06-10T11:17:32Z
    Message:               Provisioning Request wasn't accepted.
    Observed Generation:   1
    Reason:                NotAccepted
    Status:                False
    Type:                  Accepted
    Last Transition Time:  2024-06-10T11:17:32Z
    Message:               Provisioning Request wasn't provisioned.
    Observed Generation:   1
    Reason:                NotProvisioned
    Status:                False
    Type:                  Provisioned
    Last Transition Time:  2024-06-10T11:19:32Z
    Message:               Provisioning Request's pods cannot be scheduled in the nodepool, affected nodepools: **REDACTED_LIST_OF_NODEPOOLS**
    Observed Generation:   1
    Reason:                ProvisioningRequestNotSchedulableInNodepool
    Status:                True
    Type:                  Failed
Events:                    <none>
```

**What you expected to happen**:

If I remove the volume or create a PVC and replace the volume declaration with something like the following, a node gets provisioned and the pod gets scheduled. I would expect the same behaviour for pods with generic ephemeral volumes.

```yaml
volumes:
  - name: tmp-fs
    persistentVolumeClaim:
      claimName: myclaim
```

**How to reproduce it (as minimally and precisely as possible)**:

This is the Pod we're trying to get scheduled on a fresh `nvidia-l4` machine:

```yml
apiVersion: v1
kind: Pod
metadata:
  labels:
    kueue.x-k8s.io/queue-name: dws-local-queue
  name: kueue-test
  namespace: development
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: cloud.google.com/gke-accelerator
            operator: In
            values:
            - nvidia-l4
  containers:
  - name: main-container
    image: ubuntu:latest
    command: [ "/bin/bash", "-c", "--" ]
    args: [ "while true; do sleep 30; done;" ]
    resources:
      limits:
        cpu: "4"
        memory: 32Gi
        nvidia.com/gpu: "1"
      requests:
        cpu: "4"
        memory: 32Gi
        nvidia.com/gpu: "1"
    volumeMounts:
    - mountPath: /tmp
      name: tmp-fs
  tolerations:
  - effect: NoSchedule
    key: nvidia.com/gpu
    operator: Exists
  - effect: NoSchedule
    key: cloud.google.com/gke-queued
    operator: Equal
    value: "true"
  volumes:
  - name: tmp-fs
    ephemeral:
      volumeClaimTemplate:
        spec:
          accessModes:
          - ReadWriteOnce
          resources:
            requests:
              storage: 32Gi
          storageClassName: my-job-ephemeral-storage
          volumeMode: Filesystem
```

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`): `v1.29.4-gke.1043002`
- Kueue version (use `git describe --tags --dirty --always`): `v0.6.2`
- Cloud provider or hardware configuration: 
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-06-10T13:52:18Z · @mruoss labels: added `kind/bug`

### 2024-06-11T06:17:30Z · @trasc commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2389#issuecomment-2159882750)

This looks to be related to [cluster-autoscaler/provisioningrequest](https://github.com/kubernetes/autoscaler/tree/master/cluster-autoscaler/provisioningrequest).

- 2024-06-11T11:27:30Z · @mruoss referenced in kubernetes/autoscaler issue [#6710](https://github.com/kubernetes/autoscaler/issues/6710)

### 2024-06-25T21:16:16Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2389#issuecomment-2189984200)

Hi @mruoss, indeed Kueue is not responsible for satisfying the ProvisioningRequest.

In addition to the issue in cluster-autoscaler, I would suggest you reach out to your Google Cloud representative to file a feature request.

/close

- 2024-06-25T21:16:20Z · @k8s-ci-robot closed this (completed)
- 2024-06-25T21:16:21Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2389#issuecomment-2189984311)
- 2024-10-02T13:58:54Z · @mruoss referenced in kubernetes/autoscaler issue [#7321](https://github.com/kubernetes/autoscaler/issues/7321)

### 2025-03-06T12:39:59Z · @mruoss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2389#issuecomment-2703736315)

Some additional info: Here's the storageClass resource:

```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: my-job-ephemeral-storage
allowVolumeExpansion: true
parameters:
  type: pd-ssd
  csi.storage.k8s.io/fstype: ext4
provisioner: pd.csi.storage.gke.io
reclaimPolicy: Delete
volumeBindingMode: WaitForFirstConsumer
```
