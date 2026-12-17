---
kind: issue
number: 9616
title: "Terminate forever pending pods for node replacement"
url: "https://github.com/kubernetes-sigs/kueue/issues/9616"
state: closed
state_reason: completed
author: "j-skiba"
author_association: MEMBER
created: 2026-03-02T07:31:37Z
updated: 2026-03-18T10:16:38Z
closed: 2026-03-18T10:16:38Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["j-skiba"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [9615, 9710]
reactions: 0
comments: 0
---

# Issue #9616: Terminate forever pending pods for node replacement

## Description

**What happened**:

After pods are assigned to some node by topology assignment and before are ungated (and given `nodeSelector` for that specific node) it might happen that in between these two events a node can be tainted or become `NotReady`. In such scenario these pods would be stuck in `Pending` state as they are bound to a node by `nodeSelector` but will not be scheduled on a node because of a taint or `NotReady` condition.

 Pods would be stuck like this and replacement pods would not be created because the existing pending pods are still waiting to be scheduled.

That is necessary for node replacement mechanism to work as expected. Currently topology assignment for a workload will be updated but the pods will stay `Pending` forever until deleted manually.

**What you expected to happen**:

We should handle such pods as described here - https://github.com/kubernetes-sigs/kueue/blob/main/keps/2724-topology-aware-scheduling/README.md#tainted-nodes-treatment

**How to reproduce it (as minimally and precisely as possible)**:

https://github.com/kubernetes-sigs/kueue/pull/9615 - shown here as an e2e test

**Anything else we need to know?**:
---

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2026-03-02T07:31:38Z · @j-skiba labels: added `kind/bug`
- 2026-03-02T07:31:47Z · @j-skiba referenced in PR [#9615](https://github.com/kubernetes-sigs/kueue/pull/9615)
- 2026-03-13T11:13:00Z · @olekzabl referenced in PR [#9710](https://github.com/kubernetes-sigs/kueue/pull/9710)
- 2026-03-18T10:16:38Z · @k8s-ci-robot closed this (completed)
- 2026-12-17T00:40:13Z · @vincent0426 referenced in PR [#21312](https://github.com/kubernetes-sigs/kueue/pull/21312)
