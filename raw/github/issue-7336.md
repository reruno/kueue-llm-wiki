---
kind: issue
number: 7336
title: "\"Nominate Worker Clusters with Incremental Dispatcher\" is constantly logged for all workloads at V3"
url: "https://github.com/kubernetes-sigs/kueue/issues/7336"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-21T10:02:39Z
updated: 2025-11-13T09:15:44Z
closed: 2025-11-13T09:15:44Z
labels: ["kind/bug"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow"]
mentioned: ["mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7619]
reactions: 0
comments: 4
---

# Issue #7336: "Nominate Worker Clusters with Incremental Dispatcher" is constantly logged for all workloads at V3

## Description

**What happened**:

This log line is constantly logged for all workloads: "Nominate Worker Clusters with Incremental Dispatcher"

**What you expected to happen**:

Log this line only for: MultiKueue workload which is QuotaReserved (and not Finished etc)

**How to reproduce it (as minimally and precisely as possible)**:

Just see our e2e logs (not for MultiKueue even), eg:

https://storage.googleapis.com/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7318/pull-kueue-test-e2e-main-1-34/1980552609731186688/artifacts/run-test-e2e-singlecluster-1.34.0/kind-worker2/pods/kueue-system_kueue-controller-manager-74948d5f78-8jhm2_9cd4181b-f4d6-4f03-b951-1eecff8060b6/manager/0.log

**Anything else we need to know?**:

```
2025-10-21T08:49:55.133092469Z stderr F 2025-10-21T08:49:55.132883577Z	LEVEL(-3)	workloaddispatcher/incrementaldispatcher.go:77	Nominate Worker Clusters with Incremental Dispatcher	{"controller": "multikueue_incremental_dispatcher", "controllerGroup": "kueue.x-k8s.io", "controllerKind": "Workload", "Workload": {"name":"job-admission-checked-job-42f2a","namespace":"e2e-metrics-qtdfr"}, "namespace": "e2e-metrics-qtdfr", "name": "job-admission-checked-job-42f2a", "reconcileID": "b8d97723-347d-4740-bee5-f61c4382e49f"}
2025-10-21T08:49:55.133127589Z stderr F 2025-10-21T08:49:55.132932997Z	LEVEL(-3)	workloaddispatcher/incrementaldispatcher.go:80	Not a Incremental Dispatcher, skip the reconciliation	{"controller": "multikueue_incremental_dispatcher", "controllerGroup": "kueue.x-k8s.io", "controllerKind": "Workload", "Workload": {"name":"job-admission-checked-job-42f2a","namespace":"e2e-metrics-qtdfr"}, "namespace": "e2e-metrics-qtdfr", "name": "job-admission-checked-job-42f2a", "reconcileID": "b8d97723-347d-4740-bee5-f61c4382e49f", "dispatcherName": "kueue.x-k8s.io/multikueue-dispatcher-all-at-once"}
```

## Timeline

- 2025-10-21T10:02:40Z · @mimowo labels: added `kind/bug`

### 2025-10-21T10:02:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7336#issuecomment-3425739662)

cc @mszadkow

### 2025-10-23T13:04:00Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7336#issuecomment-3436818026)

/assign

- 2025-10-23T13:04:02Z · @k8s-ci-robot assigned @mszadkow

### 2025-10-27T08:41:52Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7336#issuecomment-3450084834)

/unassign

- 2025-10-27T08:41:55Z · @k8s-ci-robot unassigned @mszadkow

### 2025-11-12T11:06:47Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7336#issuecomment-3521379185)

/assign

- 2025-11-12T11:06:49Z · @k8s-ci-robot assigned @mszadkow
- 2025-11-12T16:43:12Z · @mszadkow referenced in PR [#7619](https://github.com/kubernetes-sigs/kueue/pull/7619)
- 2025-11-13T09:15:44Z · @k8s-ci-robot closed this (completed)
- 2025-11-13T12:27:41Z · @mszadkow referenced in PR [#7638](https://github.com/kubernetes-sigs/kueue/pull/7638)
