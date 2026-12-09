---
kind: issue
number: 1954
title: "Does ClusterQueueFromLocalQueue need lock?"
url: "https://github.com/kubernetes-sigs/kueue/issues/1954"
state: closed
state_reason: completed
author: "lowang-bh"
author_association: MEMBER
created: 2024-04-06T04:42:14Z
updated: 2024-04-15T08:05:00Z
closed: 2024-04-12T15:21:21Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["lowang-bh", "PBundyra", "trasc"]
mentioned: ["pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1978]
reactions: 0
comments: 2
---

# Issue #1954: Does ClusterQueueFromLocalQueue need lock?

## Description

**What happened**:

As code shows, it does not lock and unlock when calling `ClusterQueueFromLocalQueue`.

```go
func (m *Manager) ClusterQueueFromLocalQueue(lqName string) (string, error) {
	if lq, ok := m.localQueues[lqName]; ok {
		return lq.ClusterQueue, nil
	}
	return "", errQueueDoesNotExist
}
```
**What you expected to happen**:
May be it need to lock first.

**How to reproduce it (as minimally and precisely as possible)**:

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`): master branch
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-04-06T04:42:14Z · @lowang-bh labels: added `kind/bug`

### 2024-04-11T14:51:36Z · @trasc commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1954#issuecomment-2049877548)

In my opinion yes, but maybe @PBundyra knows more about the subject, also it can help to merge the functionality with the one of `func (m *Manager) ClusterQueueForWorkload(wl *kueue.Workload) (string, bool) `.

- 2024-04-12T14:51:59Z · @PBundyra referenced in PR [#1978](https://github.com/kubernetes-sigs/kueue/pull/1978)
- 2024-04-12T15:21:22Z · @k8s-ci-robot closed this (completed)

### 2024-04-15T08:05:00Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1954#issuecomment-2056051591)

Thank you for catching that. Indeed it should lock first.
