---
kind: issue
number: 4374
title: "[Flaky test] LeaderWorkerSet created should allow to scale down LeaderReadyStartupPolicy"
url: "https://github.com/kubernetes-sigs/kueue/issues/4374"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-02-24T10:53:42Z
updated: 2025-02-26T08:40:33Z
closed: 2025-02-26T08:40:33Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4388]
reactions: 1
comments: 1
---

# Issue #4374: [Flaky test] LeaderWorkerSet created should allow to scale down LeaderReadyStartupPolicy

## Description

/kind flake 

**What happened**:

The test failed on unrelated PR: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/4368/pull-kueue-test-e2e-main-1-32/1893968484795158528

**What you expected to happen**:

No random failures

**How to reproduce it (as minimally and precisely as possible)**:

Run on CI

**Anything else we need to know?**:

```
{Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:103 with:
Error matcher expects an error.  Got:
    <nil>: nil failed [FAILED] Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:103 with:
Error matcher expects an error.  Got:
    <nil>: nil
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/leaderworkerset_test.go:425 @ 02/24/25 10:28:43.548
}
```
This is e2e test `pull-kueue-test-e2e-main-1-32` so maybe the timeout of 10s is not enough, I would suggest to try incrementing it.

## Timeline

- 2025-02-24T10:53:42Z · @mimowo labels: added `kind/bug`
- 2025-02-24T10:53:45Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-02-24T10:53:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4374#issuecomment-2678059833)

/assign @mbobrovskyi 
PTAL

- 2025-02-24T10:53:58Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-02-25T08:06:20Z · @mbobrovskyi referenced in PR [#4388](https://github.com/kubernetes-sigs/kueue/pull/4388)
- 2025-02-26T08:40:33Z · @k8s-ci-robot closed this (completed)
