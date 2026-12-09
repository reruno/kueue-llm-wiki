---
kind: issue
number: 7860
title: "v1beta2: add ClusterProfile to v1beta1 becaue it is not persisted"
url: "https://github.com/kubernetes-sigs/kueue/issues/7860"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-24T18:56:42Z
updated: 2025-11-25T00:48:37Z
closed: 2025-11-25T00:48:37Z
labels: ["kind/bug"]
milestone: null
assignees: ["hdp617"]
participants: ["hdp617", "mimowo"]
mentioned: ["hdp617", "mszadkow", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7863]
reactions: 0
comments: 4
---

# Issue #7860: v1beta2: add ClusterProfile to v1beta1 becaue it is not persisted

## Description

**What happened**:

MultiKueueCluster does not currently support ClusterProfile after the recent changes, because we dropped it from v1beta1 which is used as storage: https://github.com/kubernetes-sigs/kueue/blob/930a474e8a7d4c2bcc80b2f424b8f5aa3f1cdb58/apis/kueue/v1beta1/multikueue_types.go#L61-L64

**What you expected to happen**:

ClusterProfile is not lost

**How to reproduce it (as minimally and precisely as possible)**:

Create 
```yaml
apiVersion: kueue.x-k8s.io/v1beta2
kind: MultiKueueCluster
metadata:
  name: multikueue-test-worker1
spec:
  kubeConfig:
    locationType: Secret
    location: worker1-secret
```
it results in  (spec dropped)
```yaml
apiVersion: v1
items:
- apiVersion: kueue.x-k8s.io/v1beta2
  kind: MultiKueueCluster
  metadata:
    creationTimestamp: "2025-11-24T18:24:10Z"
    generation: 1
    name: multikueue-test-worker1
    resourceVersion: "1764008650133327022"
    uid: 5fe176f7-d860-468c-88d6-9266644438cf
  status:
    conditions:
    - lastTransitionTime: "2025-11-24T18:24:10Z"
      message: 'load client config failed: kubeconfig reference is nil'
      observedGeneration: 1
      reason: BadKubeConfig
      status: "False"
      type: Active
kind: List
metadata:
  resourceVersion: ""
```

**Anything else we need to know?**:

This is in RC1. I will prepare RC2 once fixed.

## Timeline

- 2025-11-24T18:56:44Z · @mimowo labels: added `kind/bug`

### 2025-11-24T18:57:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7860#issuecomment-3572261831)

cc @hdp617 @mszadkow ptal

### 2025-11-24T18:57:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7860#issuecomment-3572262551)

cc @tenzen-y

### 2025-11-24T18:58:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7860#issuecomment-3572264771)

I think while it is ok to reorganize v1beta2 we still need to add the ClusterProfileRef to v1beta1 as a ptr, so that it can be stored, and not dropped.

### 2025-11-24T19:19:35Z · @hdp617 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7860#issuecomment-3572348606)

/assign @hdp617

- 2025-11-24T19:19:37Z · @k8s-ci-robot assigned @hdp617
- 2025-11-24T19:29:23Z · @hdp617 referenced in PR [#7863](https://github.com/kubernetes-sigs/kueue/pull/7863)
- 2025-11-25T00:48:37Z · @k8s-ci-robot closed this (completed)
