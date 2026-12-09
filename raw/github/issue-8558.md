---
kind: issue
number: 8558
title: "Ungater logs workload problems at Error level"
url: "https://github.com/kubernetes-sigs/kueue/issues/8558"
state: closed
state_reason: completed
author: mwielgus
author_association: MEMBER
created: 2026-01-13T09:40:59Z
updated: 2026-01-20T14:58:55Z
closed: 2026-01-20T14:58:55Z
labels: ["kind/bug", "priority/important-soon"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mimowo", "mwielgus", "tenzen-y"]
mentioned: ["mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8689]
reactions: 0
comments: 4
---

# Issue #8558: Ungater logs workload problems at Error level

## Description

**What happened**:

When index is missing in pods TAS ungater writes logs with stacktraces. 

```
{"level":"error","ts":"2025-12-30T13:12:21.50416257Z","caller":"tas/topology_ungater.go:415",
"msg":"failed to read rank information from Pods","controller":"tas_topology_ungater",
"namespace":"default","name":"job-tas-pause-job-mbmwb-96750",
"reconcileID":"636593ec-79a5-4d0b-b6e9-901f0a92a304",
"error":"label not found: no label \"[batch.kubernetes.io/job-completion-index\](http://batch.kubernetes.io/job-completion-index%5C)" for Pod \"default/tas-pause-job-mbmwb-cg2nd\"",
"stacktrace":"[sigs.k8s.io/kueue/pkg/controller/tas.readRanksIfAvailable\n\t/workspace/pkg/controller/tas/topology_ungater.go:415\nsigs.k8s.io/kueue/pkg/controller/tas.assignGatedPodsToDomains\n\t/workspace/pkg/controller/tas/topology_ungater.go:330\nsigs.k8s.io/kueue/pkg/controller/tas
(*topologyUngater).Reconcile\n\t/workspace/pkg/controller/tas/topology_ungater.go:222\nsigs.k8s.io/kueue/pkg/controller/core
(*leaderAwareReconciler).Reconcile\n\t/workspace/pkg/controller/core/leader_aware_reconciler.go:77\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).Reconcile\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:216\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).reconcileHandler\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:461\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).processNextWorkItem\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:421\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).Start.func1.1\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:296](http://sigs.k8s.io/kueue/pkg/controller/tas.readRanksIfAvailable%5Cn%5Ct/workspace/pkg/controller/tas/topology_ungater.go:415%5Cnsigs.k8s.io/kueue/pkg/controller/tas.assignGatedPodsToDomains%5Cn%5Ct/workspace/pkg/controller/tas/topology_ungater.go:330%5Cnsigs.k8s.io/kueue/pkg/controller/tas.%28*topologyUngater%29.Reconcile%5Cn%5Ct/workspace/pkg/controller/tas/topology_ungater.go:222%5Cnsigs.k8s.io/kueue/pkg/controller/core.%28*leaderAwareReconciler%29.Reconcile%5Cn%5Ct/workspace/pkg/controller/core/leader_aware_reconciler.go:77%5Cnsigs.k8s.io/controller-runtime/pkg/internal/controller.%28*Controller[...]%29.Reconcile%5Cn%5Ct/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:216%5Cnsigs.k8s.io/controller-runtime/pkg/internal/controller.%28*Controller[...]%29.reconcileHandler%5Cn%5Ct/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:461%5Cnsigs.k8s.io/controller-runtime/pkg/internal/controller.%28*Controller[...]%29.processNextWorkItem%5Cn%5Ct/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:421%5Cnsigs.k8s.io/controller-runtime/pkg/internal/controller.%28*Controller[...]%29.Start.func1.1%5Cn%5Ct/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:296)"}
```

**What you expected to happen**:

TAS ungater uses lower level and doesn't write stacktraces.

**How to reproduce it (as minimally and precisely as possible)**:

**Anything else we need to know?**:

## Timeline

- 2026-01-13T09:41:00Z · @mwielgus labels: added `kind/bug`
- 2026-01-13T12:55:38Z · @mwielgus changed the title from "Ungater logs workload problems at Error leve."

### 2026-01-13T17:42:56Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8558#issuecomment-3745603724)

So, do you want to eliminate the stack trace in the following at all? Personally, it is still beneficial in case of debugging. 
So, what about moving the stack trace to the debug logger instead of the error log?

```
"stacktrace":"[sigs.k8s.io/kueue/pkg/controller/tas.readRanksIfAvailable\n\t/workspace/pkg/controller/tas/topology_ungater.go:415\nsigs.k8s.io/kueue/pkg/controller/tas.assignGatedPodsToDomains\n\t/workspace/pkg/controller/tas/topology_ungater.go:330\nsigs.k8s.io/kueue/pkg/controller/tas
(*topologyUngater).Reconcile\n\t/workspace/pkg/controller/tas/topology_ungater.go:222\nsigs.k8s.io/kueue/pkg/controller/core
(*leaderAwareReconciler).Reconcile\n\t/workspace/pkg/controller/core/leader_aware_reconciler.go:77\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).Reconcile\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:216\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).reconcileHandler\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:461\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).processNextWorkItem\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:421\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).Start.func1.1\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:296](http://sigs.k8s.io/kueue/pkg/controller/tas.readRanksIfAvailable%5Cn%5Ct/workspace/pkg/controller/tas/topology_ungater.go:415%5Cnsigs.k8s.io/kueue/pkg/controller/tas.assignGatedPodsToDomains%5Cn%5Ct/workspace/pkg/controller/tas/topology_ungater.go:330%5Cnsigs.k8s.io/kueue/pkg/controller/tas.%28*topologyUngater%29.Reconcile%5Cn%5Ct/workspace/pkg/controller/tas/topology_ungater.go:222%5Cnsigs.k8s.io/kueue/pkg/controller/core.%28*leaderAwareReconciler%29.Reconcile%5Cn%5Ct/workspace/pkg/controller/core/leader_aware_reconciler.go:77%5Cnsigs.k8s.io/controller-runtime/pkg/internal/controller.%28*Controller[...]%29.Reconcile%5Cn%5Ct/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:216%5Cnsigs.k8s.io/controller-runtime/pkg/internal/controller.%28*Controller[...]%29.reconcileHandler%5Cn%5Ct/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:461%5Cnsigs.k8s.io/controller-runtime/pkg/internal/controller.%28*Controller[...]%29.processNextWorkItem%5Cn%5Ct/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:421%5Cnsigs.k8s.io/controller-runtime/pkg/internal/controller.%28*Controller[...]%29.Start.func1.1%5Cn%5Ct/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:296)"
```

cc @mimowo

### 2026-01-13T19:04:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8558#issuecomment-3745932893)

Are there error logs harmless? Maybe the scenario is using non-indexed k8s job in which case we dont have indexes and need to fallback to unranked?

 If so I wouldnt log stacktraces probably, even in debug. I think we can describe the situation in the log.

### 2026-01-14T13:31:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8558#issuecomment-3749582079)

/priority important-soon

- 2026-01-14T13:31:36Z · @k8s-ci-robot labels: added `priority/important-soon`
- 2026-01-19T15:53:44Z · @mimowo referenced in issue [#8669](https://github.com/kubernetes-sigs/kueue/issues/8669)

### 2026-01-20T10:40:06Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8558#issuecomment-3772195715)

/assign

- 2026-01-20T10:40:09Z · @k8s-ci-robot assigned @IrvingMg
- 2026-01-20T10:58:03Z · @IrvingMg referenced in PR [#8689](https://github.com/kubernetes-sigs/kueue/pull/8689)
- 2026-01-20T13:10:49Z · @IrvingMg referenced in PR [#8695](https://github.com/kubernetes-sigs/kueue/pull/8695)
- 2026-01-20T14:58:55Z · @k8s-ci-robot closed this (completed)
