---
kind: issue
number: 8585
title: "MultiKueue: workloads from worker clusters are deleted prematurely"
url: "https://github.com/kubernetes-sigs/kueue/issues/8585"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-01-14T12:08:47Z
updated: 2026-01-15T08:07:38Z
closed: 2026-01-15T08:07:37Z
labels: ["kind/bug", "priority/important-soon"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi", "mszadkow", "mwielgus", "olekzabl", "yaroslava-serdiuk"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8592]
reactions: 0
comments: 9
---

# Issue #8585: MultiKueue: workloads from worker clusters are deleted prematurely

## Description

**What happened**:

NOTE: this is based on static code analysis for now, specifically of this code: https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/admissionchecks/multikueue/workload.go#L409-L420

This is quite important for the use-case of searching for capacity with ProvisioningRequests. Otherwise the we only run one ProvisiniongRequest at the time.

**What you expected to happen**:

Deletion of the other workers should be deferred only after one is admitted.

**Anything else we need to know?**:

Since this issue existed for long we should introduce a feature gate for safety.

I consider it a bug, becuase it was stated in the [KEP](https://github.com/kubernetes-sigs/kueue/tree/main/keps/693-multikueue#proposal) that we should wait until the workload is admitted, rather than quota reserving, sepecifically:

If a remote workload is **admitted** first, the job will be created in the remote cluster with a kueue.x-k8s.io/prebuilt-workload-name label pointing to that clone. Then it will remove the workloads from the remaining worker clusters and allow the single instance of the job to proceed. The workload will be also admitted in the management cluster.

## Timeline

- 2026-01-14T12:08:48Z · @mimowo labels: added `kind/bug`

### 2026-01-14T12:11:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8585#issuecomment-3749280929)

/assign @mbobrovskyi 
tentatively
cc @mszadkow @olekzabl @mwielgus @yaroslava-serdiuk

- 2026-01-14T12:11:49Z · @k8s-ci-robot assigned @mbobrovskyi

### 2026-01-14T13:16:21Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8585#issuecomment-3749523987)

/assign

- 2026-01-14T13:16:23Z · @k8s-ci-robot assigned @IrvingMg

### 2026-01-14T13:20:10Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8585#issuecomment-3749538524)

/unassign

- 2026-01-14T13:20:12Z · @k8s-ci-robot unassigned @mbobrovskyi

### 2026-01-14T13:30:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8585#issuecomment-3749577927)

/priority important-soon

- 2026-01-14T13:30:30Z · @k8s-ci-robot labels: added `priority/important-soon`

### 2026-01-14T14:20:38Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8585#issuecomment-3749786733)

Should this feature be in Alpha stage?

### 2026-01-14T14:22:25Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8585#issuecomment-3749794277)

I think this is a bug. IIUC the current implementation is inconsistent with the KEP, and I don't see a need for new API. Let me know if I'm missing something.

Since this behavior was for long we can use a feature gate for safety.

### 2026-01-14T14:38:44Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8585#issuecomment-3749872535)

Using Admitted rather than QuotaReserved should not have a difference for clusters which are not using custom admission checks.  

However, the current behavior of looking into QuotaReserved is currently broken when using provisioning requests, because we prefer to look for the capacity at the same time on all clusters, still first one wins. If one can limit the number of clusters to be checked in parallel, they can use the status.nominatedClusterNames.

### 2026-01-14T14:51:45Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8585#issuecomment-3749930455)

I think the question for Alpha was in regards to the feature gate. 

IIUC, we need to add a new feature gate, e.g.`MultiKueueWaitForWorkloadAdmitted`, which changes the condition to check from QuotaReserved to Admitted before cleaning up non-selected worker workloads. Should this start as Alpha?

### 2026-01-14T14:53:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8585#issuecomment-3749936939)

I see, but I  think with Beta, unless the. implementation proves to be very complex and risky

- 2026-01-14T16:04:58Z · @IrvingMg referenced in PR [#8592](https://github.com/kubernetes-sigs/kueue/pull/8592)
- 2026-01-15T08:07:38Z · @k8s-ci-robot closed this (completed)
- 2026-02-04T14:29:26Z · @mimowo referenced in PR [#8922](https://github.com/kubernetes-sigs/kueue/pull/8922)
- 2026-05-20T20:36:13Z · @olekzabl referenced in PR [#10784](https://github.com/kubernetes-sigs/kueue/pull/10784)
- 2026-10-23T23:11:46Z · @prash2512 referenced in issue [#17701](https://github.com/kubernetes-sigs/kueue/issues/17701)
