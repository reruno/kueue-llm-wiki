---
kind: issue
number: 9621
title: "Kueue when Creating a Job With Queueing Should allow updating the workload's priority through the job"
url: "https://github.com/kubernetes-sigs/kueue/issues/9621"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-03-02T08:58:44Z
updated: 2026-03-04T18:32:20Z
closed: 2026-03-04T18:32:20Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["mimowo", "sohankunkerkar"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [9661]
reactions: 0
comments: 1
---

# Issue #9621: Kueue when Creating a Job With Queueing Should allow updating the workload's priority through the job

## Description

**Which test is flaking?**:
Kueue when Creating a Job With Queueing Should allow updating the workload's priority through the job
**Link to failed CI job or steps to reproduce locally**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/9617/pull-kueue-test-e2e-main-1-33/2028383367677874176
**Failure message or logs**:
```
End To End Suite: kindest/node:v1.33.7: [It] Kueue when Creating a Job With Queueing Should allow updating the workload's priority through the job [area:singlecluster, feature:job] expand_less	14s
{Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/job_test.go:534 with:
Expected
    <bool>: true
to be false failed [FAILED] Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/job_test.go:534 with:
Expected
    <bool>: true
to be false
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/job_test.go:535 @ 03/02/26 08:40:19.903
}
```

**Anything else we need to know?**:

## Timeline

- 2026-03-02T08:58:46Z · @mimowo labels: added `kind/bug`, `kind/flake`
- 2026-03-02T08:59:17Z · @mimowo referenced in PR [#9617](https://github.com/kubernetes-sigs/kueue/pull/9617)

### 2026-03-03T03:21:33Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9621#issuecomment-3988391452)

/assign

- 2026-03-03T03:21:35Z · @k8s-ci-robot assigned @sohankunkerkar
- 2026-03-03T19:04:52Z · @sohankunkerkar referenced in PR [#9661](https://github.com/kubernetes-sigs/kueue/pull/9661)
- 2026-03-04T18:32:20Z · @k8s-ci-robot closed this (completed)
