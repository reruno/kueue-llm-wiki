---
kind: issue
number: 9341
title: "Job controller with TAS and ElasticJobsViaWorkloadSlices should scale up an elastic job with TAS unconstrained topology"
url: "https://github.com/kubernetes-sigs/kueue/issues/9341"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2026-02-18T12:22:00Z
updated: 2026-02-18T23:38:57Z
closed: 2026-02-18T23:38:45Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["mbobrovskyi", "sohankunkerkar"]
mentioned: ["sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #9341: Job controller with TAS and ElasticJobsViaWorkloadSlices should scale up an elastic job with TAS unconstrained topology

## Description

**Which test is flaking?**:

Job Controller Suite: [It] Job controller with TAS and ElasticJobsViaWorkloadSlices should scale up an elastic job with TAS unconstrained topology 

**Link to failed CI job or steps to reproduce locally**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/9340/pull-kueue-test-integration-baseline-main/2024091523188002816

**Failure message or logs**:
```
{Expected a new workload slice to be created
Expected
    <*v1beta2.Workload | 0x0>: nil
not to be nil failed [FAILED] Expected a new workload slice to be created
Expected
    <*v1beta2.Workload | 0x0>: nil
not to be nil
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/controller/jobs/job/job_controller_test.go:3687 @ 02/18/26 12:08:54.224
}
```

**Anything else we need to know?**:

## Timeline

- 2026-02-18T12:22:01Z · @mbobrovskyi labels: added `kind/bug`, `kind/flake`

### 2026-02-18T12:23:00Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9341#issuecomment-3920536117)

/cc @sohankunkerkar

- 2026-02-18T19:15:38Z · @sohankunkerkar referenced in PR [#9331](https://github.com/kubernetes-sigs/kueue/pull/9331)

### 2026-02-18T23:38:33Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9341#issuecomment-3923809473)

https://github.com/kubernetes-sigs/kueue/pull/9331 should address this issue as well.

### 2026-02-18T23:38:40Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9341#issuecomment-3923810232)

/close

- 2026-02-18T23:38:45Z · @k8s-ci-robot (bot): @sohankunkerkar: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9341#issuecomment-3923810860)
- 2026-02-18T23:38:45Z · @k8s-ci-robot closed this (completed)

### 2026-02-18T23:38:54Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9341#issuecomment-3923812049)

/assign

- 2026-02-18T23:38:57Z · @k8s-ci-robot assigned @sohankunkerkar
