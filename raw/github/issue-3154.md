---
kind: issue
number: 3154
title: "[Flaky test]  RayCluster controller Should reconcile RayClusters"
url: "https://github.com/kubernetes-sigs/kueue/issues/3154"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-09-27T17:16:23Z
updated: 2024-09-27T17:17:17Z
closed: 2024-09-27T17:17:15Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mimowo"]
mentioned: ["mbobrovskyi", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #3154: [Flaky test]  RayCluster controller Should reconcile RayClusters

## Description

**What happened**:

test flaked on unrelated branch: https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/3132/pull-kueue-test-integration-main/1839710600372948992

**What you expected to happen**:

No random failures

**How to reproduce it (as minimally and precisely as possible)**:

repeat the build on CI

**Anything else we need to know?**:

```
{Timed out after 5.001s.
Expected
    <bool>: false
to be true failed [FAILED] Timed out after 5.001s.
Expected
    <bool>: false
to be true
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/controller/jobs/raycluster/raycluster_controller_test.go:192 @ 09/27/24 17:05:36.027
}
```

## Timeline

- 2024-09-27T17:16:23Z · @mimowo labels: added `kind/bug`

### 2024-09-27T17:16:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3154#issuecomment-2379731369)

/kind flake
/cc @mbobrovskyi @trasc

- 2024-09-27T17:16:38Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-09-27T17:17:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3154#issuecomment-2379732242)

Oh, duplicate of https://github.com/kubernetes-sigs/kueue/issues/3144
/close

- 2024-09-27T17:17:15Z · @k8s-ci-robot closed this (completed)
- 2024-09-27T17:17:16Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3154#issuecomment-2379732395)
