---
kind: issue
number: 4333
title: "ClusterQueue not reclaiming resources from high-weight ClusterQueue in cohort"
url: "https://github.com/kubernetes-sigs/kueue/issues/4333"
state: closed
state_reason: completed
author: "yuvalaz99"
author_association: CONTRIBUTOR
created: 2025-02-20T08:31:07Z
updated: 2025-03-06T15:23:51Z
closed: 2025-03-06T15:23:50Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["gabesaba", "yuvalaz99"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #4333: ClusterQueue not reclaiming resources from high-weight ClusterQueue in cohort

## Description

**What happened**:

When a ClusterQueue is configured with nominalQuota and reclaimWithinCohort: any, it cannot reclaim resources from another queue that has nominalQuota: 0 but an extremely high weight.

**setup:**

ClusterQueueA:
- nominalQuota: 4
- reclaimWithinCohort: any

ClusterQueueB:
- nominalQuota: 0
- weight: 9999999

**What you expected to happen**:

Since ClusterQueueB is using more than its nominal quota (which is 0), preemption should occur, allowing ClusterQueueA to reclaim resources. This aligns with the reclaimWithinCohort definition:

"Determines whether a pending Workload can preempt Workloads from other ClusterQueues in the cohort that are using more than their nominal quota."

However, no preemption occurs.

**Observed Behavior:**

- Despite ClusterQueueB exceeding its nominal quota, ClusterQueueA is unable to reclaim resources.
- The weightedShare of ClusterQueueB remains 0, which might be preventing preemption.
- No scheduler logs indicate an attempt to preempt.

Is this expected behavior, or is there a misalignment in how weighted share interacts with reclaimWithinCohort?

**How to reproduce it (as minimally and precisely as possible)**:

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`): 1.30
- Kueue version (use `git describe --tags --dirty --always`): 0.10.0
- Cloud provider or hardware configuration: GCP
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-02-20T08:31:07Z · @yuvalaz99 labels: added `kind/bug`

### 2025-02-20T11:48:06Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4333#issuecomment-2671265221)

> The weightedShare of ClusterQueueB remains 0, which might be preventing preemption.

I suspect this to be the root cause - that when weight is high, the weightedShare collapses to zero. This is a known issue, which we are tracking in #4247

### 2025-03-06T15:23:45Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4333#issuecomment-2704165942)

/close

In favor of #4247. Until that issue is fixed, is it acceptable to scale your weights to be smaller?

- 2025-03-06T15:23:50Z · @k8s-ci-robot (bot): @gabesaba: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4333#issuecomment-2704166217)
- 2025-03-06T15:23:50Z · @k8s-ci-robot closed this (completed)
- 2025-03-06T15:24:07Z · @gabesaba referenced in issue [#4247](https://github.com/kubernetes-sigs/kueue/issues/4247)
