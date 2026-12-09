---
kind: issue
number: 7219
title: "Ray Job against existing RayCluster shouldn't be handled by Kueue as the RayCluster is already admitted."
url: "https://github.com/kubernetes-sigs/kueue/issues/7219"
state: closed
state_reason: completed
author: laurafitzgerald
author_association: CONTRIBUTOR
created: 2025-10-09T16:29:08Z
updated: 2025-10-15T16:35:56Z
closed: 2025-10-15T16:35:55Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["kannon92", "laurafitzgerald", "mimowo"]
mentioned: ["laurafitzgerald"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 3
---

# Issue #7219: Ray Job against existing RayCluster shouldn't be handled by Kueue as the RayCluster is already admitted.

## Description

#### Title
RayJob webhook panics when clusterSelector is set

Addressed by: https://github.com/kubernetes-sigs/kueue/pull/7218

Also some related discussion: https://github.com/kubernetes-sigs/kueue/pull/6844

#### Description

**Problem:**
When a RayJob has `spec.clusterSelector` set (to use an existing RayCluster), the Kueue webhook validation panics with a nil pointer dereference. This occurs because the validation code attempts to access fields in `spec.RayClusterSpec` that may be nil or incomplete when using an existing cluster.

**Current Behavior:**
1. RayJobs with `clusterSelector` and a queue label trigger webhook validation
2. Validation attempts to check `RayClusterSpec.EnableInTreeAutoscaling` and `RayClusterSpec.WorkerGroupSpecs`
3. These fields may be nil/missing when using `clusterSelector`, causing a panic
4. The webhook crashes and the RayJob creation is blocked with an unclear error

**Expected Behavior:**
RayJobs that use `clusterSelector` to reference existing clusters should not be managed by Kueue at all. These jobs:
- Should pass webhook validation without being checked by Kueue
- Should be skipped by the Kueue reconciler
- Should be handled entirely by the Ray operator

**Use Case:**
Users want to:
1. Create a RayCluster that is managed and queued by Kueue
2. Submit multiple RayJobs against that existing cluster without additional queueing
3. The RayJobs should run on the already-admitted cluster without Kueue interference

**Environment:**
- Kueue version: v0.11.6
- Job type: RayJob (ray.io/v1)

**Reproduction:**
```yaml
apiVersion: ray.io/v1
kind: RayJob
metadata:
  name: test-job
  namespace: default
  labels:
    kueue.x-k8s.io/queue-name: user-queue  # Has queue label
spec:
  clusterSelector:  # References existing cluster
    ray.io/cluster: my-existing-cluster
  entrypoint: python script.py
```

## Timeline

- 2025-10-09T16:29:09Z · @laurafitzgerald labels: added `kind/feature`

### 2025-10-09T17:02:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7219#issuecomment-3386742690)

Thank you for the issue, and the fix.

### 2025-10-15T16:35:50Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7219#issuecomment-3407350527)

@laurafitzgerald I believe this is fixed in main, 0.14 and 0.13.

/close

If I am mistaken please feel free to reopen.

- 2025-10-15T16:35:55Z · @k8s-ci-robot closed this (completed)
- 2025-10-15T16:35:56Z · @k8s-ci-robot (bot): @kannon92: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7219#issuecomment-3407350842)
