---
kind: issue
number: 6695
title: "Flaky End To End Suite: Pod groups when Single CQ Unscheduled Pod which is deleted can be replaced in group"
url: "https://github.com/kubernetes-sigs/kueue/issues/6695"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-08-29T09:04:33Z
updated: 2025-09-01T12:26:34Z
closed: 2025-09-01T12:26:33Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "tenzen-y"]
mentioned: ["mbobrovskyi", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 10
---

# Issue #6695: Flaky End To End Suite: Pod groups when Single CQ Unscheduled Pod which is deleted can be replaced in group

## Description

**What happened**:

`End To End Suite: kindest/node:v1.34.0: [It] Pod groups when Single CQ Unscheduled Pod which is deleted can be replaced in group` failed in periodic Job.

```shell
{Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/pod_test.go:332 with:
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
                Time: 2025-08-28T16:11:22Z,
            },
            Reason: "Unschedulable",
            Message: "0/3 nodes are available: 1 node(s) had untolerated taint {node-role.kubernetes.io/control-plane: }, 2 node(s) didn't match Pod's node affinity/selector. no new claims to deallocate, preemption: 0/3 nodes are available: 3 Preemption is not helpful for scheduling.",
        },
    ]
to contain element matching
    <*matchers.BeComparableToMatcher | 0xc0008a2c00>: {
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
            <*cmp.pathFilter | 0xc000a029d8>{
                core: {},
                fnc: 0x187efa0,
                opt: <cmp.ignore>{core: {}},
            },
        ],
    } failed [FAILED] Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/pod_test.go:332 with:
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
                Time: 2025-08-28T16:11:22Z,
            },
            Reason: "Unschedulable",
            Message: "0/3 nodes are available: 1 node(s) had untolerated taint {node-role.kubernetes.io/control-plane: }, 2 node(s) didn't match Pod's node affinity/selector. no new claims to deallocate, preemption: 0/3 nodes are available: 3 Preemption is not helpful for scheduling.",
        },
    ]
to contain element matching
    <*matchers.BeComparableToMatcher | 0xc0008a2c00>: {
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
            <*cmp.pathFilter | 0xc000a029d8>{
                core: {},
                fnc: 0x187efa0,
                opt: <cmp.ignore>{core: {}},
            },
        ],
    }
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/pod_test.go:337 @ 08/28/25 16:11:34.887
}
```

**What you expected to happen**:
No errors.

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-main-1-34/1961095791665745920

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-08-29T09:04:34Z · @tenzen-y labels: added `kind/bug`

### 2025-08-29T09:05:09Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6695#issuecomment-3236292697)

@mbobrovskyi After we enable the v1.34 E2E, we face this error. Could you check that?

### 2025-08-29T09:05:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6695#issuecomment-3236293181)

/kind flake

- 2025-08-29T09:05:22Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-09-01T08:13:31Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6695#issuecomment-3241335367)

Ah, I got it. We only ignore `.status.conditions[*].observedGeneration`. But, I guess we need to ignore `.status.observedGeneratio` as well.

### 2025-09-01T08:17:28Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6695#issuecomment-3241349636)

/assign

- 2025-09-01T08:17:30Z · @k8s-ci-robot assigned @mbobrovskyi

### 2025-09-01T11:04:46Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6695#issuecomment-3241945712)

I think this error happens before https://github.com/kubernetes-sigs/kueue/pull/6694 fixes.

### 2025-09-01T11:23:56Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6695#issuecomment-3241996523)

@tenzen-y can we close it?

### 2025-09-01T11:56:33Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6695#issuecomment-3242085538)

> I think this error happens before [#6694](https://github.com/kubernetes-sigs/kueue/pull/6694) fixes.

Uhm, that's sounds interesting since I observed this failure after #6694 is merged.
Can't you repro this case?

### 2025-09-01T12:21:51Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6695#issuecomment-3242157121)

The test failed on 08/28/25, but the PR was merged on 08/29/25.

### 2025-09-01T12:26:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6695#issuecomment-3242170188)

> The test failed on 08/28/25, but the PR was merged on 08/29/25.

Oh, I see. In that case, the notification seems to be outdated.
Thank you for checking that!

/close

- 2025-09-01T12:26:33Z · @k8s-ci-robot closed this (completed)
- 2025-09-01T12:26:34Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6695#issuecomment-3242170421)
