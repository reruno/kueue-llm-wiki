---
kind: issue
number: 5639
title: "[flaky test]  JobSet when Creating a JobSet Should run a jobSet if admitted"
url: "https://github.com/kubernetes-sigs/kueue/issues/5639"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-06-13T07:42:39Z
updated: 2025-07-03T10:01:28Z
closed: 2025-07-03T10:01:28Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mykysha"]
participants: ["mbobrovskyi", "mimowo", "mykysha"]
mentioned: ["mbobrovskyi", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5780]
reactions: 0
comments: 3
---

# Issue #5639: [flaky test]  JobSet when Creating a JobSet Should run a jobSet if admitted

## Description

**What happened**:

flake https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-release-0-12-1-32/1933255326035873792

**What you expected to happen**:
no failure
**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:

```
{Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/jobset_test.go:99 with:
Expected
    <[]v1.Condition | len:2, cap:2>: [
        {
            Type: "QuotaReserved",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2025-06-12T20:34:34Z,
            },
            Reason: "QuotaReserved",
            Message: "Quota reserved in ClusterQueue cluster-queue",
        },
        {
            Type: "Admitted",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2025-06-12T20:34:34Z,
            },
            Reason: "Admitted",
            Message: "The workload is admitted",
        },
    ]
to have condition type Finished, status True and reason Succeeded failed [FAILED] Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/jobset_test.go:99 with:
Expected
    <[]v1.Condition | len:2, cap:2>: [
        {
            Type: "QuotaReserved",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2025-06-12T20:34:34Z,
            },
            Reason: "QuotaReserved",
            Message: "Quota reserved in ClusterQueue cluster-queue",
        },
        {
            Type: "Admitted",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2025-06-12T20:34:34Z,
            },
            Reason: "Admitted",
            Message: "The workload is admitted",
        },
    ]
to have condition type Finished, status True and reason Succeeded
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/jobset_test.go:100 @ 06/12/25 20:35:19.683
}
```

## Timeline

- 2025-06-13T07:42:40Z · @mimowo labels: added `kind/bug`

### 2025-06-13T07:42:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5639#issuecomment-2969412997)

cc @mbobrovskyi @mszadkow

### 2025-06-17T08:49:31Z · @mykysha commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5639#issuecomment-2979499919)

/assign

- 2025-06-17T08:49:33Z · @k8s-ci-robot assigned @mykysha

### 2025-06-17T11:29:40Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5639#issuecomment-2979994613)

/kind flake

- 2025-06-17T11:29:42Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-06-23T10:31:28Z · @mbobrovskyi referenced in issue [#5640](https://github.com/kubernetes-sigs/kueue/issues/5640)
- 2025-06-26T11:10:22Z · @mykysha referenced in PR [#5780](https://github.com/kubernetes-sigs/kueue/pull/5780)
- 2025-07-03T10:01:28Z · @k8s-ci-robot closed this (completed)
