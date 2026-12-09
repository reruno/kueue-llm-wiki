---
kind: issue
number: 7418
title: "Topology does not support 16 levels as expected"
url: "https://github.com/kubernetes-sigs/kueue/issues/7418"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-28T13:15:16Z
updated: 2025-10-29T06:22:03Z
closed: 2025-10-29T06:22:03Z
labels: ["kind/bug"]
milestone: null
assignees: ["kannon92"]
participants: ["kannon92", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [7423]
reactions: 0
comments: 1
---

# Issue #7418: Topology does not support 16 levels as expected

## Description

**What happened**:

We have bumped the number of Topology levels to 16: https://github.com/kubernetes-sigs/kueue/blob/2274d7926454fc51150ced4f7128ca010a0014b8/apis/kueue/v1beta2/topology_types.go#L102

However, this cannot work well because we have also these constraints: 
https://github.com/kubernetes-sigs/kueue/blob/2274d7926454fc51150ced4f7128ca010a0014b8/apis/kueue/v1beta2/workload_types.go#L272

https://github.com/kubernetes-sigs/kueue/blob/2274d7926454fc51150ced4f7128ca010a0014b8/apis/kueue/v1beta2/workload_types.go#L290

https://github.com/kubernetes-sigs/kueue/blob/2274d7926454fc51150ced4f7128ca010a0014b8/apis/kueue/v1beta2/localqueue_types.go#L108

same for v1beta1

**What you expected to happen**:

16 levels is properly supported

## Timeline

- 2025-10-28T13:15:17Z · @mimowo labels: added `kind/bug`
- 2025-10-28T20:51:03Z · @kannon92 referenced in PR [#7423](https://github.com/kubernetes-sigs/kueue/pull/7423)

### 2025-10-28T20:51:18Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7418#issuecomment-3458435876)

/assign 

opened up https://github.com/kubernetes-sigs/kueue/pull/7423

- 2025-10-28T20:51:20Z · @k8s-ci-robot assigned @kannon92
- 2025-10-29T06:22:03Z · @k8s-ci-robot closed this (completed)
