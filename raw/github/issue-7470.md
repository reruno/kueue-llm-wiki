---
kind: issue
number: 7470
title: "[flaky test] Scheduler when ClusterQueue head has inadmissible workload sticky workload deleted, next workload can admit"
url: "https://github.com/kubernetes-sigs/kueue/issues/7470"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-31T06:48:11Z
updated: 2025-11-12T17:09:42Z
closed: 2025-11-12T17:09:42Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "pajakd"]
mentioned: ["pajakd"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7604]
reactions: 0
comments: 8
---

# Issue #7470: [flaky test] Scheduler when ClusterQueue head has inadmissible workload sticky workload deleted, next workload can admit

## Description

/kind flake

**What happened**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7447/pull-kueue-test-integration-baseline-main/1984049822797139968
**What you expected to happen**:
no failure
**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:
```
Scheduler Fair Sharing Suite: [It] Scheduler when ClusterQueue head has inadmissible workload sticky workload deleted, next workload can admit expand_less	14s
{Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:695 with:
Expected
    <int>: 0
to equal
    <int>: 1 failed [FAILED] Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:695 with:
Expected
    <int>: 0
to equal
    <int>: 1
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/scheduler/fairsharing/fair_sharing_test.go:982 @ 10/31/25 00:25:41.377
}
```

## Timeline

- 2025-10-31T06:48:12Z · @mimowo labels: added `kind/bug`
- 2025-10-31T06:48:14Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-10-31T06:48:30Z · @mimowo referenced in PR [#7447](https://github.com/kubernetes-sigs/kueue/pull/7447)
- 2025-10-31T08:02:33Z · @mimowo referenced in issue [#7471](https://github.com/kubernetes-sigs/kueue/issues/7471)

### 2025-11-03T19:49:15Z · @pajakd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7470#issuecomment-3482247584)

So, https://github.com/kubernetes-sigs/kueue/pull/7325 did not solve the flakiness of this integration test. 

What I see in the logs of the failed run is that more than 2 preemptions "want to happen" because the sticky workload initiates two preemptions before its deleted and then 2 more are needed for the last workload to get in.

But we expect exactly 2 preemptions in the test and we don't complete the other 2 preemptions and that is why the last workload cannot get admitted.

Now I think that the original intention of the code I changed in https://github.com/kubernetes-sigs/kueue/pull/7325 

```
gomega.Eventually(func(g gomega.Gomega) {
	util.FinishEvictionsOfAnyWorkloadsInCq(ctx, k8sClient, cq2)
	util.ExpectAdmittedWorkloadsTotalMetric(cq1, "", 1)
	util.ExpectClusterQueueWeightedShareMetric(cq1, 0)
	util.ExpectClusterQueueWeightedShareMetric(cq2, 0)
}, util.Timeout, util.Interval).Should(gomega.Succeed())
```
was to allow for any number of preemptions  and check the metrics every second. But the ExpectMetric functions have the Eventually block in them which would burn the whole 10 timeout which was the reason of the original flakiness.

To solve this we could for example directly check the metrics in the Eventually block instead of using the ExpectClusterQueueWeightedShareMetric and ExpectAdmittedWorkloadsTotalMetric helper functions.

### 2025-11-04T07:32:00Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7470#issuecomment-3484262359)

@pajakd do you want to fix it?

### 2025-11-04T07:52:10Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7470#issuecomment-3484356296)

Thank you for the summary @pajakd. It seems to me that the code just didn't wait for the second preemption, and I can see an explanation which is simple to fix. Basically use the set in FinishEvictionOfWorkloadsInCQ for `finished` (FinishEvictionsOfAnyWorkloadsInCq should also return set). Currently we only have a counter, and as a result we may double-count the same workload. We may double-count because the event handler in the test code may not yet get the updated Workload, even though the patch already succeeded.

### 2025-11-04T09:21:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7470#issuecomment-3484832798)

/assign
Let me try

- 2025-11-04T09:21:03Z · @k8s-ci-robot assigned @mimowo
- 2025-11-04T09:26:11Z · @mimowo referenced in PR [#7520](https://github.com/kubernetes-sigs/kueue/pull/7520)
- 2025-11-04T09:28:53Z · @mimowo referenced in PR [#7521](https://github.com/kubernetes-sigs/kueue/pull/7521)

### 2025-11-04T13:22:22Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7470#issuecomment-3485987404)

/unassign
in case someone wants to pick it up.
I tried this approach: https://github.com/kubernetes-sigs/kueue/pull/7521, but it still flakes. So, while we may merge the improvement to the helper it will not fix the issue

EDIT: oh maybe the issue is that the first of the preempted workloads has time to get re-admitted before the other gets preempted...

- 2025-11-04T13:22:24Z · @k8s-ci-robot unassigned @mimowo
- 2025-11-04T15:42:35Z · @mimowo referenced in PR [#7528](https://github.com/kubernetes-sigs/kueue/pull/7528)

### 2025-11-04T15:43:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7470#issuecomment-3486657157)

For now I just submit https://github.com/kubernetes-sigs/kueue/pull/7528 which seems reasonable anyway to make sure we are not double-counting.

### 2025-11-10T08:33:15Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7470#issuecomment-3510153146)

/assign

- 2025-11-10T08:33:17Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-11-11T12:38:27Z · @mbobrovskyi referenced in PR [#7604](https://github.com/kubernetes-sigs/kueue/pull/7604)

### 2025-11-12T07:50:53Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7470#issuecomment-3520510622)

> EDIT: oh maybe the issue is that the first of the preempted workloads has time to get re-admitted before the other gets preempted...

That’s exactly what happens. The priority of the workloads in `cq2` and the expected workload is the same. We could increase the priority of the expected workload, but I’m not sure that would reflect the correct behavior for this test case.

- 2025-11-12T17:09:42Z · @k8s-ci-robot closed this (completed)
