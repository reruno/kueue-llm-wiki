---
kind: issue
number: 9591
title: "Scheduler when Requeueing Inadmissible Workloads Should collapse requeue requests to ClusterQueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/9591"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-27T17:06:43Z
updated: 2026-03-02T18:52:54Z
closed: 2026-03-02T18:52:54Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["mimowo", "sohankunkerkar"]
mentioned: ["gabesaba", "sebastianhayashi", "sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9598]
reactions: 0
comments: 2
---

# Issue #9591: Scheduler when Requeueing Inadmissible Workloads Should collapse requeue requests to ClusterQueue

## Description

**Which test is flaking?**:
 Scheduler when Requeueing Inadmissible Workloads Should collapse requeue requests to ClusterQueue
**Link to failed CI job or steps to reproduce locally**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/9528/pull-kueue-test-integration-baseline-release-0-15/2027424372553158656
**Failure message or logs**:
```
Scheduler Inadmissible Requeueing Suite: [It] Scheduler when Requeueing Inadmissible Workloads Should collapse requeue requests to ClusterQueue expand_less	15s
{Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:577 with:
pending_workloads with status=inadmissible
Expected
    <int>: 3
to be <=
    <int>: 2 failed [FAILED] Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:577 with:
pending_workloads with status=inadmissible
Expected
    <int>: 3
to be <=
    <int>: 2
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/scheduler/inadmissible/requeueing_test.go:83 @ 02/27/26 16:59:55.868
}
```

## Timeline

- 2026-02-27T17:06:44Z · @mimowo labels: added `kind/bug`, `kind/flake`
- 2026-02-27T17:07:08Z · @mimowo referenced in PR [#9528](https://github.com/kubernetes-sigs/kueue/pull/9528)

### 2026-02-27T17:08:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9591#issuecomment-3974054810)

cc @gabesaba @sohankunkerkar @Sebastianhayashi

- 2026-02-27T17:08:17Z · @mimowo referenced in issue [#9526](https://github.com/kubernetes-sigs/kueue/issues/9526)

### 2026-02-28T07:24:21Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9591#issuecomment-3976585788)

/assign

- 2026-02-28T07:24:23Z · @k8s-ci-robot assigned @sohankunkerkar
- 2026-02-28T07:39:10Z · @sohankunkerkar referenced in PR [#9598](https://github.com/kubernetes-sigs/kueue/pull/9598)
- 2026-03-02T05:36:19Z · @tenzen-y referenced in issue [#9610](https://github.com/kubernetes-sigs/kueue/issues/9610)
- 2026-03-02T18:52:54Z · @k8s-ci-robot closed this (completed)
