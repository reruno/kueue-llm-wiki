---
kind: issue
number: 6416
title: "LocalQueue controller logs ClusterQueues"
url: "https://github.com/kubernetes-sigs/kueue/issues/6416"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-08-04T10:01:28Z
updated: 2025-08-05T13:25:40Z
closed: 2025-08-05T13:25:40Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [6421]
reactions: 0
comments: 1
---

# Issue #6416: LocalQueue controller logs ClusterQueues

## Description

**What happened**:
In the logs of LocalQueue controller there are not only LocalQueues but also ClusterQueues 

**What you expected to happen**:

**How to reproduce it (as minimally and precisely as possible)**:
E.g. see the AFS tests:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6400/pull-kueue-test-integration-baseline-main/1952288809257275392

```2025-08-04T08:55:16.610360678Z	LEVEL(-2)	core/localqueue_controller.go:152	Reconcile LocalQueue	{"controller": "localqueue_controller", "namespace": "core-q5vjw", "name": "cq1", "reconcileID": "7e5c06f6-7e33-4669-90e4-e34e0f822672"}```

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

- 2025-08-04T10:01:29Z · @PBundyra labels: added `kind/bug`

### 2025-08-04T12:15:58Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6416#issuecomment-3150373940)

I've found the reason of that, and it's detail that comes from FS integration tests only. I'll create a PR to fix it

- 2025-08-04T12:17:49Z · @PBundyra referenced in PR [#6421](https://github.com/kubernetes-sigs/kueue/pull/6421)
- 2025-08-05T13:25:41Z · @k8s-ci-robot closed this (completed)
