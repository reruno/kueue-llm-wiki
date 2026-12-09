---
kind: issue
number: 3481
title: "[Bug] [Doc] TAS's document is wrong"
url: "https://github.com/kubernetes-sigs/kueue/issues/3481"
state: closed
state_reason: completed
author: "KunWuLuan"
author_association: MEMBER
created: 2024-11-07T12:36:34Z
updated: 2024-11-13T07:18:49Z
closed: 2024-11-13T07:18:49Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["KunWuLuan", "mimowo"]
mentioned: ["kunwuluan", "mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3488]
reactions: 2
comments: 4
---

# Issue #3481: [Bug] [Doc] TAS's document is wrong

## Description

**What happened**:
![image](https://github.com/user-attachments/assets/2969b96b-990a-4e0a-b06d-5c355c31355d)

**What you expected to happen**:
I think this should be `cloud.provider.com/topology-block`

**How to reproduce it (as minimally and precisely as possible)**:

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

- 2024-11-07T12:36:34Z · @KunWuLuan labels: added `kind/bug`
- 2024-11-07T12:36:56Z · @KunWuLuan changed the title from "[Bug] [Doc ]"

### 2024-11-07T12:52:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3481#issuecomment-2462164673)

Yeah, this is corrupted :) , but it should not be `cloud.provider.com/topology-block`.

The role of the nodeLabel is to restrict TAS nodes to a dedicated subset of nodes. You may want to do that to for example use TAS only on GPU nodes, or exclude control plane nodes. Or have two disjoint TAS pools.

This may depend on the cloud provider and your use case. For example, on GKE you may want to restrict it to a dedicted node pool for GPU using: `cloud.google.com/gke-nodepool: tas-a100-pool`. Still, this node group may contain many blocks or racks.

Surely we should adjust the docs, by renaming it to, for example: `cloud.provider.com/node-group: tas-node-group` + we can better explain the role of the label in the text.

### 2024-11-07T12:52:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3481#issuecomment-2462165402)

@KunWuLuan feel free to submit a PR

### 2024-11-08T01:30:36Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3481#issuecomment-2463573482)

> The role of the nodeLabel is to restrict TAS nodes to a dedicated subset of nodes. You may want to do that to for example use TAS only on GPU nodes, or exclude control plane nodes. Or have two disjoint TAS pools.

Thanks mimowo. Let me understand, if I set `cloud.provider.com/topology-block=tas-node-group` in RF, then the podSet will only be scheduled on node with `cloud.provider.com/topology-block=tas-node-group`, right? 
What if only some of the labels are set on nodes?

- 2024-11-08T01:37:39Z · @KunWuLuan referenced in PR [#3488](https://github.com/kubernetes-sigs/kueue/pull/3488)

### 2024-11-08T09:40:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3481#issuecomment-2464248854)

> if I set cloud.provider.com/topology-block=tas-node-group in RF, then the podSet will only be scheduled on node with cloud.provider.com/topology-block=tas-node-group, right?

This is not the intention of the `cloud.provider.com/topology-block` label. The `cloud.provider.com/topology-block` is meant to be used in the Topology API to denote the "block" level. 

The label on the ResourceFlavor is meant to constrain the pool of nodes dedicated to TAS. For example, for GKE a good candidate might be `cloud.google.com/gke-nodepool` label, but it will depend on the use case.

What if only some of the labels are set on nodes?

TAS only considers nodes which:
- have the same key and value as in the ResourceFlavor spec.nodeLabels
- have the same key as in Topology, `spec.levels.nodeLabel[*]`

cc @mwysokin

- 2024-11-13T07:18:49Z · @k8s-ci-robot closed this (completed)
