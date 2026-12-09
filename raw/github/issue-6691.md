---
kind: issue
number: 6691
title: "Take into account Pod observedGeneration in E2E test for v1.34"
url: "https://github.com/kubernetes-sigs/kueue/issues/6691"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-08-28T16:30:23Z
updated: 2025-08-29T07:41:10Z
closed: 2025-08-29T07:41:10Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["haardikdharma10", "mbobrovskyi", "tenzen-y"]
mentioned: ["tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6694]
reactions: 0
comments: 4
---

# Issue #6691: Take into account Pod observedGeneration in E2E test for v1.34

## Description

**What would you like to be cleaned**:

We should refine the E2E test to support Pod `.status.observedGeneration`.

**Why is this needed**:

Since Kubernetes v1.34, the PodObservedGenerationTracking FG is enabled by default.

https://kubernetes.io/docs/concepts/workloads/pods/#pod-generation

So, our E2E tests always fail: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6686/pull-kueue-test-e2e-main-1-34/1961095983311884288

```
{Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/pod_test.go:332 with:
Expected
    <[]v1.PodCondition | len:1, cap:1>: [
        {
            Type: "PodScheduled",
            ObservedGeneration: 2,
            Status: "False",
            LastProbeTime: {
                Time: 0001-01-01T00:00:00Z,
            },
            LastTransitionTime: {
                Time: 2025-08-28T16:09:20Z,
            },
            Reason: "Unschedulable",
            Message: "0/3 nodes are available: 1 node(s) had untolerated taint {node-role.kubernetes.io/control-plane: }, 2 node(s) didn't match Pod's node affinity/selector. no new claims to deallocate, preemption: 0/3 nodes are available: 3 Preemption is not helpful for scheduling.",
        },
    ]
to contain element matching
    <*matchers.BeComparableToMatcher | 0xc000738840>: {
        Expected: <v1.PodCondition>{
            Type: "PodScheduled",
            ObservedGeneration: 0,
            Status: "False",
            LastProbeTime: {
                Time: 0001-01-01T00:00:00Z,
            },
            LastTransitionTime: {
                Time: 0001-01-01T00:00:00Z,
            },
            Reason: "Unschedulable",
            Message: "",
        },
        Options: [
            <*cmp.pathFilter | 0xc0002a97b8>{
                core: {},
                fnc: 0x187efa0,
                opt: <cmp.ignore>{core: {}},
            },
        ],
    } failed [FAILED] Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/pod_test.go:332 with:
Expected
    <[]v1.PodCondition | len:1, cap:1>: [
        {
            Type: "PodScheduled",
            ObservedGeneration: 2,
            Status: "False",
            LastProbeTime: {
                Time: 0001-01-01T00:00:00Z,
            },
            LastTransitionTime: {
                Time: 2025-08-28T16:09:20Z,
            },
            Reason: "Unschedulable",
            Message: "0/3 nodes are available: 1 node(s) had untolerated taint {node-role.kubernetes.io/control-plane: }, 2 node(s) didn't match Pod's node affinity/selector. no new claims to deallocate, preemption: 0/3 nodes are available: 3 Preemption is not helpful for scheduling.",
        },
    ]
to contain element matching
    <*matchers.BeComparableToMatcher | 0xc000738840>: {
        Expected: <v1.PodCondition>{
            Type: "PodScheduled",
            ObservedGeneration: 0,
            Status: "False",
            LastProbeTime: {
                Time: 0001-01-01T00:00:00Z,
            },
            LastTransitionTime: {
                Time: 0001-01-01T00:00:00Z,
            },
            Reason: "Unschedulable",
            Message: "",
        },
        Options: [
            <*cmp.pathFilter | 0xc0002a97b8>{
                core: {},
                fnc: 0x187efa0,
                opt: <cmp.ignore>{core: {}},
            },
        ],
    }
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/pod_test.go:337 @ 08/28/25 16:09:33.263
}
```

## Timeline

- 2025-08-28T16:30:25Z · @tenzen-y labels: added `kind/cleanup`
- 2025-08-28T16:31:19Z · @tenzen-y referenced in kubernetes/test-infra PR [#35415](https://github.com/kubernetes/test-infra/pull/35415)

### 2025-08-28T16:53:10Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6691#issuecomment-3234244242)

We must implement this mechanism alongside to add 1.34 to CI.

### 2025-08-28T22:13:55Z · @haardikdharma10 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6691#issuecomment-3235108485)

@tenzen-y - In the test, should the `observedgeneration` field be compared with pod's `.metadata.generation` or be included in the ignored fields?

### 2025-08-29T06:10:13Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6691#issuecomment-3235844110)

/assign

- 2025-08-29T06:10:15Z · @k8s-ci-robot assigned @mbobrovskyi

### 2025-08-29T06:25:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6691#issuecomment-3235873873)

We can just ignore that the same as the other resources: https://github.com/kubernetes-sigs/kueue/blob/main/test/util/constants.go

- 2025-08-29T06:47:25Z · @mbobrovskyi referenced in PR [#6694](https://github.com/kubernetes-sigs/kueue/pull/6694)
- 2025-08-29T07:41:10Z · @k8s-ci-robot closed this (completed)
