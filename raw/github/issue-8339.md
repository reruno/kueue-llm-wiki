---
kind: issue
number: 8339
title: "[TAS] Kueue tries to move inadmissible workloads to heap too many times upon a node change"
url: "https://github.com/kubernetes-sigs/kueue/issues/8339"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-12-18T16:53:00Z
updated: 2026-01-09T18:53:58Z
closed: 2026-01-09T18:53:58Z
labels: ["kind/bug", "priority/important-soon"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["mimowo", "PBundyra", "sohankunkerkar"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [8441]
reactions: 3
comments: 2
---

# Issue #8339: [TAS] Kueue tries to move inadmissible workloads to heap too many times upon a node change

## Description

**What happened**:
There's a mechanism in TAS that moves inadmissible workloads back to heap if there's some change to a node.
Once triggered, workloads in a whole CQ/Cohort hierarchy are put back at the front of the queue: https://github.com/kubernetes-sigs/kueue/blob/main/pkg/cache/queue/manager.go#L625

However in lines: https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/tas/resource_flavor.go#L183-L190 we trigger this moving for every active CQ.

 **As a result we put back the workloads in a whole hierarchy N times, where N=number of CQ in a hierarchy.** 

**What you expected to happen**:
I expect that putting back workloads happens only once per change of node

**How to reproduce it (as minimally and precisely as possible)**:
Kueue: latest
Kind cluster manifest: `tas-kind-cluster.yaml` from the `hack/` folder
Manifests of the whole hierarchy:

```
apiVersion: kueue.x-k8s.io/v1beta2
kind: Topology
metadata:
  name: "default"
spec:
  levels:
  - nodeLabel: "cloud.provider.com/topology-block"
  - nodeLabel: "kubernetes.io/hostname"
---
kind: ResourceFlavor
apiVersion: kueue.x-k8s.io/v1beta2
metadata:
  name: "tas-flavor"
spec:
  nodeLabels:
    cloud.provider.com/node-group: "tas-group"
  topologyName: "default"
---
apiVersion: kueue.x-k8s.io/v1beta2
kind: ResourceFlavor
metadata:
  name: "default-flavor"
---
apiVersion: kueue.x-k8s.io/v1beta2
kind: ClusterQueue
metadata:
  name: "cq"
spec:
  namespaceSelector: {} # match all.
  cohortName: "root"
  resourceGroups:
  - coveredResources: ["cpu", "memory"]
    flavors:
    - name: "tas-flavor"
      resources:
      - name: "cpu"
        nominalQuota: 9
      - name: "memory"
        nominalQuota: 36Gi
---
apiVersion: kueue.x-k8s.io/v1beta2
kind: LocalQueue
metadata:
  namespace: "default"
  name: "user-queue"
spec:
  clusterQueue: "cq"
---
apiVersion: kueue.x-k8s.io/v1beta2
kind: ClusterQueue
metadata:
  name: "cq-2"
spec:
  cohortName: "root"
  namespaceSelector: {} # match all.
  resourceGroups:
  - coveredResources: ["cpu", "memory"]
    flavors:
    - name: "tas-flavor"
      resources:
      - name: "cpu"
        nominalQuota: 9
      - name: "memory"
        nominalQuota: 36Gi
---
apiVersion: kueue.x-k8s.io/v1beta2
kind: Cohort
metadata:
  name: "root"
```

Try to change anything about a node e.g. value of some label and observe that for each `Reconcile TAS Resource Flavor` log there are two `Attempting to move workloads` logs

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-12-18T16:53:01Z · @PBundyra labels: added `kind/bug`

### 2025-12-19T08:29:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8339#issuecomment-3674087944)

/priority important-soon

- 2025-12-19T08:29:36Z · @k8s-ci-robot labels: added `priority/important-soon`
- 2025-12-24T01:24:45Z · @Ladicle referenced in issue [#8400](https://github.com/kubernetes-sigs/kueue/issues/8400)
- 2026-01-05T20:43:20Z · @sohankunkerkar referenced in PR [#8441](https://github.com/kubernetes-sigs/kueue/pull/8441)

### 2026-01-05T20:54:06Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8339#issuecomment-3712049490)

/assign

- 2026-01-05T20:54:08Z · @k8s-ci-robot assigned @sohankunkerkar
- 2026-01-09T18:53:58Z · @k8s-ci-robot closed this (completed)
