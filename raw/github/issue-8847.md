---
kind: issue
number: 8847
title: "Flaky Test: Workload controller with resource retention when manager is setup with long retention period should not delete the workload before retention period elapses [slow]"
url: "https://github.com/kubernetes-sigs/kueue/issues/8847"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2026-01-28T06:58:08Z
updated: 2026-02-19T08:46:11Z
closed: 2026-02-19T08:45:20Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #8847: Flaky Test: Workload controller with resource retention when manager is setup with long retention period should not delete the workload before retention period elapses [slow]

## Description

**Which test is flaking?**:

`Workload controller with resource retention when manager is setup with long retention period should not delete the workload before retention period elapses [slow]`

**First observed in** (PR or commit, if known):
https://github.com/kubernetes-sigs/kueue/pull/8845

**Link to failed CI job or steps to reproduce locally**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/8845/pull-kueue-test-integration-extended-release-0-16/2016398968849698816

**Failure message or logs**:

```shell
{Expected success, but got an error:
    <*errors.StatusError | 0xc000eca3c0>: 
    resourceflavors.kueue.x-k8s.io "on-demand" already exists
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
            Message: "resourceflavors.kueue.x-k8s.io \"on-demand\" already exists",
            Reason: "AlreadyExists",
            Details: {
                Name: "on-demand",
                Group: "kueue.x-k8s.io",
                Kind: "resourceflavors",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 409,
        },
    } failed [FAILED] Expected success, but got an error:
    <*errors.StatusError | 0xc000eca3c0>: 
    resourceflavors.kueue.x-k8s.io "on-demand" already exists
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
            Message: "resourceflavors.kueue.x-k8s.io \"on-demand\" already exists",
            Reason: "AlreadyExists",
            Details: {
                Name: "on-demand",
                Group: "kueue.x-k8s.io",
                Kind: "resourceflavors",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 409,
        },
    }
In [BeforeEach] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/controller/core/workload_controller_test.go:955 @ 01/28/26 06:40:03.632

There were additional failures detected after the initial failure. These are visible in the timeline
}
```

**Anything else we need to know?**:

## Timeline

- 2026-01-28T06:58:09Z · @tenzen-y labels: added `kind/bug`, `kind/flake`
- 2026-01-28T06:59:05Z · @tenzen-y referenced in PR [#8845](https://github.com/kubernetes-sigs/kueue/pull/8845)
- 2026-01-28T17:01:22Z · @tenzen-y referenced in PR [#8843](https://github.com/kubernetes-sigs/kueue/pull/8843)
- 2026-01-29T11:56:40Z · @IrvingMg referenced in PR [#8670](https://github.com/kubernetes-sigs/kueue/pull/8670)

### 2026-02-12T12:43:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8847#issuecomment-3890739836)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/9095/pull-kueue-test-integration-extended-main/2021920831256399872

- 2026-02-12T12:43:36Z · @mimowo referenced in PR [#9095](https://github.com/kubernetes-sigs/kueue/pull/9095)

### 2026-02-17T15:19:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8847#issuecomment-3915329913)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/9321/pull-kueue-test-integration-extended-main/2023776846776111104

- 2026-02-17T15:19:51Z · @mimowo referenced in PR [#9321](https://github.com/kubernetes-sigs/kueue/pull/9321)

### 2026-02-19T08:45:15Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8847#issuecomment-3925670080)

/close
because this original issue was solved as https://github.com/kubernetes-sigs/kueue/issues/8809
The ` resourceflavors.kueue.x-k8s.io "on-demand" already exists` was just a follow up affected test.

The most recent issue https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/9321/pull-kueue-test-integration-extended-main/2023776846776111104 is a different assert
```
{Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/metrics.go:293 with:
Expected
    <float64>: 1
to equal
    <float64>: 0 failed [FAILED] Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/metrics.go:293 with:
Expected
    <float64>: 1
to equal
    <float64>: 0
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/controller/core/workload_controller_test.go:1043 @ 02/17/26 15:17:39.147
}
```

, let me open dedicated issue.

- 2026-02-19T08:45:20Z · @k8s-ci-robot closed this (completed)
- 2026-02-19T08:45:21Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8847#issuecomment-3925670455)

### 2026-02-19T08:46:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8847#issuecomment-3925673958)

Opened https://github.com/kubernetes-sigs/kueue/issues/9358, to make it clear which assert we are debugging now.
