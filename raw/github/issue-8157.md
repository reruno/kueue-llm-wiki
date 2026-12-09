---
kind: issue
number: 8157
title: "Unconstrained workload with LeastFreeCapacity Algorithm Scheduling Bug"
url: "https://github.com/kubernetes-sigs/kueue/issues/8157"
state: closed
state_reason: completed
author: "cheng-ml"
author_association: NONE
created: 2025-12-10T05:24:00Z
updated: 2025-12-10T17:01:34Z
closed: 2025-12-10T17:01:34Z
labels: ["kind/bug"]
milestone: null
assignees: ["PBundyra"]
participants: ["cheng-ml", "mimowo", "PBundyra"]
mentioned: ["cheng-ml", "pajakd", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8168]
reactions: 1
comments: 2
---

# Issue #8157: Unconstrained workload with LeastFreeCapacity Algorithm Scheduling Bug

## Description

**What happened**:
unconstrained workload cannot be scheduled at all if there is domain with 0 capacity

**What you expected to happen**:
It skips the 0 capacity domains and be assigned to other domains with capacity

**How to reproduce it (as minimally and precisely as possible)**:

**Anything else we need to know?**:
When unconstrainted workload is used with LeastFreeCapacity, the domains are sorted ascend, the domains with 0 capacity will appear in the beginning of the queue which causes the  loop immediately exits.

```
sortedDomain = s.sortedDomains(sortedDomain[idx:], unconstrained)
for idx := 0; remainingSliceCount > 0 && idx < len(sortedDomain) && sortedDomain[idx].sliceState > 0; idx++ {
```
https://github.com/kubernetes-sigs/kueue/blob/main/pkg/cache/scheduler/tas_flavor_snapshot.go#L1102-L1103

By removing the `sortedDomain[idx].sliceState > 0`, the job can be correctly scheduled

**Environment**:
- Kueue version (use `git describe --tags --dirty --always`): 0.15, when mixed profile is being used for unconstrainted workload

## Timeline

- 2025-12-10T05:24:02Z · @cheng-ml labels: added `kind/bug`

### 2025-12-10T06:53:39Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8157#issuecomment-3635655060)

Great finding @cheng-ml! Indeed, I think this check `sortedDomain[idx].sliceState > 0` looks like a premature optimization, because it does not impact the asymptotic complexity, nor the constant in any significant way.

I'm happy to drop it if it does not break any other tests (TBD).

cc @PBundyra @pajakd

- 2025-12-10T07:19:57Z · @mimowo referenced in issue [#8136](https://github.com/kubernetes-sigs/kueue/issues/8136)
- 2025-12-10T07:20:01Z · @mimowo referenced in issue [#8137](https://github.com/kubernetes-sigs/kueue/issues/8137)

### 2025-12-10T09:38:24Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8157#issuecomment-3636188824)

/assign

- 2025-12-10T09:38:27Z · @k8s-ci-robot assigned @PBundyra
- 2025-12-10T14:29:19Z · @PBundyra referenced in PR [#8168](https://github.com/kubernetes-sigs/kueue/pull/8168)
- 2025-12-10T17:01:34Z · @k8s-ci-robot closed this (completed)
