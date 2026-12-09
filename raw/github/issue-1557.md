---
kind: issue
number: 1557
title: "Pod group: Replacement Pods should be added as Workload owners"
url: "https://github.com/kubernetes-sigs/kueue/issues/1557"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-01-08T19:06:27Z
updated: 2024-02-06T14:34:16Z
closed: 2024-02-06T14:34:16Z
labels: ["kind/bug"]
milestone: null
assignees: ["mimowo"]
participants: ["alculquicondor", "mimowo"]
mentioned: ["achernevskii", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1683]
reactions: 0
comments: 3
---

# Issue #1557: Pod group: Replacement Pods should be added as Workload owners

## Description

**What happened**:

When a Pod fails, it can be replaced with a new pod. However, the new pod doesn't become an owner of the Workload.

This could lead to a Workload from disappearing before all the Pod finalizers have been removed.

**What you expected to happen**:

The replacement Pod should be owner of the Workload. Excess pods should not be owners.

**How to reproduce it (as minimally and precisely as possible)**:

1. Create pod group
2. Fail one pod
3. Create replacement pod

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

- 2024-01-08T19:06:27Z · @alculquicondor labels: added `kind/bug`

### 2024-01-08T19:06:32Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1557#issuecomment-1881664839)

cc @achernevskii

### 2024-01-25T15:27:07Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1557#issuecomment-1910437034)

From @mimowo:

re-admitted workload gets deleted after completing. This is because the replacement pods don't become owners of the workload. So the workload gets deleted by garbage-collector very quickly

- 2024-01-25T15:41:19Z · @alculquicondor referenced in PR [#1638](https://github.com/kubernetes-sigs/kueue/pull/1638)

### 2024-01-26T17:32:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1557#issuecomment-1912426178)

/assign
I would like to give it a try, continuing tasks related to pod groups

- 2024-01-26T17:32:26Z · @k8s-ci-robot assigned @mimowo
- 2024-02-05T08:50:52Z · @mimowo referenced in PR [#1683](https://github.com/kubernetes-sigs/kueue/pull/1683)
- 2024-02-06T14:34:16Z · @k8s-ci-robot closed this (completed)
