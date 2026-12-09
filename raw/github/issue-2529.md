---
kind: issue
number: 2529
title: "Flaky e2e test for Pod groups"
url: "https://github.com/kubernetes-sigs/kueue/issues/2529"
state: closed
state_reason: completed
author: trasc
author_association: MEMBER
created: 2024-07-03T17:53:05Z
updated: 2024-07-03T18:31:19Z
closed: 2024-07-03T18:31:19Z
labels: ["kind/bug"]
milestone: null
assignees: ["trasc"]
participants: ["trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2530]
reactions: 0
comments: 1
---

# Issue #2529: Flaky e2e test for Pod groups

## Description

**What happened**:
For #2526 `End To End Suite: kindest/node:v1.30.0: [It] Pod groups when Single CQ Unscheduled Pod which is deleted can be replaced in group` failed in https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2526/pull-kueue-test-e2e-main-1-30/1808529251364769792.

```
{Timed out after 5.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/pod_test.go:326 with:
Expected
    <v1.PodPhase>: Pending
not to equal
    <v1.PodPhase>: Pending failed [FAILED] Timed out after 5.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/pod_test.go:326 with:
Expected
    <v1.PodPhase>: Pending
not to equal
    <v1.PodPhase>: Pending
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/pod_test.go:328 @ 07/03/24 16:02:55.772
}
```
**What you expected to happen**:

Not to fail

**How to reproduce it (as minimally and precisely as possible)**:

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-07-03T17:53:05Z · @trasc labels: added `kind/bug`

### 2024-07-03T17:53:14Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2529#issuecomment-2206898672)

/assign

- 2024-07-03T17:53:16Z · @k8s-ci-robot assigned @trasc
- 2024-07-03T18:07:02Z · @trasc referenced in PR [#2530](https://github.com/kubernetes-sigs/kueue/pull/2530)
- 2024-07-03T18:31:19Z · @k8s-ci-robot closed this (completed)
- 2025-03-05T13:48:20Z · @nasedil referenced in issue [#4505](https://github.com/kubernetes-sigs/kueue/issues/4505)
