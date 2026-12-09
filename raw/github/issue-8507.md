---
kind: issue
number: 8507
title: "[flaky integration test] Preemption In a single ClusterQueue Should preempt Workloads with lower priority when there is not enough quota"
url: "https://github.com/kubernetes-sigs/kueue/issues/8507"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-01-09T17:38:10Z
updated: 2026-01-12T16:10:13Z
closed: 2026-01-12T16:10:13Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["mimowo", "sohankunkerkar"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [8543]
reactions: 0
comments: 1
---

# Issue #8507: [flaky integration test] Preemption In a single ClusterQueue Should preempt Workloads with lower priority when there is not enough quota

## Description

**Which test is flaking?**:

Preemption In a single ClusterQueue Should preempt Workloads with lower priority when there is not enough quota

**First observed in** (PR or commit, if known):

**Link to failed CI job or steps to reproduce locally**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/8505/pull-kueue-test-integration-baseline-main/2009675285502365696
**Failure message or logs**:
```
Scheduler Suite: [It] Preemption In a single ClusterQueue Should preempt Workloads with lower priority when there is not enough quota expand_less	1m33s
{Timed out after 45.005s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:121 with:
Error matcher expects an error.  Got:
    <nil>: nil failed [FAILED] Timed out after 45.005s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:121 with:
Error matcher expects an error.  Got:
    <nil>: nil
In [AfterEach] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/scheduler/preemption_test.go:88 @ 01/09/26 17:28:40.003

There were additional failures detected after the initial failure. These are visible in the timeline
}
```

**Anything else we need to know?**:

## Timeline

- 2026-01-09T17:38:12Z · @mimowo labels: added `kind/bug`, `kind/flake`
- 2026-01-09T17:38:23Z · @mimowo referenced in PR [#8505](https://github.com/kubernetes-sigs/kueue/pull/8505)

### 2026-01-11T06:03:59Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8507#issuecomment-3734070220)

/assign

- 2026-01-11T06:04:01Z · @k8s-ci-robot assigned @sohankunkerkar
- 2026-01-12T14:16:37Z · @sohankunkerkar referenced in PR [#8543](https://github.com/kubernetes-sigs/kueue/pull/8543)
- 2026-01-12T16:10:13Z · @k8s-ci-robot closed this (completed)
