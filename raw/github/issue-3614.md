---
kind: issue
number: 3614
title: "TAS: Updates or deletion of Topology is not reflected in TAS cache resulting in wrong admission"
url: "https://github.com/kubernetes-sigs/kueue/issues/3614"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-11-22T08:26:47Z
updated: 2024-11-26T11:18:59Z
closed: 2024-11-26T11:18:59Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3615]
reactions: 0
comments: 2
---

# Issue #3614: TAS: Updates or deletion of Topology is not reflected in TAS cache resulting in wrong admission

## Description

**What happened**:

The updates to the TAS topology object are not tracked by the resource_flavor controller.
As a consequence:
- after deletion of the topology workloads continue to be admitted
- after mutating the topology workloads are admitted using the old topology

**What you expected to happen**:

Updates or deletion to the Topology object are observed and reflected by changing the cache status

Fixing both scenarios can be separate PRs (probably preferred). I think we can cover the scenarios at the integration test level (since we don't need to create pods as in e2e).

**How to reproduce it (as minimally and precisely as possible)**:

Scenario 1 (for deletion): 
create the TAS structure 

```
apiVersion: kueue.x-k8s.io/v1alpha1
kind: Topology
metadata:
  name: "gke-default"
spec:
  levels:
  - nodeLabel: "kubernetes.io/hostname"
---
kind: ResourceFlavor
apiVersion: kueue.x-k8s.io/v1beta1
metadata:
  name: "tas-flavor"
spec:
  nodeLabels:
    kubernetes.io/os: "linux"
    #    cloud.google.com/gke-nodepool: "tas-node-pool"
  topologyName: "gke-default"
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: ClusterQueue
metadata:
  name: "tas-cluster-queue"
spec:
  namespaceSelector: {} # match all.
  resourceGroups:
  - coveredResources: ["cpu", "memory"]
    flavors:
    - name: "tas-flavor"
      resources:
      - name: "cpu"
        nominalQuota: 200 
      - name: "memory"
        nominalQuota: 200Gi
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: LocalQueue
metadata:
  namespace: "default"
  name: "tas-user-queue"
spec:
  clusterQueue: "tas-cluster-queue"
```
2. delete the topology
3. create a workload like this 

```
apiVersion: batch/v1
kind: Job 
metadata:
  generateName: tas-sample-small-required-host-
  labels:
    kueue.x-k8s.io/queue-name: tas-user-queue
spec:
  parallelism: 1
  completions: 1
  completionMode: Indexed
  template:
    metadata:
      annotations:
        kueue.x-k8s.io/podset-required-topology: "kubernetes.io/hostname"
    spec:
      containers:
      - name: dummy-job
        image: gcr.io/k8s-staging-perf-tests/sleep:v0.1.0
        args: ["1800s"]
        resources:
          requests:
            cpu: "1" 
            memory: "200Mi"
      restartPolicy: Never
```
issue: the workload gets admitted

**Scenario 2:** 

2. instead of deleting the topology in (2.) change the level label to some non-existing
3. create the same workload - workload gets admitted

## Timeline

- 2024-11-22T08:26:47Z · @mimowo labels: added `kind/bug`

### 2024-11-22T08:27:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3614#issuecomment-2493160384)

/assign @mbobrovskyi 
cc @PBundyra

- 2024-11-22T08:27:09Z · @k8s-ci-robot assigned @mbobrovskyi

### 2024-11-22T08:29:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3614#issuecomment-2493166154)

I think we need to start watching for updates to the Topology objects similarly as we watch Nodes, and we need indexer to quickly find what are the ResourceFlavor objects affected by Topology change (and reconcile them). The Reconcile function itself also needs fixes.

- 2024-11-22T13:34:55Z · @mbobrovskyi referenced in PR [#3615](https://github.com/kubernetes-sigs/kueue/pull/3615)
- 2024-11-26T08:04:47Z · @mimowo referenced in PR [#3641](https://github.com/kubernetes-sigs/kueue/pull/3641)
- 2024-11-26T11:18:59Z · @k8s-ci-robot closed this (completed)
- 2024-12-04T10:40:15Z · @mimowo referenced in issue [#3733](https://github.com/kubernetes-sigs/kueue/issues/3733)
