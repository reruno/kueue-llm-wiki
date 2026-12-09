---
kind: issue
number: 9699
title: "Scheduler Fair Sharing Suite: [It] Scheduler when Using AdmissionFairSharing at Cohort level should promote a workload from LQ with lower recent usage [feature:fairsharing, feature:admissionfairsharing, slow]"
url: "https://github.com/kubernetes-sigs/kueue/issues/9699"
state: closed
state_reason: completed
author: sohankunkerkar
author_association: MEMBER
created: 2026-03-06T06:49:08Z
updated: 2026-03-06T20:52:54Z
closed: 2026-03-06T20:52:54Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["sohankunkerkar"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 1
---

# Issue #9699: Scheduler Fair Sharing Suite: [It] Scheduler when Using AdmissionFairSharing at Cohort level should promote a workload from LQ with lower recent usage [feature:fairsharing, feature:admissionfairsharing, slow]

## Description

**Which test is flaking?**:

Scheduler Fair Sharing Suite: [It] Scheduler when Using AdmissionFairSharing at Cohort level should promote a workload from LQ with lower recent usage [feature:fairsharing, feature:admissionfairsharing, slow] 

**Link to failed CI job or steps to reproduce locally**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/9698/pull-kueue-test-integration-extended-main/2029799377802891264

**Failure message or logs**:
```
{Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:408 with:
Unexpected workloads are admitted
Expected
    <[]types.NamespacedName | len:0, cap:1>: []
to equal
    <[]types.NamespacedName | len:1, cap:1>: [
        {
            Namespace: "core-fwhpt",
            Name: "workload-cnqpk",
        },
    ] failed [FAILED] Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:408 with:
Unexpected workloads are admitted
Expected
    <[]types.NamespacedName | len:0, cap:1>: []
to equal
    <[]types.NamespacedName | len:1, cap:1>: [
        {
            Namespace: "core-fwhpt",
            Name: "workload-cnqpk",
        },
    ]
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/scheduler/fairsharing/fair_sharing_test.go:1375 @ 03/06/26 06:21:19.157
}
```

**Anything else we need to know?**:

## Timeline

- 2026-03-06T06:49:10Z · @sohankunkerkar labels: added `kind/bug`, `kind/flake`

### 2026-03-06T20:52:54Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9699#issuecomment-4014085302)

Fixed in https://github.com/kubernetes-sigs/kueue/pull/9698

- 2026-03-06T20:52:54Z · @sohankunkerkar closed this (completed)
- 2026-07-10T14:54:28Z · @Singularity23x0 referenced in issue [#12847](https://github.com/kubernetes-sigs/kueue/issues/12847)
