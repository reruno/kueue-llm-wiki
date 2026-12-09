---
kind: issue
number: 244
title: "maybe data inconsistent when `UpdateWorkload`"
url: "https://github.com/kubernetes-sigs/kueue/issues/244"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2022-05-03T05:06:30Z
updated: 2022-05-03T08:00:02Z
closed: 2022-05-03T08:00:02Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["kerthcet"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 0
---

# Issue #244: maybe data inconsistent when `UpdateWorkload`

## Description

**What happened**:
Some confusing here: https://github.com/kubernetes-sigs/kueue/blob/4ec686fa7dde59579db3eb6ba699831e3bed18ac/pkg/cache/cache.go#L314-L334
Assuming that both oldWl and newWl's `Admission` already set, so when we run `c.cleanupAssumedState(oldWl)`,  we'll remove the oldWl from `assumedWorkloads`,  but we will not add newWl back to the `assumedWorkloads`, it seems inconsistent.
IIRC, we should handle like this:
```
	if newWl.Spec.Admission == nil {
		c.cleanupAssumedState(oldWl)
		return nil
	}
``` 
**What you expected to happen**:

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

- 2022-05-03T05:06:30Z · @kerthcet labels: added `kind/bug`
- 2022-05-03T08:00:03Z · @kerthcet closed this (completed)
