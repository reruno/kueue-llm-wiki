---
kind: issue
number: 3671
title: "TAS: Optimize Workload object size by listing only hostname values in `.status.TopologyAssignment` field"
url: "https://github.com/kubernetes-sigs/kueue/issues/3671"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2024-11-27T16:40:40Z
updated: 2024-11-29T10:38:59Z
closed: 2024-11-29T10:38:59Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["mimowo", "PBundyra"]
mentioned: ["tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3677]
reactions: 1
comments: 1
---

# Issue #3671: TAS: Optimize Workload object size by listing only hostname values in `.status.TopologyAssignment` field

## Description

**What would you like to be added**:
Optimization to list only hostname values in TopologyAssignment if a user defines `kubernetes.io/hostname` in `Topology` object

**Why is this needed**:
To optimize Workload object size. Currently etcd object size is limited to 1,5MB and on large scale this can be a blocker for us to support big hero workloads

## Timeline

- 2024-11-27T16:40:40Z · @PBundyra labels: added `kind/feature`
- 2024-11-27T16:41:15Z · @PBundyra referenced in PR [#3672](https://github.com/kubernetes-sigs/kueue/pull/3672)

### 2024-11-27T17:07:43Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3671#issuecomment-2504386392)

cc @tenzen-y the reason is that if user specifies the `kubernetes.io/hostname` as the lowest level, then we don't need to pass the entire list of values in the `TopologyAssignment.domain[].values`, because the last value already identifies the node in the cluster. So, having just this in the nodeSelector for the pod is enough. In case "subblock" or "block" being the lowest level we still need to pass the entire path, because they could not be unique in the cluster.

So, assuming 50bytes per level, 4 levels, and 1Mi for the topology assignment, then we could only have 5k domains, as : 4 * 50 bytes * 5000 domains = 10^6 bytes. By setting only the lowest level we can assign 20k domains, which is good enough for most big clusters.

- 2024-11-28T09:11:06Z · @mimowo referenced in issue [#3599](https://github.com/kubernetes-sigs/kueue/issues/3599)
- 2024-11-28T10:06:33Z · @PBundyra referenced in PR [#3677](https://github.com/kubernetes-sigs/kueue/pull/3677)
- 2024-11-29T10:38:59Z · @k8s-ci-robot closed this (completed)
