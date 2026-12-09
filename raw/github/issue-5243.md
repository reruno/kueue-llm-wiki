---
kind: issue
number: 5243
title: "TAS: Resource Fragmentation Causing Admitted/Unschedulable Workload Despite Hostname Level Tag"
url: "https://github.com/kubernetes-sigs/kueue/issues/5243"
state: closed
state_reason: completed
author: "saad-essential"
author_association: NONE
created: 2025-05-13T22:14:11Z
updated: 2025-12-01T11:32:29Z
closed: 2025-12-01T11:32:29Z
labels: ["kind/bug"]
milestone: null
assignees: ["mykysha", "IrvingMg"]
participants: ["amy", "gabesaba", "IrvingMg", "mimowo", "mykysha", "PBundyra", "saad-essential", "tenzen-y"]
mentioned: ["gabesaba", "irvingmg", "mszadkow", "mykysha", "pbundyra", "saad-essential", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7991]
reactions: 0
comments: 10
---

# Issue #5243: TAS: Resource Fragmentation Causing Admitted/Unschedulable Workload Despite Hostname Level Tag

## Description

**What happened**: At a high level, despite having `podset-preferred-topology` at `kubernetes.io/hostname` for my PodSet's, I was able to have a high-priority full-node Workload admitted when it is impossible for it to be scheduled on any node. 

Specifically:
1. Our cluster has 4 nodes, each with 8 GPU's. Our resourceFlavor tracks GPU resources, and has a topology defined below.
2. I scheduled 6 high-priority Workload's on each Node, where each Workload needs 1 GPU.
3. I also scheduled 8 low-priority Workload's. Because each of our 4 nodes had 2 GPU's free after Step 2, these Workload's were evenly divided across the nodes (2 low-priority Workload's on each of the 4 nodes)
4. I then scheduled 1 high-priority Workload that needs 8 GPU's. I soon saw the 8 pods running low-priority Workloads get Terminated. The high-priority Workload was then admitted, and I see a pod needing 8 GPU's stuck in Pending state.. Because the 8 freed GPU's from pre-emption were distributed across multiple nodes, the high-priority pod can not be scheduled.
5. I then scheduled 1 high-priority Workload that needs 1 GPU. This Workload cannot get admitted, even though technically my farm has 8 GPU's completely idle. The high-priority Workload scheduled in Step 4 is blocking everything below.

**What you expected to happen**:
I expected the Workload scheduled in Step 4 to not be admitted into the queue since I thought Topology Aware Scheduling takes into account the hosts that the pods are getting evicted from.

**How to reproduce it (as minimally and precisely as possible)**:
Repeat Steps 1-5 mentioned above.

**Anything else we need to know?**:
Below are some of my k8s YAML's, let me know if you need more. 

_Topology YAML_
```
apiVersion: kueue.x-k8s.io/v1alpha1
kind: Topology
metadata:
  name: "amd-topology"
spec:
  levels:
  - nodeLabel: "kubernetes.io/hostname"
```

_ResourceFlavor YAML_
```
apiVersion: kueue.x-k8s.io/v1beta1
kind: ResourceFlavor
metadata:
  name: infra-test
spec:
  nodeLabels:
    kueue-pool: infra-test
    amd.com/gpu: mi300x
    amd.com/gpu-count: "8"
    amd.com/gpu-memory: "192Gi"
  topologyName: amd-topology
```

**Environment**:
- Kubernetes version (use `kubectl version`):
```
> kubectl version
Client Version: v1.31.6-dispatcher
Kustomize Version: v5.4.2
Server Version: v1.31.5+rke2r1
```
- Kueue version (use `git describe --tags --dirty --always`):
```
> kubectl describe pod kueue-controller-manager-7fc9b7b4d4-2kkt5 -n kueue-system | grep registry.k8s.io/kueue/kueue
    Image:         registry.k8s.io/kueue/kueue:v0.10.0
```

## Timeline

- 2025-05-13T22:14:13Z · @saad-essential labels: added `kind/bug`

### 2025-05-14T12:45:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5243#issuecomment-2880099013)

@IrvingMg @vladikkuzn @mykysha @mszadkow ptal if you have cycles
cc @PBundyra

### 2025-05-15T13:49:43Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5243#issuecomment-2883888945)

Hi @saad-essential, can you try using `podset-required-topology`
https://kueue.sigs.k8s.io/docs/concepts/topology_aware_scheduling/#user-facing-apis

### 2025-05-15T14:58:07Z · @saad-essential commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5243#issuecomment-2884145544)

Hi @gabesaba, yes I tested using `podset-required-topology` and I get the exact same result:
```
annotations:
                kueue.x-k8s.io/podset-required-topology: "kubernetes.io/hostname"
```

### 2025-05-15T15:22:59Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5243#issuecomment-2884227646)

We introduced the `TASProfileLeastFreeCapacity` in v0.11. So, could you try the same TAS annotations in Kueue v0.11?

### 2025-05-15T15:24:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5243#issuecomment-2884232736)

Also, could you share the logs using V(3) logging (probably grepped by the workload in question)?

### 2025-05-20T08:37:29Z · @mykysha commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5243#issuecomment-2893476439)

/assign

- 2025-05-20T08:37:31Z · @k8s-ci-robot assigned @mykysha

### 2025-05-21T08:43:11Z · @PBundyra commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5243#issuecomment-2897117690)

@saad-essential Can you try the latest version of Kueue and see if the error persists?

### 2025-05-21T08:48:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5243#issuecomment-2897132342)

@saad-essential please also share, if possible, the yamls we could use to repro the issue (CQ, RF, Topology, Jobs). Ofc strip any  sensitive info.

- 2025-07-30T11:05:51Z · @gabesaba referenced in PR [#6214](https://github.com/kubernetes-sigs/kueue/pull/6214)

### 2025-07-30T16:31:50Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5243#issuecomment-3137056053)

Hello! @gabesaba mentioned my integration test was similar to this issue: https://github.com/kubernetes-sigs/kueue/pull/6214

Floating it up in case y'all would like to use it to either repro or close this issue.

### 2025-10-02T08:44:56Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5243#issuecomment-3359916095)

/assign

- 2025-10-02T08:44:57Z · @k8s-ci-robot assigned @IrvingMg
- 2025-11-28T10:47:20Z · @IrvingMg referenced in PR [#7991](https://github.com/kubernetes-sigs/kueue/pull/7991)
- 2025-12-01T11:32:29Z · @k8s-ci-robot closed this (completed)
