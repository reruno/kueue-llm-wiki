---
kind: issue
number: 9954
title: "Flaky test: MultiKueue with scheduler when MultiKueueOrchestratedPreemption is enabled [It] should not trigger concurrent preemptions [area:multikueue, feature:multikueue]"
url: "https://github.com/kubernetes-sigs/kueue/issues/9954"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2026-03-17T17:31:52Z
updated: 2026-04-17T09:15:59Z
closed: 2026-04-17T09:15:58Z
labels: ["kind/bug", "kind/flake", "area/multikueue"]
milestone: null
assignees: ["kshalot"]
participants: ["kshalot", "mimowo", "olekzabl", "tenzen-y"]
mentioned: ["kshalot", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 12
---

# Issue #9954: Flaky test: MultiKueue with scheduler when MultiKueueOrchestratedPreemption is enabled [It] should not trigger concurrent preemptions [area:multikueue, feature:multikueue]

## Description

**Which test is flaking?**:

MultiKueue with scheduler when MultiKueueOrchestratedPreemption is enabled [It] should not trigger concurrent preemptions [area:multikueue, feature:multikueue]

**Link to failed CI job or steps to reproduce locally**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/9953/pull-kueue-test-integration-multikueue-main/2033955179371433984

**Failure message or logs**:
```
  [FAILED] Failed after 0.574s.
  The function passed to Consistently failed at /home/prow/go/src/sigs.k8s.io/kueue/test/integration/multikueue/scheduler/scheduler_test.go:637 with:
  Expected success, but got an error:
      <*errors.StatusError | 0xc002e96b40>: 
      workloads.kueue.x-k8s.io "job-low-job2-bdddb" not found
      {
          ErrStatus: {
              TypeMeta: {Kind: "", APIVersion: ""},
              ListMeta: {
                  SelfLink: "",
                  ResourceVersion: "",
                  Continue: "",
                  RemainingItemCount: nil,
              },
              Status: "Failure",
              Message: "workloads.kueue.x-k8s.io \"job-low-job2-bdddb\" not found",
              Reason: "NotFound",
              Details: {
                  Name: "job-low-job2-bdddb",
                  Group: "kueue.x-k8s.io",
                  Kind: "workloads",
                  UID: "",
                  Causes: nil,
                  RetryAfterSeconds: 0,
              },
              Code: 404,
          },
      }
  In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/multikueue/scheduler/scheduler_test.go:655 @ 03/17/26 17:25:35.413
```

**Anything else we need to know?**:

## Timeline

- 2026-03-17T17:31:53Z · @tenzen-y labels: added `kind/bug`, `kind/flake`
- 2026-03-17T17:32:21Z · @tenzen-y referenced in PR [#9953](https://github.com/kubernetes-sigs/kueue/pull/9953)

### 2026-03-17T17:35:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9954#issuecomment-4076762344)

cc @kshalot ptal

### 2026-03-17T18:16:56Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9954#issuecomment-4077038226)

/assign

I saw this once, made some changes and then re-ran the test locally in a loop and it did not flake. So I guess I got lucky then.

- 2026-03-17T18:16:59Z · @k8s-ci-robot assigned @kshalot
- 2026-03-19T06:08:43Z · @mbobrovskyi referenced in PR [#9994](https://github.com/kubernetes-sigs/kueue/pull/9994)
- 2026-03-25T13:03:06Z · @kshalot referenced in issue [#10101](https://github.com/kubernetes-sigs/kueue/issues/10101)

### 2026-03-27T13:06:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9954#issuecomment-4142457710)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/10081/pull-kueue-test-integration-multikueue-main/2037512650392342528

- 2026-03-27T13:06:47Z · @mimowo referenced in PR [#10081](https://github.com/kubernetes-sigs/kueue/pull/10081)
- 2026-03-27T18:35:20Z · @kshalot referenced in PR [#9670](https://github.com/kubernetes-sigs/kueue/pull/9670)
- 2026-04-03T07:08:39Z · @tenzen-y referenced in PR [#10287](https://github.com/kubernetes-sigs/kueue/pull/10287)

### 2026-04-07T15:03:16Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9954#issuecomment-4199995662)

This was addressed in https://github.com/kubernetes-sigs/kueue/pull/9670. I'll monitor the flakiness.

### 2026-04-08T11:09:59Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9954#issuecomment-4205807405)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-multikueue-main/2041810094642958336
This still fails on the same assert, pretty often actually

### 2026-04-08T11:10:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9954#issuecomment-4205811957)

/retitle MultiKueue with scheduler when MultiKueueOrchestratedPreemption is enabled [It] should not trigger concurrent preemptions [area:multikueue, feature:multikueue]

Including the full title for easier search in the existing issues

- 2026-04-08T11:10:55Z · @k8s-ci-robot changed the title from "Flaky Test: should not trigger concurrent preemptions [area:multikueue, feature:multikueue]"

### 2026-04-08T11:11:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9954#issuecomment-4205816564)

Another occurrence: https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-multikueue-main/2041628898977910784
/retitle Flaky test: MultiKueue with scheduler when MultiKueueOrchestratedPreemption is enabled [It] should not trigger concurrent preemptions [area:multikueue, feature:multikueue]

- 2026-04-08T11:11:45Z · @k8s-ci-robot changed the title from "MultiKueue with scheduler when MultiKueueOrchestratedPreemption is enabled [It] should not trigger concurrent preemptions [area:multikueue, feature:multikueue]"

### 2026-04-08T12:40:49Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9954#issuecomment-4206290305)

> Another occurrence: https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-multikueue-main/2041628898977910784 /retitle Flaky test: MultiKueue with scheduler when MultiKueueOrchestratedPreemption is enabled [It] should not trigger concurrent preemptions [area:multikueue, feature:multikueue]

@mimowo this looks more like https://github.com/kubernetes-sigs/kueue/issues/10304

### 2026-04-08T12:45:10Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9954#issuecomment-4206316114)

But it is indeed failing (https://testgrid.k8s.io/sig-scheduling#periodic-kueue-test-integration-multikueue-main). And I think I see why, only the e2e test was aligned in https://github.com/kubernetes-sigs/kueue/pull/9670 and not the integration test.

I'll make the change.

### 2026-04-16T08:07:26Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9954#issuecomment-4258385527)

/area multikueue

- 2026-04-16T08:07:29Z · @k8s-ci-robot labels: added `area/multikueue`

### 2026-04-17T09:15:52Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9954#issuecomment-4266762142)

/close

Looks like it's solved by https://github.com/kubernetes-sigs/kueue/pull/10367.

- 2026-04-17T09:15:58Z · @k8s-ci-robot closed this (completed)
- 2026-04-17T09:15:59Z · @k8s-ci-robot (bot): @kshalot: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9954#issuecomment-4266762726)
