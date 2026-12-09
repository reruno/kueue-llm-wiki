---
kind: issue
number: 9750
title: "LeaderWorkerSet integration when LeaderWorkerSet created with Restart Policy should only recreate the deleted pod when policy is set to NoneRestartPolicy"
url: "https://github.com/kubernetes-sigs/kueue/issues/9750"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-03-09T08:53:24Z
updated: 2026-03-18T14:34:34Z
closed: 2026-03-18T14:34:34Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["mimowo", "vladikkuzn"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [9755]
reactions: 0
comments: 1
---

# Issue #9750: LeaderWorkerSet integration when LeaderWorkerSet created with Restart Policy should only recreate the deleted pod when policy is set to NoneRestartPolicy

## Description

**Which test is flaking?**:
LeaderWorkerSet integration when LeaderWorkerSet created with Restart Policy should only recreate the deleted pod when policy is set to NoneRestartPolicy
**Link to failed CI job or steps to reproduce locally**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-release-0-16-1-34/2030157647042318336
**Failure message or logs**:
```

End To End Suite: kindest/node:v1.34.3: [It] LeaderWorkerSet integration when LeaderWorkerSet created with Restart Policy should only recreate the deleted pod when policy is set to NoneRestartPolicy [area:singlecluster, feature:leaderworkerset] expand_less	1m24s
{Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/leaderworkerset_test.go:1217 with:
only the deleted pod should be recreated with NoneRestartPolicy
Expected
    <int>: 0
to equal
    <int>: 1 failed [FAILED] Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/leaderworkerset_test.go:1217 with:
only the deleted pod should be recreated with NoneRestartPolicy
Expected
    <int>: 0
to equal
    <int>: 1
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/leaderworkerset_test.go:1219 @ 03/07/26 06:03:28.417
}
```

**Anything else we need to know?**:

## Timeline

- 2026-03-09T08:53:25Z · @mimowo labels: added `kind/bug`, `kind/flake`

### 2026-03-09T10:04:40Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9750#issuecomment-4022598284)

/assign

- 2026-03-09T10:04:42Z · @k8s-ci-robot assigned @vladikkuzn
- 2026-03-09T10:35:59Z · @vladikkuzn referenced in PR [#9755](https://github.com/kubernetes-sigs/kueue/pull/9755)
- 2026-03-18T14:34:35Z · @k8s-ci-robot closed this (completed)
