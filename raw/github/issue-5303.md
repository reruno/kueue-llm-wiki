---
kind: issue
number: 5303
title: "[flaky test] Job when Creating a Job should admit a Job to TAS Block if Rack preferred"
url: "https://github.com/kubernetes-sigs/kueue/issues/5303"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-05-20T15:45:39Z
updated: 2025-10-03T15:40:55Z
closed: 2025-10-03T15:40:54Z
labels: ["kind/bug", "kind/flake", "lifecycle/rotten"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #5303: [flaky test] Job when Creating a Job should admit a Job to TAS Block if Rack preferred

## Description

/kind flake

**What happened**:

failure on periodic build https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-tas-release-0-10/1924774246098145280

**What you expected to happen**:

no failure

**How to reproduce it (as minimally and precisely as possible)**:

ci

**Anything else we need to know?**:

```
{Timed out after 45.004s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/tas/job_test.go:170 with:
Expected
    <[]v1.Condition | len:2, cap:4>: [
        {
            Type: "QuotaReserved",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2025-05-20T10:43:38Z,
            },
            Reason: "QuotaReserved",
            Message: "Quota reserved in ClusterQueue cluster-queue",
        },
        {
            Type: "Admitted",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2025-05-20T10:43:38Z,
            },
            Reason: "Admitted",
            Message: "The workload is admitted",
        },
    ]
to have condition Finished and status True failed [FAILED] Timed out after 45.004s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/tas/job_test.go:170 with:
Expected
    <[]v1.Condition | len:2, cap:4>: [
        {
            Type: "QuotaReserved",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2025-05-20T10:43:38Z,
            },
            Reason: "QuotaReserved",
            Message: "Quota reserved in ClusterQueue cluster-queue",
        },
        {
            Type: "Admitted",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2025-05-20T10:43:38Z,
            },
            Reason: "Admitted",
            Message: "The workload is admitted",
        },
    ]
to have condition Finished and status True
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/tas/job_test.go:171 @ 05/20/25 10:44:23.398
}
```

## Timeline

- 2025-05-20T15:45:40Z · @mimowo labels: added `kind/bug`
- 2025-05-20T15:45:42Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-05-29T13:33:42Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5303#issuecomment-2919415659)

/assign

- 2025-05-29T13:33:44Z · @k8s-ci-robot assigned @mszadkow

### 2025-06-05T14:34:56Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5303#issuecomment-2944788136)

Seems that pods were admitted, 

```
2025-05-20T10:43:38.178734131Z stderr F 2025-05-20T10:43:38.178449777Z	LEVEL(-2)	workload-reconciler	core/workload_controller.go:689	Workload update event	{"workload": {"name":"job-test-job-df7af","namespace":"e2e-tas-job-5774d"}, "queue": "main", "status": "admitted", "prevStatus": "pending", "clusterQueue": "cluster-queue"}
```

but never ungated as this was logged several times for the failed test.

```
2025-05-20T10:44:23.478382532Z stderr F 2025-05-20T10:44:23.47821949Z	ERROR	tas/topology_ungater.go:385	failed to read rank information from Pods	{"controller": "tas_topology_ungater", "controllerGroup": "kueue.x-k8s.io", "controllerKind": "Workload", "Workload": {"name":"job-test-job-df7af","namespace":"e2e-tas-job-5774d"}, "namespace": "e2e-tas-job-5774d", "name": "job-test-job-df7af", "reconcileID": "a2e470b3-a0ca-40a8-973d-c6c510a6c5ca", "workload": "e2e-tas-job-5774d/job-test-job-df7af", "error": "label not found: no label \"batch.kubernetes.io/job-completion-index\" for Pod \"e2e-tas-job-5774d/test-job-wjc9b\""}
2025-05-20T10:44:23.478393062Z stderr F sigs.k8s.io/kueue/pkg/controller/tas.readRanksIfAvailable
2025-05-20T10:44:23.478398152Z stderr F 	/workspace/pkg/controller/tas/topology_ungater.go:385
2025-05-20T10:44:23.478403492Z stderr F sigs.k8s.io/kueue/pkg/controller/tas.assignGatedPodsToDomains
2025-05-20T10:44:23.478408172Z stderr F 	/workspace/pkg/controller/tas/topology_ungater.go:302
2025-05-20T10:44:23.478452392Z stderr F sigs.k8s.io/kueue/pkg/controller/tas.(*topologyUngater).Reconcile
2025-05-20T10:44:23.478458763Z stderr F 	/workspace/pkg/controller/tas/topology_ungater.go:182
2025-05-20T10:44:23.478463533Z stderr F sigs.k8s.io/kueue/pkg/controller/core.(*leaderAwareReconciler).Reconcile
2025-05-20T10:44:23.478467883Z stderr F 	/workspace/pkg/controller/core/leader_aware_reconciler.go:77
2025-05-20T10:44:23.478473053Z stderr F sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).Reconcile
2025-05-20T10:44:23.478477593Z stderr F 	/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:116
2025-05-20T10:44:23.478482223Z stderr F sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).reconcileHandler
2025-05-20T10:44:23.478486713Z stderr F 	/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:303
2025-05-20T10:44:23.478491473Z stderr F sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).processNextWorkItem
2025-05-20T10:44:23.478496023Z stderr F 	/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:263
2025-05-20T10:44:23.478500663Z stderr F sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).Start.func2.2
2025-05-20T10:44:23.478505613Z stderr F 	/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:224
```

It happened first time in the job history and it's really hard to accompany this with any change that should occur before May 20th.

It doesn't make sense because, that would require feature to be turned off...
```go
func (j *Job) PodSets() []kueue.PodSet {
[...]
	if features.Enabled(features.TopologyAwareScheduling) {
		podSet.TopologyRequest = jobframework.PodSetTopologyRequest(
			&j.Spec.Template.ObjectMeta,
			ptr.To(batchv1.JobCompletionIndexAnnotation),
			nil, nil,
		)
	}
```

Checking further, no success in reproduction so far.

- 2025-09-03T14:57:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5303#issuecomment-3249614248)
- 2025-09-03T14:57:37Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-10-03T15:29:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5303#issuecomment-3366192558)
- 2025-10-03T15:29:22Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-10-03T15:40:49Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5303#issuecomment-3366224928)

/close
We don't have any logs to investigate at this point, and we don't have more reports of the issue repeating itself.

Since then there have been a couple of improvements to the stability of e2e tests for TAS, for example making sure Pods from previous Jobs are deleted before starting a new one. So, I suspect it is already fixed.

Let's re-open if this reoccurs.

- 2025-10-03T15:40:54Z · @k8s-ci-robot closed this (completed)
- 2025-10-03T15:40:55Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5303#issuecomment-3366225178)
