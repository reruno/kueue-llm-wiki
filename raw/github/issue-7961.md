---
kind: issue
number: 7961
title: "[flaky test] Fair Sharing when the cluster queue starts borrowing should update the ClusterQueue.status.fairSharing.weightedShare"
url: "https://github.com/kubernetes-sigs/kueue/issues/7961"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-27T13:44:53Z
updated: 2025-11-28T01:28:23Z
closed: 2025-11-28T01:28:23Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["mimowo", "sohankunkerkar"]
mentioned: ["sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7976]
reactions: 0
comments: 1
---

# Issue #7961: [flaky test] Fair Sharing when the cluster queue starts borrowing should update the ClusterQueue.status.fairSharing.weightedShare

## Description

/kind flake

**What happened**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7953/pull-kueue-test-e2e-main-1-34/1994032552188317696

**What you expected to happen**:
no fail
**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:

```
End To End Suite: kindest/node:v1.34.0: [It] Fair Sharing when the cluster queue starts borrowing should update the ClusterQueue.status.fairSharing.weightedShare expand_less	11s
{Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/fair_sharing_test.go:114 with:
Expected
    <int32>: 0
to equal
    <int32>: 4 failed [FAILED] Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/fair_sharing_test.go:114 with:
Expected
    <int32>: 0
to equal
    <int32>: 4
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/fair_sharing_test.go:125 @ 11/27/25 13:32:09.589
}
```

## Timeline

- 2025-11-27T13:44:54Z · @mimowo labels: added `kind/bug`
- 2025-11-27T13:44:56Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-11-27T13:46:29Z · @mimowo referenced in PR [#7953](https://github.com/kubernetes-sigs/kueue/pull/7953)

### 2025-11-27T15:06:25Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7961#issuecomment-3586356518)

/assign @sohankunkerkar

- 2025-11-27T15:06:27Z · @k8s-ci-robot assigned @sohankunkerkar
- 2025-11-27T21:56:25Z · @sohankunkerkar referenced in PR [#7976](https://github.com/kubernetes-sigs/kueue/pull/7976)
- 2025-11-28T01:28:23Z · @k8s-ci-robot closed this (completed)
