---
kind: issue
number: 1258
title: "Some integration tests don't set all indexes"
url: "https://github.com/kubernetes-sigs/kueue/issues/1258"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-10-25T19:50:20Z
updated: 2023-10-26T11:47:11Z
closed: 2023-10-26T11:47:11Z
labels: ["kind/bug"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1266]
reactions: 0
comments: 1
---

# Issue #1258: Some integration tests don't set all indexes

## Description

**What happened**:

In integration tests logs, you might find the following errors:
```
Index with name field:.metadata.parentWorkload does not existUnable to list child jobs
```

```
  2023-10-25T19:42:43.924182458Z	ERROR	workload-reconciler	workload/resources.go:112	Failed adjusting requests for LimitRanges	{"workload": {"name":"pod-test-pod-9fd67","namespace":"pod-namespace-wxtrr"}, "queue": "test-queue", "status": "admitted", "clusterQueue": "cluster-queue", "error": "Index with name field:spec.hasContainerType does not exist"}
```

Although the test succeeds (probably because the test doesn't depend on these reconcilers), this pollutes the logs.

**What you expected to happen**:

No errors related to indexes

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

- 2023-10-25T19:50:20Z · @alculquicondor labels: added `kind/bug`

### 2023-10-25T19:50:28Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1258#issuecomment-1779950997)

/assign @trasc

- 2023-10-25T19:50:30Z · @k8s-ci-robot assigned @trasc
- 2023-10-26T10:01:29Z · @trasc referenced in PR [#1266](https://github.com/kubernetes-sigs/kueue/pull/1266)
- 2023-10-26T11:47:11Z · @k8s-ci-robot closed this (completed)
