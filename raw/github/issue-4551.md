---
kind: issue
number: 4551
title: "[Flaky test] End To End Suite: TopologyAwareScheduling when Creating a Pod requesting TAS should admit a Pod group via TAS"
url: "https://github.com/kubernetes-sigs/kueue/issues/4551"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-03-11T08:59:37Z
updated: 2025-03-19T08:12:49Z
closed: 2025-03-19T08:12:47Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 2
---

# Issue #4551: [Flaky test] End To End Suite: TopologyAwareScheduling when Creating a Pod requesting TAS should admit a Pod group via TAS

## Description

/kind flake

**What happened**:

End To End Suite: kindest/node:v1.29.4: [It] TopologyAwareScheduling when Creating a Pod requesting TAS should admit a Pod group via TAS

```
{Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/tas_test.go:447 with:
Expected
    <[]v1.Condition | len:2, cap:2>: [
        {
            Type: "QuotaReserved",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2025-03-11T08:42:20Z,
            },
            Reason: "QuotaReserved",
            Message: "Quota reserved in ClusterQueue cluster-queue",
        },
        {
            Type: "Admitted",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2025-03-11T08:42:20Z,
            },
            Reason: "Admitted",
            Message: "The workload is admitted",
        },
    ]
to have condition type Finished and status True failed [FAILED] Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/tas_test.go:447 with:
Expected
    <[]v1.Condition | len:2, cap:2>: [
        {
            Type: "QuotaReserved",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2025-03-11T08:42:20Z,
            },
            Reason: "QuotaReserved",
            Message: "Quota reserved in ClusterQueue cluster-queue",
        },
        {
            Type: "Admitted",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2025-03-11T08:42:20Z,
            },
            Reason: "Admitted",
            Message: "The workload is admitted",
        },
    ]
to have condition type Finished and status True
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/tas_test.go:448 @ 03/11/25 08:43:07.183
}
```

**What you expected to happen**:
No random failures.

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/4543/pull-kueue-test-e2e-main-1-29/1899377125194993664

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

- 2025-03-11T08:59:37Z · @mbobrovskyi labels: added `kind/bug`
- 2025-03-11T08:59:40Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-03-11T09:00:50Z · @mbobrovskyi referenced in PR [#4543](https://github.com/kubernetes-sigs/kueue/pull/4543)

### 2025-03-19T08:12:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4551#issuecomment-2735674754)

/close
Doing reset of e2e-related flakes as agreed in https://github.com/kubernetes-sigs/kueue/issues/4674#issuecomment-2734095182.

The reason is that we recently bumped up the job resources, and it is expected to help for most of the flakes were attributed to long termination of a job. So, this way we can avoid people looking into an already solved problem.

For more details check the PR [kubernetes/test-infra#34529](https://github.com/kubernetes/test-infra/pull/34529) as discussed here: [#4669](https://github.com/kubernetes-sigs/kueue/issues/4669).

If the failure re-occurs feel free to re-open or open a new one.

Also, feel free to re-open if you have some evidence / hints that constrained resources is not the reason for the failure.

- 2025-03-19T08:12:47Z · @k8s-ci-robot closed this (completed)
- 2025-03-19T08:12:48Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4551#issuecomment-2735675041)
