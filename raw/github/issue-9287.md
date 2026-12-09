---
kind: issue
number: 9287
title: "ReplicaRole is misreported by some components or not reported at all in logs"
url: "https://github.com/kubernetes-sigs/kueue/issues/9287"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-16T13:32:40Z
updated: 2026-02-24T10:25:38Z
closed: 2026-02-24T10:25:38Z
labels: ["kind/bug"]
milestone: null
assignees: ["IrvingMg"]
participants: ["gabesaba", "IrvingMg", "mimowo"]
mentioned: ["irvingmg"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9445]
reactions: 0
comments: 3
---

# Issue #9287: ReplicaRole is misreported by some components or not reported at all in logs

## Description

**What happened**:

I have some issues reporting the replica role, some that I found:
1. misreported for `queue/manager.go`, see: `queue/manager.go:722	Obtained ClusterQueue heads	{"replica-role": "follower", "schedulingCycle": 11, "count": 0}`
2. not reported by `jobframework/reconciler.go`, see: `jobframework/reconciler.go:803	stop walking up as the owner is not found	{"currentObj": {"name":"lws","namespace":"lws-e2e-gv6qm"}}`
3. misreported by `scheduler.go`, see `scheduler/scheduler.go:660	Workload successfully admitted and assigned flavors	{"replica-role": "follower", "schedulingCycle": 9, "workload": {"name":"leaderworkerset-lws-0-24c1f","namespace":"lws-e2e-gv6qm"}, "clusterQueue": {"name":"lws-cq-lws-e2e-gv6qm"}, "assignments": [{"name":"main","flavors":{"cpu":"lws-rf-lws-e2e-gv6qm"},"resourceUsage":{"cpu":"600m"},"count":3}]}` 

**What you expected to happen**:

ReplicaRole should be reported consistently for all components.

**How to reproduce it (as minimally and precisely as possible)**:

In our e2e tests: https://storage.googleapis.com/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-main-1-35/2023256437978828800/artifacts/run-test-e2e-singlecluster-1.35.0/kind-worker2/pods/kueue-system_kueue-controller-manager-699d8b5d8d-hwmq2_cdc3138a-daa4-4a7c-b434-d44f3b5de854/manager/0.log

## Timeline

- 2026-02-16T13:32:41Z · @mimowo labels: added `kind/bug`

### 2026-02-16T13:32:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9287#issuecomment-3908526681)

cc @IrvingMg

### 2026-02-16T15:10:29Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9287#issuecomment-3908997608)

/assign

- 2026-02-16T15:10:31Z · @k8s-ci-robot assigned @IrvingMg
- 2026-02-17T10:56:42Z · @mimowo referenced in issue [#9314](https://github.com/kubernetes-sigs/kueue/issues/9314)

### 2026-02-17T11:08:28Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9287#issuecomment-3914024506)

1 and 3 are the same, as they share the same `ctx`

- 2026-02-23T17:01:31Z · @IrvingMg referenced in PR [#9429](https://github.com/kubernetes-sigs/kueue/pull/9429)
- 2026-02-24T09:43:12Z · @IrvingMg referenced in PR [#9445](https://github.com/kubernetes-sigs/kueue/pull/9445)
- 2026-02-24T10:25:38Z · @k8s-ci-robot closed this (completed)
