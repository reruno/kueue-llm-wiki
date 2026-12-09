---
kind: issue
number: 1814
title: "[MultiKueue] in around 30min intervals error message is logged during normal operation"
url: "https://github.com/kubernetes-sigs/kueue/issues/1814"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-03-08T10:08:20Z
updated: 2024-03-13T08:00:12Z
closed: 2024-03-13T08:00:12Z
labels: ["kind/bug"]
milestone: null
assignees: ["trasc"]
participants: ["mimowo", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1823]
reactions: 0
comments: 1
---

# Issue #1814: [MultiKueue] in around 30min intervals error message is logged during normal operation

## Description

**What happened**:

During normal operation MultiKueue logs errors repeatedly every 30min per cluster:
```
{"level":"error","ts":"2024-03-06T08:21:44.586427722Z","caller":"multikueue/multikueuecluster.go:200","msg":"Cannot get workload key","clusterName":"multikueue-test-worker2","watchKind":"jobset.x-k8s.io/v1alpha2, Kind=JobSet","jobKind":"/, Kind=","error":"not a jobset","stacktrace":"sigs.k8s.io/kueue/pkg/controller/admissionchecks/multikueue.(*remoteClient).startWatcher.func1\n\t/workspace/pkg/controller/admissionchecks/multikueue/multikueuecluster.go:200"}
```
Longer example here: https://github.com/kubernetes-sigs/kueue/pull/1806#issuecomment-1980342324.

**What you expected to happen**:

No error logs reported during normal operation.

**How to reproduce it (as minimally and precisely as possible)**:

Run MultiKueue as described in https://github.com/kubernetes-sigs/kueue/issues/1787. Tested on GKE

**Anything else we need to know?**:

This is a follow up to https://github.com/kubernetes-sigs/kueue/issues/1787

**Environment**:
- Kubernetes version (use `kubectl version`): 1.28.3-gke.1286000
- Kueue version (use `git describe --tags --dirty --always`): master build
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-03-08T10:08:20Z · @mimowo labels: added `kind/bug`

### 2024-03-08T10:09:40Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1814#issuecomment-1985412699)

/assign trasc
we discussed this already and planned as a follow up, reporting for visibility

- 2024-03-08T10:09:42Z · @k8s-ci-robot assigned @trasc
- 2024-03-12T08:13:49Z · @trasc referenced in PR [#1823](https://github.com/kubernetes-sigs/kueue/pull/1823)
- 2024-03-13T08:00:12Z · @k8s-ci-robot closed this (completed)
- 2024-03-13T08:32:30Z · @trasc referenced in PR [#1827](https://github.com/kubernetes-sigs/kueue/pull/1827)
