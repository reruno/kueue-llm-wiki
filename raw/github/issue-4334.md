---
kind: issue
number: 4334
title: "Add a column to multikueue indicating if it is connected to worker cluster"
url: "https://github.com/kubernetes-sigs/kueue/issues/4334"
state: closed
state_reason: completed
author: highpon
author_association: MEMBER
created: 2025-02-20T17:29:12Z
updated: 2025-02-25T17:36:31Z
closed: 2025-02-25T17:36:31Z
labels: ["kind/feature"]
milestone: null
assignees: ["highpon"]
participants: ["highpon"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [4335]
reactions: 0
comments: 1
---

# Issue #4334: Add a column to multikueue indicating if it is connected to worker cluster

## Description

**What would you like to be added**:
A column indicating if a multikueue is connected to worker cluster.

**Why is this needed**:
Currently using `kubectl get multikueueclusters.kueue.x-k8s.io` I cannot tell quickly if the multikueue is connected to worker cluster or not.

```
❯ kubectl get multikueueclusters.kueue.x-k8s.io
NAME                      AGE
multikueue-test-worker1   21m
```

## Timeline

- 2025-02-20T17:29:12Z · @highpon labels: added `kind/feature`

### 2025-02-20T17:29:22Z · @highpon commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4334#issuecomment-2672191610)

/assign

- 2025-02-20T17:29:25Z · @k8s-ci-robot assigned @highpon
- 2025-02-20T17:35:37Z · @highpon referenced in PR [#4335](https://github.com/kubernetes-sigs/kueue/pull/4335)
- 2025-02-25T17:36:32Z · @k8s-ci-robot closed this (completed)
