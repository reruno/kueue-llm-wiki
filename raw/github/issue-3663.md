---
kind: issue
number: 3663
title: "TAS: API to support rank-based ordering for custom CRDs"
url: "https://github.com/kubernetes-sigs/kueue/issues/3663"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-11-27T08:53:42Z
updated: 2024-12-03T09:41:02Z
closed: 2024-12-03T09:41:02Z
labels: ["kind/feature"]
milestone: null
assignees: ["PBundyra"]
participants: ["mimowo", "PBundyra"]
mentioned: ["mwielgus", "mwysokin", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3704]
reactions: 0
comments: 3
---

# Issue #3663: TAS: API to support rank-based ordering for custom CRDs

## Description

**What would you like to be added**:

API which allows to use custom PodIndex labels for custom CRD jobs, without the incentive to use labels
reserved for kubernetes in the in-house Jobs.

**Why is this needed**:

* the current PodIndex labels lookup only work for "known" jobs with built-in integrations: [here](https://github.com/kubernetes-sigs/kueue/blob/560e4340b746aa811cec06b7a072a1a3faedc80f/pkg/controller/tas/topology_ungater.go#L425-L442)
* this will not work for in-house Jobs, unless the developers use the labels from other projects (like kubernetes.io/job-completion-index), which creates an unhealthy incentive in the long run
* This is part of the graduation plan for stable:  https://github.com/kubernetes-sigs/kueue/tree/main/keps/2724-topology-aware-scheduling#stable.

**Completion requirements**:

- [ ] KEP update
- [ ] API change
- [ ] Docs update

## Timeline

- 2024-11-27T08:53:42Z · @mimowo labels: added `kind/feature`

### 2024-11-27T08:53:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3663#issuecomment-2503280091)

The proposal is to extend the workload [PodSetTopologyRequest API](https://github.com/kubernetes-sigs/kueue/blob/560e4340b746aa811cec06b7a072a1a3faedc80f/apis/kueue/v1beta1/workload_types.go#L90C6-L90C27) with the following fields:
```golang
// PodIndexLabel indicates the name of the label indexing the pods. 
// For example, in the context of
// - kubernetes job this is: kubernetes.io/job-completion-index
// - JobSet: kubernetes.io/job-completion-index (inherited from Job)
// - Kubeflow: training.kubeflow.org/replica-index
PodIndexLabel *string

// SubGroupIndexLabel indicates the name of the label indexing the instances of replicated Jobs (groups)
// within a PodSet. For example, in the context of JobSet this is jobset.sigs.k8s.io/job-index.
SubGroupIndexLabel *string

// SubGroupIndexLabel indicates the count of replicated Jobs (groups) within a PodSet.
// For example, in the context of JobSet this value is read from jobset.sigs.k8s.io/replicatedjob-replicas.
SubGroupCount *int32
```

The values could be then set when implementing the `PodSets()` function in the `GenericJob` interface via the
`PodSetTopologyRequest` helper function like [here](https://github.com/kubernetes-sigs/kueue/blob/560e4340b746aa811cec06b7a072a1a3faedc80f/pkg/controller/jobs/job/job_controller.go#L256).

Then, the API could be read from TopologyUngater, instead of the lookups.

### 2024-11-27T08:54:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3663#issuecomment-2503280713)

cc @PBundyra @tenzen-y @mwielgus @mwysokin

- 2024-11-27T08:55:00Z · @mimowo referenced in issue [#3533](https://github.com/kubernetes-sigs/kueue/issues/3533)
- 2024-11-27T13:30:07Z · @mimowo referenced in PR [#3649](https://github.com/kubernetes-sigs/kueue/pull/3649)
- 2024-11-28T09:11:06Z · @mimowo referenced in issue [#3599](https://github.com/kubernetes-sigs/kueue/issues/3599)
- 2024-12-02T13:49:32Z · @PBundyra referenced in PR [#3704](https://github.com/kubernetes-sigs/kueue/pull/3704)

### 2024-12-02T13:51:11Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3663#issuecomment-2511600690)

/assign

- 2024-12-02T13:51:12Z · @k8s-ci-robot assigned @PBundyra
- 2024-12-03T09:41:02Z · @k8s-ci-robot closed this (completed)
