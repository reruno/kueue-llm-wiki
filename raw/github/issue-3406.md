---
kind: issue
number: 3406
title: "Flaky E2E Test: TopologyAwareScheduling when Creating a JobSet requesting TAS should admit a JobSet via TAS"
url: "https://github.com/kubernetes-sigs/kueue/issues/3406"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-10-31T20:09:40Z
updated: 2024-11-01T12:27:30Z
closed: 2024-11-01T12:27:30Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [3411]
reactions: 0
comments: 1
---

# Issue #3406: Flaky E2E Test: TopologyAwareScheduling when Creating a JobSet requesting TAS should admit a JobSet via TAS

## Description

**What happened**:

End To End Suite: kindest/node:v1.28.9: [It] TopologyAwareScheduling when Creating a JobSet requesting TAS should admit a JobSet via TAS 

```
{Timed out after 5.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/tas_test.go:283 with:
Expected
    <[]v1.Condition | len:2, cap:4>: [
        {
            Type: "QuotaReserved",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2024-10-31T20:04:59Z,
            },
            Reason: "QuotaReserved",
            Message: "Quota reserved in ClusterQueue cluster-queue",
        },
        {
            Type: "Admitted",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2024-10-31T20:04:59Z,
            },
            Reason: "Admitted",
            Message: "The workload is admitted",
        },
    ]
to have condition Finished and status True failed [FAILED] Timed out after 5.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/tas_test.go:283 with:
Expected
    <[]v1.Condition | len:2, cap:4>: [
        {
            Type: "QuotaReserved",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2024-10-31T20:04:59Z,
            },
            Reason: "QuotaReserved",
            Message: "Quota reserved in ClusterQueue cluster-queue",
        },
        {
            Type: "Admitted",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2024-10-31T20:04:59Z,
            },
            Reason: "Admitted",
            Message: "The workload is admitted",
        },
    ]
to have condition Finished and status True
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/tas_test.go:284 @ 10/31/24 20:05:04.578
}
```

**What you expected to happen**:
No errors happened

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/3384/pull-kueue-test-e2e-main-1-28/1852076939313942528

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

- 2024-10-31T20:09:40Z · @mbobrovskyi labels: added `kind/bug`
- 2024-10-31T20:10:10Z · @mbobrovskyi referenced in PR [#3384](https://github.com/kubernetes-sigs/kueue/pull/3384)
- 2024-11-01T10:53:45Z · @mbobrovskyi referenced in PR [#3411](https://github.com/kubernetes-sigs/kueue/pull/3411)

### 2024-11-01T10:57:25Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3406#issuecomment-2451691421)

/assign

- 2024-11-01T10:57:28Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-11-01T12:27:31Z · @k8s-ci-robot closed this (completed)
