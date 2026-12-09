---
kind: issue
number: 8822
title: "[flaky test] Scheduler when ClusterQueue head has inadmissible workload workload which fits behind ClusterQueue head is able to admit"
url: "https://github.com/kubernetes-sigs/kueue/issues/8822"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-01-27T14:32:01Z
updated: 2026-01-27T16:29:55Z
closed: 2026-01-27T16:29:55Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["mimowo", "sohankunkerkar"]
mentioned: ["mbobrovskyi", "mimowo", "sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8825]
reactions: 0
comments: 3
---

# Issue #8822: [flaky test] Scheduler when ClusterQueue head has inadmissible workload workload which fits behind ClusterQueue head is able to admit

## Description

**Which test is flaking?**:

Scheduler when ClusterQueue head has inadmissible workload workload which fits behind ClusterQueue head is able to admit

**Link to failed CI job or steps to reproduce locally**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-release-0-15/2016142045285978112
**Failure message or logs**:
```
Scheduler Fair Sharing Suite: [It] Scheduler when ClusterQueue head has inadmissible workload workload which fits behind ClusterQueue head is able to admit [feature:fairsharing] expand_less	16s
{Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:808 with:
Expected
    <float64>: 1000
to equal
    <float64>: 0 failed [FAILED] Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:808 with:
Expected
    <float64>: 1000
to equal
    <float64>: 0
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/singlecluster/scheduler/fairsharing/fair_sharing_test.go:908 @ 01/27/26 13:53:31.486
}
```

**Anything else we need to know?**:

## Timeline

- 2026-01-27T14:32:02Z · @mimowo labels: added `kind/bug`, `kind/flake`

### 2026-01-27T14:32:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8822#issuecomment-3805557932)

cc @sohankunkerkar @mbobrovskyi  it looks similar to the recenly fixed bug

### 2026-01-27T15:07:35Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8822#issuecomment-3805745582)

@mimowo Yup, we need a similar fix for that test too.

### 2026-01-27T15:07:40Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8822#issuecomment-3805746029)

/assign

- 2026-01-27T15:07:42Z · @k8s-ci-robot assigned @sohankunkerkar
- 2026-01-27T16:10:37Z · @sohankunkerkar referenced in PR [#8825](https://github.com/kubernetes-sigs/kueue/pull/8825)
- 2026-01-27T16:29:55Z · @k8s-ci-robot closed this (completed)
