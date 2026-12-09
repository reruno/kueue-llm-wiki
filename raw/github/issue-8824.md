---
kind: issue
number: 8824
title: "[flaky test] Pod controller interacting with scheduler Should schedule pod groups as they fit in their ClusterQueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/8824"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-01-27T15:01:41Z
updated: 2026-04-17T16:35:48Z
closed: 2026-04-17T16:35:47Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo", "Piyushkhobragade"]
mentioned: ["gabesaba", "kshalot", "ladicle", "mbobrovskyi", "pbundyra", "singularity23x0", "sohankunkerkar", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #8824: [flaky test] Pod controller interacting with scheduler Should schedule pod groups as they fit in their ClusterQueue

## Description

**Which test is flaking?**:
Pod controller interacting with scheduler Should schedule pod groups as they fit in their ClusterQueue

**Link to failed CI job or steps to reproduce locally**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/8818/pull-kueue-test-integration-baseline-main/2016160074942124032

**Failure message or logs**:
```
Pod Controller Suite: [It] Pod controller interacting with scheduler Should schedule pod groups as they fit in their ClusterQueue [job:pod, area:jobs] expand_less	11s
{Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/controller/jobs/pod/pod_controller_test.go:1866 with:
Expected
    <[]v1.PodSchedulingGate | len:2, cap:2>: [
        {
            Name: "kueue.x-k8s.io/admission",
        },
        {
            Name: "kueue.x-k8s.io/topology",
        },
    ]
to be empty failed [FAILED] Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/controller/jobs/pod/pod_controller_test.go:1866 with:
Expected
    <[]v1.PodSchedulingGate | len:2, cap:2>: [
        {
            Name: "kueue.x-k8s.io/admission",
        },
        {
            Name: "kueue.x-k8s.io/topology",
        },
    ]
to be empty
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/controller/jobs/pod/pod_controller_test.go:1867 @ 01/27/26 14:52:58.581
}
```

**Anything else we need to know?**:

## Timeline

- 2026-01-27T15:01:42Z · @mimowo labels: added `kind/bug`, `kind/flake`

### 2026-01-27T15:02:14Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8824#issuecomment-3805718706)

cc @sohankunkerkar @mbobrovskyi let me know if you have some ideas

- 2026-01-30T05:50:44Z · @Piyushkhobragade referenced in PR [#8884](https://github.com/kubernetes-sigs/kueue/pull/8884)

### 2026-01-30T05:52:25Z · @Piyushkhobragade commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8824#issuecomment-3821997814)

Opened a PR that fixes the flake by making topology gate removal deterministic.
The pod controller was relying on PodSetInfo history, which can be stale under
certain reconciliation orders and leave pods gated indefinitely.

Fixes #8824

- 2026-03-16T10:50:41Z · @mbobrovskyi referenced in PR [#9887](https://github.com/kubernetes-sigs/kueue/pull/9887)
- 2026-04-09T05:31:49Z · @mbobrovskyi referenced in PR [#10322](https://github.com/kubernetes-sigs/kueue/pull/10322)

### 2026-04-09T05:31:52Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8824#issuecomment-4211664131)

One more https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/10322/pull-kueue-test-integration-extended-main/2041798840230612992.

- 2026-04-15T09:28:51Z · @mimowo referenced in PR [#10458](https://github.com/kubernetes-sigs/kueue/pull/10458)

### 2026-04-15T09:29:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8824#issuecomment-4250885521)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/10458/pull-kueue-test-integration-baseline-release-0-17/2044036726346747904

- 2026-04-15T09:31:15Z · @mimowo referenced in issue [#10305](https://github.com/kubernetes-sigs/kueue/issues/10305)

### 2026-04-17T16:29:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8824#issuecomment-4269679839)

Ohhhh, I have analyzed the logs here based on https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/10458/pull-kueue-test-integration-baseline-release-0-17/2044036726346747904 and clearly the issue is with test isolation. 

The leakage is between the two consecutive tests which both use the same ClusterQueue: dev-clusterqueue:
- Should schedule pods as they fit in their ClusterQueue, namespace "pod-sched-namespace-2td5w"
- Should schedule pod groups as they fit in their ClusterQueue, namespace "pod-sched-namespace-sn8gs"

Now, we can see the Workload "dev-pods"  in the second test fails to schedule saying "2 more needed". Note that the workload requires 5 CPU, and the CQ also has 5 CPU capacity. It turns out the 2 CPUs are still eaten by the workload from the previous test, called "pod-dev-pod-cadd1" which was using 2 CPU, up until it released it at `2026-04-14T13:07:15.777389323Z` saying "Workload deleted; removing from cache". 

**Now, this is because freeing the cache would happen in Reconcile, asynchronously.**

However, this test was running the commit 6b639b71339478add6a7500606513ca1dda13e9b, which was before our recent fix 1212e99acfa0d55e69719b5b7df2883b5eadd10a on the 0.17 branch, coming from the PR https://github.com/kubernetes-sigs/kueue/pull/10518 which returned to the synchronous cleanup of the cache: https://github.com/kubernetes-sigs/kueue/pull/10518/changes#diff-60dd240c20adbd6a189d018d1c216c2d296730f446c341d8bf449fa6657964ffR1066-R1070

So, I think this interaction between tests is not fixed with the revert. Uff.

### 2026-04-17T16:33:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8824#issuecomment-4269703270)

Following up, because the test is using BestEffortFIFO, and the first scheduling attempt failed, due to the leaked workload usage, then there was no event that would trigger re-scheduling of the new workload.

One could say this is of low priority because on a production system the inflow of new workload would trigger re-scheduling loops, but this demonstrates how non-trivial it makes debugging when we cleanup cache in Reconcile asynchronously rather than in Delete.

cc @kshalot @Singularity23x0 @gabesaba @tenzen-y @PBundyra @Ladicle

### 2026-04-17T16:35:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8824#issuecomment-4269714322)

Finally, notably the test only was reported as flaky in 0.17 and main branches, never in 0.16 which also increases the confidence that it started with https://github.com/kubernetes-sigs/kueue/pull/8655. 

Let me close as I believe now the issue is fixed. We can re-open or create another one if I missed something and I'm wrong.
/close

- 2026-04-17T16:35:47Z · @k8s-ci-robot closed this (completed)
- 2026-04-17T16:35:48Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8824#issuecomment-4269714826)
