---
kind: issue
number: 5560
title: "TAS: Replace the \"NodeToReplace\" annotation with a proper status field"
url: "https://github.com/kubernetes-sigs/kueue/issues/5560"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-06-09T08:42:38Z
updated: 2025-09-05T14:21:29Z
closed: 2025-09-05T14:21:29Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["pajakd"]
participants: ["mimowo", "pajakd"]
mentioned: ["mwielgus", "mwysokin", "pajakd", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6648]
reactions: 1
comments: 2
---

# Issue #5560: TAS: Replace the "NodeToReplace" annotation with a proper status field

## Description

**What would you like to be cleaned**:

I would like to replace the "NodeToReplace" with the proper status API.

This was deferred for later due to [uncertainty about the API](https://github.com/kubernetes-sigs/kueue/tree/main/keps/2724-topology-aware-scheduling#failed-nodes-in-workloadstatus).

However, I think could make the API generic enough so that it can be extended, maybe:
```yaml
status:
  topologyAssignmentRecovery:
     nodesToReplace:
     - name: node1
```

**Why is this needed**:

The annotation requires a dedicated API request to update it, aside from status. 

This means it is difficult to reason about the correctness of the code, because it makes the eviction and node replacement  process "two step", examples:
- it was source of subtle bugs https://github.com/kubernetes-sigs/kueue/pull/5272 
- it requires code which is "detached" to cleanup the annotation here https://github.com/kubernetes-sigs/kueue/pull/5287/files#diff-60dd240c20adbd6a189d018d1c216c2d296730f446c341d8bf449fa6657964ffR197-R209
- it triggers an unnecessary second pass in case of https://github.com/kubernetes-sigs/kueue/issues/5511

## Timeline

- 2025-06-09T08:42:39Z · @mimowo labels: added `kind/cleanup`

### 2025-06-09T08:42:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5560#issuecomment-2955095983)

cc @pajakd @PBundyra @tenzen-y @mwysokin @mwielgus

- 2025-06-09T09:12:21Z · @mimowo referenced in issue [#5561](https://github.com/kubernetes-sigs/kueue/issues/5561)
- 2025-06-09T09:22:16Z · @mimowo referenced in issue [#5511](https://github.com/kubernetes-sigs/kueue/issues/5511)
- 2025-07-04T08:14:11Z · @mimowo referenced in PR [#5861](https://github.com/kubernetes-sigs/kueue/pull/5861)

### 2025-08-11T07:22:07Z · @pajakd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5560#issuecomment-3173545588)

/assign

- 2025-08-11T07:22:09Z · @k8s-ci-robot assigned @pajakd
- 2025-08-22T11:39:19Z · @pajakd referenced in PR [#6648](https://github.com/kubernetes-sigs/kueue/pull/6648)
- 2025-09-05T14:21:29Z · @k8s-ci-robot closed this (completed)
