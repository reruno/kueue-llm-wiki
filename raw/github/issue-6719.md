---
kind: issue
number: 6719
title: "Modified resource activates deactivated Workload"
url: "https://github.com/kubernetes-sigs/kueue/issues/6719"
state: closed
state_reason: completed
author: sutaakar
author_association: NONE
created: 2025-09-03T17:44:13Z
updated: 2026-01-05T15:06:41Z
closed: 2026-01-05T15:06:41Z
labels: ["kind/bug", "lifecycle/stale"]
milestone: null
assignees: []
participants: ["mimowo", "sutaakar"]
mentioned: ["olekzabl", "singularity23x0"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8424]
reactions: 1
comments: 4
---

# Issue #6719: Modified resource activates deactivated Workload

## Description

**What happened**:
I have created PyTorchJob CR managed by Kueue, stopped the training by setting corresponding Workload `.spec.active` flag to `false`. However when I modified the PyTorchJob then corresponding Workload gets activated again.

**What you expected to happen**:
I was expecting Workload related to modified PyTorchJob to stay deactivated.

**How to reproduce it (as minimally and precisely as possible)**:
Install latest Training operator : `kubectl apply --server-side -k "github.com/kubeflow/training-operator.git/manifests/overlays/standalone?ref=v1.9.3"`
Setup sample Kueue resources:
```
apiVersion: kueue.x-k8s.io/v1beta1
kind: ResourceFlavor
metadata:
  name: default-flavor
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: ClusterQueue
metadata:
  name: "cluster-queue"
spec:
  namespaceSelector: {} # match all.
  resourceGroups:
  - coveredResources: ["cpu", "memory", "pods"]
    flavors:
    - name: "default-flavor"
      resources:
      - name: "cpu"
        nominalQuota: 9
      - name: "memory"
        nominalQuota: 36Gi
      - name: "pods"
        nominalQuota: 5
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: LocalQueue
metadata:
  name: lq
spec:
  clusterQueue: cluster-queue 
```

Create sample PyTorchJob:
```
apiVersion: "kubeflow.org/v1"
kind: "PyTorchJob"
metadata:
  name: "pytorch-sleep-job-small"
  labels:
    kueue.x-k8s.io/queue-name: lq
spec:
  pytorchReplicaSpecs:
    Worker:
      replicas: 1
      restartPolicy: OnFailure
      template:
        spec:
          containers:
            - name: pytorch
              image: python:3.9-alpine
              command:
                - "python"
                - "-c"
                - "import time; print('Container started with small image, sleeping for 60s...'); time.sleep(60); print('Done sleeping.')"
```

Once corresponding training Pod starts stop the corresponding Workload:
```
for wl in $(kubectl get workload -n default -o jsonpath='{.items[*].metadata.name}'); do kubectl patch workload $wl -n default --type merge -p '{"spec":{"active":false}}'; done
```

Scale PyTorchJob:
```
kubectl patch pytorchjob pytorch-sleep-job-small --type merge -p '{"spec":{"pytorchReplicaSpecs":{"Worker":{"replicas":2}}}}'
```

Workload gets activated again.

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`): v1.32.2
- Kueue version (use `git describe --tags --dirty --always`): v0.13.3
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`): Fedora 42
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-09-03T17:44:15Z · @sutaakar labels: added `kind/bug`

### 2025-09-03T17:54:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6719#issuecomment-3250213159)

Thanks for reporting

- 2025-12-02T17:59:26Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6719#issuecomment-3603305124)
- 2025-12-02T17:59:29Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-12-10T12:20:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6719#issuecomment-3636822498)

It seems this is likely fixed by https://github.com/kubernetes-sigs/kueue/issues/6711

### 2025-12-10T12:21:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6719#issuecomment-3636825413)

wdyt @Singularity23x0 @olekzabl ?

- 2025-12-26T12:03:38Z · @chengjoey referenced in PR [#8424](https://github.com/kubernetes-sigs/kueue/pull/8424)
- 2026-01-05T15:06:41Z · @k8s-ci-robot closed this (completed)
- 2026-01-06T02:24:05Z · @chengjoey referenced in PR [#8445](https://github.com/kubernetes-sigs/kueue/pull/8445)
