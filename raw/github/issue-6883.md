---
kind: issue
number: 6883
title: "[flaky test] StatefulSet created should allow to change queue name if ReadyReplicas"
url: "https://github.com/kubernetes-sigs/kueue/issues/6883"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-09-17T08:36:31Z
updated: 2025-12-05T17:28:59Z
closed: 2025-12-05T17:28:59Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mimowo", "sohankunkerkar"]
mentioned: ["irvingmg", "mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4799]
reactions: 0
comments: 3
---

# Issue #6883: [flaky test] StatefulSet created should allow to change queue name if ReadyReplicas

## Description

**What happened**:

failure https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-main-1-34/1968220530033037312

**What you expected to happen**:
no failure
**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:

```
End To End Suite: kindest/node:v1.34.0: [It] StatefulSet integration when StatefulSet created should allow to change queue name if ReadyReplicas=0 expand_less	47s
{Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/statefulset_test.go:377 with:
Expected
    <int32>: 0
to equal
    <int32>: 3 failed [FAILED] Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/statefulset_test.go:377 with:
Expected
    <int32>: 0
to equal
    <int32>: 3
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/statefulset_test.go:378 @ 09/17/25 08:12:43.533
}
```

## Timeline

- 2025-09-17T08:36:33Z · @mimowo labels: added `kind/bug`

### 2025-09-17T08:36:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6883#issuecomment-3301943805)

/kind flake
cc @mbobrovskyi who worked on the StatefulSet integration so may have some ideas

- 2025-09-17T08:36:57Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-09-23T17:49:37Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6883#issuecomment-3324991580)

It looks like the approach discussed in https://github.com/kubernetes-sigs/kueue/issues/5041 didn't help much. Are we open to increase the timeout to `VeryLongTimeout` and see if that helps?

- 2025-11-03T20:30:26Z · @sohankunkerkar referenced in PR [#7512](https://github.com/kubernetes-sigs/kueue/pull/7512)

### 2025-11-04T09:46:16Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6883#issuecomment-3484947580)

I think this is likely the same issue as solved in https://github.com/kubernetes-sigs/kueue/pull/7479

so we would add here https://github.com/kubernetes-sigs/kueue/pull/7479/files#diff-a223a8237dd26861e7b3bbfa6f4fd1bb35636045af13214b6a01f4b5f24b4116R143-R146 the analogous check.

cc @IrvingMg @mbobrovskyi 

EDIT: My comment is related to the new PR attempting to fix: https://github.com/kubernetes-sigs/kueue/pull/7512

- 2025-11-05T12:56:08Z · @sohankunkerkar referenced in issue [#7366](https://github.com/kubernetes-sigs/kueue/issues/7366)
- 2025-12-05T12:06:50Z · @mimowo referenced in PR [#8040](https://github.com/kubernetes-sigs/kueue/pull/8040)
- 2025-12-05T15:54:36Z · @mbobrovskyi referenced in PR [#4799](https://github.com/kubernetes-sigs/kueue/pull/4799)
- 2025-12-05T17:28:59Z · @k8s-ci-robot closed this (completed)
