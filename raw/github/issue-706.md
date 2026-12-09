---
kind: issue
number: 706
title: "Set up resource flavor to clusterqueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/706"
state: closed
state_reason: completed
author: blackironj
author_association: NONE
created: 2023-04-19T06:13:41Z
updated: 2023-04-20T22:27:48Z
closed: 2023-04-20T22:27:48Z
labels: ["kind/support"]
milestone: null
assignees: []
participants: ["blackironj", "KunWuLuan"]
mentioned: ["blackironj"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 2
---

# Issue #706: Set up resource flavor to clusterqueue

## Description

I have a question about setting up resource flavor to cluster queue.
If multiple nodes have the same node label, I'm wondering if the flavor quota should be the sum of the resources on the node or if it's an amount per node.

**For example)**
Three nodes on k8s cluster
|       | gpu-type        | how many | 
|-------|-----------------|----------|
| nodeA | nvidia-rtx-3090 | 8        |
| nodeB | nvidia-rtx-3090 | 8        |
| nodeC | nvidia-a100     | 4        |

- clsuterqueue.yaml
```yaml
apiVersion: kueue.x-k8s.io/v1beta1
kind: ResourceFlavor
metadata:
  name: "nvidia-rtx-3090"
spec:
  nodeLabels:
    gpu-type: "nvidia-rtx-3090"
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: ResourceFlavor
metadata:
  name: "nvidia-a100"
spec:
  nodeLabels:
    gpu-type: "nvidia-a100"
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: ClusterQueue
metadata:
  name: cluster-total
spec:
  namespaceSelector: {}
  resourceGroups:
    - coveredResources: ["nvidia.com/gpu"]
      flavors:
        - name: "nvidia-rtx-3090"
          resources:
            - name: "nvidia.com/gpu"
              nominalQuota: # 8? 16? 
        - name: "nvidia-100"
          resources:
            - name: "nvidia.com/gpu"
              nominalQuota: 4
```
In this case, What value should I put to assign all GPUs of nodeA, B to the clusterqueue? 
Or Should I make another flavor? (nvidia-rtx-3090-1, nvidia-rtx-3090-2)

Thank you!

## Timeline

- 2023-04-19T06:13:41Z · @blackironj labels: added `kind/support`

### 2023-04-20T09:11:01Z · @KunWuLuan commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/706#issuecomment-1515989339)

@blackironj 
Hi! I think in your case, you should set nominalQuota to 16 for flavor nvidia-rtx-3090.
nominalQuota should be the sum of resources.

### 2023-04-20T22:27:04Z · @blackironj commented · [link](https://github.com/kubernetes-sigs/kueue/issues/706#issuecomment-1517019326)

> @blackironj 
> 
> Hi! I think in your case, you should set nominalQuota to 16 for flavor nvidia-rtx-3090.
> 
> nominalQuota should be the sum of resources.

Thank you for replying!

- 2023-04-20T22:27:48Z · @blackironj closed this (completed)
