---
kind: issue
number: 9611
title: "[release-0.15] Scheduler when Handling clusterQueue events Should re-enqueue by the update event of ClusterQueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/9611"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2026-03-02T05:38:15Z
updated: 2026-03-02T22:00:25Z
closed: 2026-03-02T22:00:24Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["sohankunkerkar", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #9611: [release-0.15] Scheduler when Handling clusterQueue events Should re-enqueue by the update event of ClusterQueue

## Description

**Which test is flaking?**:

Scheduler Suite: [It] Scheduler when Handling clusterQueue events Should re-enqueue by the update event of ClusterQueue

**Link to failed CI job or steps to reproduce locally**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-release-0-15/2027016273371598848

**Failure message or logs**:
```shell
{Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:577 with:
pending_workloads with status=inadmissible
Expected
    <int>: 3
to be <=
    <int>: 2 failed [FAILED] Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:577 with:
pending_workloads with status=inadmissible
Expected
    <int>: 3
to be <=
    <int>: 2
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/singlecluster/scheduler/scheduler_test.go:901 @ 02/26/26 14:02:14.99
}
```

**Anything else we need to know?**:

## Timeline

- 2026-03-02T05:38:16Z · @tenzen-y labels: added `kind/bug`, `kind/flake`

### 2026-03-02T21:54:21Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9611#issuecomment-3987129680)

/assign

- 2026-03-02T21:54:24Z · @k8s-ci-robot assigned @sohankunkerkar

### 2026-03-02T22:00:19Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9611#issuecomment-3987159230)

https://github.com/kubernetes-sigs/kueue/pull/9639 should fixed the issue.
/close

- 2026-03-02T22:00:24Z · @k8s-ci-robot closed this (completed)
- 2026-03-02T22:00:25Z · @k8s-ci-robot (bot): @sohankunkerkar: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9611#issuecomment-3987159818)
