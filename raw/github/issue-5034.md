---
kind: issue
number: 5034
title: "Flaky E2E Test: TopologyAwareScheduling when Creating a Job requesting TAS should admit a Job via TAS"
url: "https://github.com/kubernetes-sigs/kueue/issues/5034"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-04-17T09:35:44Z
updated: 2025-08-07T08:36:35Z
closed: 2025-08-07T08:36:34Z
labels: ["kind/bug", "lifecycle/stale", "kind/flake"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #5034: Flaky E2E Test: TopologyAwareScheduling when Creating a Job requesting TAS should admit a Job via TAS

## Description

/kind flake

**What happened**:

End To End Suite: kindest/node:v1.32.3: [It] TopologyAwareScheduling when Creating a Job requesting TAS should admit a Job via TAS 

```
{Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/tas_test.go:140 with:
Expected
    <[]v1.Condition | len:2, cap:2>: [
        {
            Type: "QuotaReserved",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2025-04-17T09:09:04Z,
            },
            Reason: "QuotaReserved",
            Message: "Quota reserved in ClusterQueue cluster-queue",
        },
        {
            Type: "Admitted",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2025-04-17T09:09:04Z,
            },
            Reason: "Admitted",
            Message: "The workload is admitted",
        },
    ]
to have condition type Finished and status True failed [FAILED] Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/tas_test.go:140 with:
Expected
    <[]v1.Condition | len:2, cap:2>: [
        {
            Type: "QuotaReserved",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2025-04-17T09:09:04Z,
            },
            Reason: "QuotaReserved",
            Message: "Quota reserved in ClusterQueue cluster-queue",
        },
        {
            Type: "Admitted",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2025-04-17T09:09:04Z,
            },
            Reason: "Admitted",
            Message: "The workload is admitted",
        },
    ]
to have condition type Finished and status True
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/tas_test.go:141 @ 04/17/25 09:09:49.382

There were additional failures detected after the initial failure. These are visible in the timeline
}
```

**What you expected to happen**:

No errors.

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/5031/pull-kueue-test-e2e-main-1-32/1912792918750400512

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

- 2025-04-17T09:35:44Z · @mbobrovskyi labels: added `kind/bug`
- 2025-04-17T09:35:48Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-04-17T09:36:28Z · @mbobrovskyi referenced in PR [#5031](https://github.com/kubernetes-sigs/kueue/pull/5031)
- 2025-07-16T09:44:43Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5034#issuecomment-3077791848)
- 2025-07-16T09:44:45Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-07-17T05:38:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5034#issuecomment-3082612745)

/remove-lifecycle

### 2025-08-07T08:36:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5034#issuecomment-3163104141)

/close
We no longer have logs to investigate, and also there were multiple fixes to TAS since reported.
I suggest to reopen if this re-occurs.

- 2025-08-07T08:36:35Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5034#issuecomment-3163104433)
- 2025-08-07T08:36:35Z · @k8s-ci-robot closed this (completed)
