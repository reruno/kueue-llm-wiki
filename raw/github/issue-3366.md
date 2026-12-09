---
kind: issue
number: 3366
title: "Flaky Test: SchedulerWithWaitForPodsReady Short PodsReady timeout Should requeue a workload which exceeded the timeout to reach PodsReady=True [slow]"
url: "https://github.com/kubernetes-sigs/kueue/issues/3366"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-10-30T04:46:48Z
updated: 2024-11-05T09:01:31Z
closed: 2024-11-05T09:01:31Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [3367, 3447]
reactions: 0
comments: 6
---

# Issue #3366: Flaky Test: SchedulerWithWaitForPodsReady Short PodsReady timeout Should requeue a workload which exceeded the timeout to reach PodsReady=True [slow]

## Description

**What happened**:

Failed `Scheduler with WaitForPodsReady Suite: [It] SchedulerWithWaitForPodsReady Short PodsReady timeout Should requeue a workload which exceeded the timeout to reach PodsReady=True [slow]`.

```shell
{Timed out after 5.001s.
the workload should be evicted after the timeout expires
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/integration/scheduler/podsready/scheduler_test.go:237 with:
Expected
    <[]v1.Condition | len:3, cap:4>: [
        {
            Type: "QuotaReserved",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2024-10-29T18:18:27Z,
            },
            Reason: "QuotaReserved",
            Message: "Quota reserved in ClusterQueue prod-cq",
        },
        {
            Type: "Evicted",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2024-10-29T18:18:28Z,
            },
            Reason: "PodsReadyTimeout",
            Message: "Exceeded the PodsReady timeout podsready-v4pth/prod1",
        },
        {
            Type: "Admitted",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2024-10-29T18:18:27Z,
            },
            Reason: "Admitted",
            Message: "The workload is admitted",
        },
    ]
not to have condition Evicted and status True failed [FAILED] Timed out after 5.001s.
the workload should be evicted after the timeout expires
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/integration/scheduler/podsready/scheduler_test.go:237 with:
Expected
    <[]v1.Condition | len:3, cap:4>: [
        {
            Type: "QuotaReserved",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2024-10-29T18:18:27Z,
            },
            Reason: "QuotaReserved",
            Message: "Quota reserved in ClusterQueue prod-cq",
        },
        {
            Type: "Evicted",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2024-10-29T18:18:28Z,
            },
            Reason: "PodsReadyTimeout",
            Message: "Exceeded the PodsReady timeout podsready-v4pth/prod1",
        },
        {
            Type: "Admitted",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2024-10-29T18:18:27Z,
            },
            Reason: "Admitted",
            Message: "The workload is admitted",
        },
    ]
not to have condition Evicted and status True
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/scheduler/podsready/scheduler_test.go:243 @ 10/29/24 18:18:32.963
}
```

**What you expected to happen**:

No errors happened

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-main/1851324069593485312

<img width="1307" alt="Screenshot 2024-10-30 at 13 46 19" src="https://github.com/user-attachments/assets/bec24093-39ed-453a-b368-adf450ea9cd3">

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

- 2024-10-30T04:46:48Z · @tenzen-y labels: added `kind/bug`

### 2024-10-30T04:46:54Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3366#issuecomment-2445838057)

/kind flake

- 2024-10-30T04:46:57Z · @k8s-ci-robot labels: added `kind/flake`
- 2024-10-30T05:09:09Z · @mbobrovskyi referenced in PR [#3367](https://github.com/kubernetes-sigs/kueue/pull/3367)
- 2024-10-30T07:31:26Z · @k8s-ci-robot closed this (completed)

### 2024-11-04T06:31:49Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3366#issuecomment-2453913692)

/reopen

- 2024-11-04T06:31:53Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3366#issuecomment-2453913772)
- 2024-11-04T06:31:53Z · @k8s-ci-robot reopened this

### 2024-11-04T06:33:35Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3366#issuecomment-2453915997)

This does not seem to be resolved. Indeed, we observed the same error this weekend 2 times:

- https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-main/1853317222689148928
- https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-main/1852954831338082304

<img width="1384" alt="Screenshot 2024-11-04 at 15 33 02" src="https://github.com/user-attachments/assets/2ec39809-a1b0-42a7-a52c-9a099d1a3999">

### 2024-11-05T07:07:11Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3366#issuecomment-2456395078)

Anyone can take a look?

### 2024-11-05T07:10:28Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3366#issuecomment-2456399478)

/assign

- 2024-11-05T07:10:30Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-11-05T08:46:50Z · @mbobrovskyi referenced in PR [#3447](https://github.com/kubernetes-sigs/kueue/pull/3447)
- 2024-11-05T09:01:31Z · @k8s-ci-robot closed this (completed)
