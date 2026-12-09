---
kind: issue
number: 9952
title: "flaky test: Scheduler when ClusterQueue head has inadmissible workload sticky workload deleted, next workload can admit"
url: "https://github.com/kubernetes-sigs/kueue/issues/9952"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-03-17T16:27:29Z
updated: 2026-06-09T11:23:50Z
closed: 2026-06-09T11:23:50Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["andrewseif", "mimowo", "nerdeveloper", "TapanManu"]
mentioned: ["mimowo", "nerdeveloper", "tapanmanu"]
issue_type: null
parent: null
sub_issues: []
closed_by: [11861]
reactions: 0
comments: 7
---

# Issue #9952: flaky test: Scheduler when ClusterQueue head has inadmissible workload sticky workload deleted, next workload can admit

## Description

**Which test is flaking?**:
Scheduler when ClusterQueue head has inadmissible workload sticky workload deleted, next workload can admit

**Link to failed CI job or steps to reproduce locally**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/9947/pull-kueue-test-integration-baseline-release-0-16/2033935424635801600
**Failure message or logs**:
```
Scheduler Fair Sharing Suite: [It] Scheduler when ClusterQueue head has inadmissible workload sticky workload deleted, next workload can admit [feature:fairsharing] expand_less	14s
{Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/metrics.go:225 with:
Expected
    <int>: 0
to equal
    <int>: 1 failed [FAILED] Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/metrics.go:225 with:
Expected
    <int>: 0
to equal
    <int>: 1
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/scheduler/fairsharing/fair_sharing_test.go:945 @ 03/17/26 16:11:50.475
}
```

**Anything else we need to know?**:

## Timeline

- 2026-03-17T16:27:30Z · @mimowo labels: added `kind/bug`, `kind/flake`
- 2026-03-17T16:27:53Z · @mimowo referenced in PR [#9947](https://github.com/kubernetes-sigs/kueue/pull/9947)

### 2026-03-23T19:34:25Z · @nerdeveloper commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9952#issuecomment-4113199361)

@mimowo is this something we need to look into

### 2026-03-23T19:36:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9952#issuecomment-4113208573)

for sure, help with this flake is very welcome

### 2026-03-28T08:52:07Z · @TapanManu commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9952#issuecomment-4147647330)

@mimowo i did a check on this flaky test, tried to reproduce the issue in my local, but it seemed to be consistent and working, later i checked the CI logs 

The integration test sticky workload deleted, next workload can admit is experiencing a timing-related flake in Prow environments. The failure occurs because the 10-second Eventually timeout is reached before the sequence of 
**Delete Sticky -> Sync Cache -> Finish Eviction -> Reclaim Resources -> Admit Next** can complete under CI load.

**Evidence from Prow Logs**
A timestamp autopsy of the failed run (03/17/26 16:11:50) confirms that the Kueue controllers were functioning correctly, but were throttled by API event latency:

```
Test Failure (Timeout): 16:11:50.475

Borrowing Eviction Finished: 16:11:50.524 (+49ms after failure)

Sticky Workload Deletion Processed: 16:11:50.545 (+70ms after failure)

Resource Flavor Error: The logs show ResourceFlavor "on-demand" not found. This caused the Job reconciler to crash and retry multiple times (Cycles 930–937), consuming valuable time within the 10s window.

The Breakdown: The test reached its 10s limit exactly as the "roadblock" was being cleared. The scheduler was spinning in a tight loop (7 cycles in 72ms) waiting for the deletion event to propagate from the API server to the controller cache.
```
**Suggestion 1: Increase the Timeout (Immediate Mitigation)**
The 10-second timeout is too "tight" for complex preemption/deletion scenarios in a shared CI environment.

Action: Increase the timeout for the final admission check (util.ExpectAdmittedWorkloadsTotalMetric) to 20 or 30 seconds.

**Suggestion 2: Explicit Synchronization on Deletion**
Currently, the test triggers a deletion and immediately begins polling for the next workload's admission. This creates a race between the deletion sync and the admission timer.

Action: Add a synchronization step to wait until the stickyWorkload is confirmed as NotFound in the API server before starting the timer for the final admission check. This ensures the "Next" workload has a clean 10s window to be scheduled after the roadblock is removed.

Can we try and move forward with this approach ? cc @nerdeveloper please correct me if my analysis does not match with your inference ?

### 2026-04-03T04:44:03Z · @TapanManu commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9952#issuecomment-4181853436)

Hi @mimowo @nerdeveloper just checking if you had a chance to look onto the above analysis ?

### 2026-05-27T06:36:18Z · @andrewseif commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9952#issuecomment-4552012420)

@TapanManu maybe open a PR with the purposed fix?

### 2026-05-27T06:39:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9952#issuecomment-4552039710)

Let's try to go with suggestion 1, and then we can see if this issue returns.

- 2026-05-27T07:58:57Z · @mimowo referenced in issue [#11671](https://github.com/kubernetes-sigs/kueue/issues/11671)

### 2026-06-01T05:29:33Z · @TapanManu commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9952#issuecomment-4589810791)

sure, will open the PR for this, sorry for my late reply

- 2026-06-01T06:37:21Z · @TapanSedai referenced in PR [#11860](https://github.com/kubernetes-sigs/kueue/pull/11860)
- 2026-06-01T06:42:56Z · @TapanManu referenced in PR [#11861](https://github.com/kubernetes-sigs/kueue/pull/11861)
- 2026-06-09T11:23:50Z · @k8s-ci-robot closed this (completed)
