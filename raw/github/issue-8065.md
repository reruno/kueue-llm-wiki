---
kind: issue
number: 8065
title: "AccumulatedPastExecutionTimeSeconds keeps being counted even after workload is complete"
url: "https://github.com/kubernetes-sigs/kueue/issues/8065"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-12-03T21:43:49Z
updated: 2025-12-05T19:52:24Z
closed: 2025-12-05T19:52:24Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["kannon92"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 1
---

# Issue #8065: AccumulatedPastExecutionTimeSeconds keeps being counted even after workload is complete

## Description

**What happened**:

AccumlatedPastExecutionTimeSeconds should not be incremented if the workload is complete.

**What you expected to happen**:

Once the workload transitions to Completed I would expect the seconds to no longer be incremented.

**How to reproduce it (as minimally and precisely as possible)**:

Run a workload and see that the field keeps incrementing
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

- 2025-12-03T21:43:50Z · @kannon92 labels: added `kind/bug`

### 2025-12-03T21:45:10Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8065#issuecomment-3608972609)

I have a dirty branch so it may be a bug I introduced.

But filling it here as its fresh in my head.

- 2025-12-05T19:52:24Z · @kannon92 closed this (completed)
