---
kind: issue
number: 5071
title: "Create a metric to track the number of workloads evicted due to PodsReady timeouts"
url: "https://github.com/kubernetes-sigs/kueue/issues/5071"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-04-23T10:50:58Z
updated: 2025-05-20T09:23:18Z
closed: 2025-05-20T09:23:17Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi", "mwielgus", "mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5259]
reactions: 0
comments: 2
---

# Issue #5071: Create a metric to track the number of workloads evicted due to PodsReady timeouts

## Description

**What would you like to be added**:

A metric which will count the number of workloads evicted due to PodsReady timeout

```golang
WaitForPodsReadyWorkloadEvictionTotal  = prometheus.NewCounterVec(
        prometheus.CounterOpts{
            Subsystem: constants.KueueName,
            Name:      "wait_for_pods_ready_workload_eviction_total",
            Help:      "The number of workloads evicted due to hitting one of the WaitForPodsReady timeouts at least once",
        }, []string{"reason”}, // RecoveryTimeout, StartupTimeout
    )
```

This probably requires extending the API to track the number of evictions each timeout specifically.

**Why is this needed**:

For alerting, to track the number of workloads evicted due to hitting of the timeouts.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-04-23T10:50:58Z · @mimowo labels: added `kind/feature`

### 2025-04-23T10:51:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5071#issuecomment-2823886345)

cc @mwielgus @mwysokin @mbobrovskyi

### 2025-04-23T11:06:04Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5071#issuecomment-2823923505)

/assign

- 2025-04-23T11:06:06Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-04-25T15:41:39Z · @mbobrovskyi referenced in PR [#5127](https://github.com/kubernetes-sigs/kueue/pull/5127)
- 2025-05-09T08:19:09Z · @mbobrovskyi referenced in PR [#5211](https://github.com/kubernetes-sigs/kueue/pull/5211)
- 2025-05-13T07:30:40Z · @mszadkow referenced in PR [#5238](https://github.com/kubernetes-sigs/kueue/pull/5238)
- 2025-05-15T15:45:52Z · @mszadkow referenced in PR [#5259](https://github.com/kubernetes-sigs/kueue/pull/5259)
- 2025-05-20T09:23:18Z · @k8s-ci-robot closed this (completed)
