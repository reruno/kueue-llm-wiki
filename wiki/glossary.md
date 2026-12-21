---
type: Glossary
title: Glossary
description: Definitions of Kueue terms, code names, abbreviations and project process words, with the distinctions that people confuse most.
tags: [start-here]
sources:
  - id: kueue-docs-concepts
    resource: https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/site/content/en/docs/concepts/_index.md
  - id: site-content-en-docs-concepts-admission.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/site/content/en/docs/concepts/admission.md
  - id: site-content-en-docs-concepts-workload.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/site/content/en/docs/concepts/workload.md
  - id: site-content-en-docs-concepts-cluster_queue.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/site/content/en/docs/concepts/cluster_queue.md
  - id: site-content-en-docs-concepts-cohort.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/site/content/en/docs/concepts/cohort.md
  - id: site-content-en-docs-concepts-preemption-_index.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/site/content/en/docs/concepts/preemption/_index.md
  - id: site-content-en-docs-concepts-preemption-configurable_preemption.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/site/content/en/docs/concepts/preemption/configurable_preemption.md
  - id: site-content-en-docs-concepts-elastic_workload.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/site/content/en/docs/concepts/elastic_workload.md
  - id: site-content-en-docs-concepts-concurrent_admission.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/site/content/en/docs/concepts/concurrent_admission.md
  - id: site-content-en-docs-concepts-dynamic_quota_orchestration.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/site/content/en/docs/concepts/dynamic_quota_orchestration.md
  - id: site-content-en-docs-concepts-multikueue.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/site/content/en/docs/concepts/multikueue.md
  - id: apis-kueue-v1beta2-workload_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go
  - id: apis-kueue-v1beta2-clusterqueue_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/clusterqueue_types.go
  - id: apis-kueue-v1beta2-admissioncheck_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/admissioncheck_types.go
  - id: apis-config-v1beta2-configuration_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/config/v1beta2/configuration_types.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go
  - id: pkg-workload-workload.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/workload.go
  - id: pkg-workloadslicing-workloadslicing.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workloadslicing/workloadslicing.go
  - id: pkg-controller-jobframework-interface.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/interface.go
  - id: pkg-constants-constants.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/constants/constants.go
  - id: pkg-controller-constants-constants.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/constants/constants.go
  - id: .github-PULL_REQUEST_TEMPLATE.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/.github/PULL_REQUEST_TEMPLATE.md
  - id: OWNERS
    resource: https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/OWNERS
  - id: README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/README.md
  - id: apis-kueue-v1beta2-constants.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/constants.go
  - id: pkg-scheduler-flavorassigner-assignment.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/flavorassigner/assignment.go
  - id: pkg-scheduler-assignment-plannerfactory-planner_factory.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/assignment/plannerfactory/planner_factory.go
  - id: pkg-cache-scheduler-was-simulator_factory.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/was/simulator_factory.go
  - id: pkg-cache-scheduler-was-virtual_pods.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/was/virtual_pods.go
  - id: pkg-scheduler-preemption-preemption_oracle.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/preemption_oracle.go
  - id: cmd-experimental-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/experimental/README.md
  - id: pr-15412
    resource: https://github.com/kubernetes-sigs/kueue/pull/15412
  - id: pkg-cache-scheduler-tas_residual_pods.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/tas_residual_pods.go
  - id: apis-config-v1beta2-configuration_types.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/config/v1beta2/configuration_types.go#L451
  - id: pkg-controller-tas-topology_controller.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/tas/topology_controller.go#L126
generated: { by: kueue-llm-wiki/claude, at: "2026-12-21T09:44:51Z" }
x-code-commit: "a3b839e52762f045b814769e0ea8cf9434a12a34"
---

# Glossary

This page defines the words that people use when they work on Kueue.
It covers the API objects, the scheduling terms, the code names, and the project process.
Each entry gives a short definition first.
When they apply, the entry then gives the code name and its path, and the feature gate and its stage on `main`.
Last, it links to the wiki pages with more detail.
Paths are relative to the root of the `kubernetes-sigs/kueue` repository.
Feature gate stages come from `pkg/features/kube_features.go` at the commit in `sources`.[^pkg-features-kube_features.go]

## Common confusions

Read this table first. Each row names two or more terms that people mix up, and links to the entries that separate them.

| Terms | The difference in one sentence |
| :---- | :---- |
| [Quota reservation](#quota-reservation) vs [admission](#admission) | Quota reservation locks quota in a ClusterQueue; admission comes after it, when all AdmissionChecks are `Ready` and the job can start. |
| [Eviction](#eviction) vs [preemption](#preemption) vs [deactivation](#deactivation) | Eviction removes the quota from an admitted Workload for any reason; preemption is one reason for eviction; deactivation sets `spec.active: false`, so Kueue evicts and does not requeue. |
| [Workload](#workload) vs [job](#job) | The job is the user object (for example `batch/v1` Job); the Workload is the Kueue object that represents the job for quota and admission. |
| [Nominal quota](#nominal-quota) vs [borrowingLimit](#borrowinglimit) vs [lendingLimit](#lendinglimit) | Nominal quota is what the ClusterQueue owns; `borrowingLimit` caps what it can take from the Cohort; `lendingLimit` caps what it gives to the Cohort. |
| [ResourceFlavor](#resourceflavor) vs [flavor fungibility](#flavor-fungibility) | A ResourceFlavor is an object that describes a kind of resource; flavor fungibility is the ClusterQueue policy for when the scheduler tries the next flavor. |
| [ClusterQueue](#clusterqueue) vs [Cohort](#cohort) vs [hierarchical Cohorts](#hierarchical-cohorts) | A ClusterQueue owns quota and admits Workloads; a Cohort is a group that shares unused quota; hierarchical Cohorts make a tree of Cohorts. |
| [AdmissionCheck](#admissioncheck) vs [ProvisioningRequest](#provisioningrequest) | An AdmissionCheck is a generic gate after quota reservation; ProvisioningRequest is one built-in AdmissionCheck that asks the Cluster Autoscaler for nodes. |
| [WaitForPodsReady](#waitforpodsready) vs [admission](#admission) | Admission lets the Pods start; WaitForPodsReady then evicts the Workload if its Pods do not become ready in time. |
| [PodSet](#podset) vs [PodSetAssignment](#podsetassignment) | A PodSet is a request in `spec.podSets`; a PodSetAssignment is the result for that PodSet in `status.admission`. |
| [WorkloadSlice](#workloadslice) vs [Variant Workload](#variant-workload) | A WorkloadSlice is a new Workload for a job that scales up; a Variant is a copy of a Parent Workload that tries one ResourceFlavor. |
| [Requeueing](#requeueing) vs [re-admission](#re-admission) | Requeueing puts a pending Workload back in its queue; re-admission is a later admission of a Workload after an eviction. |
| [Kueue scheduler](#kueue-scheduler) vs [kube-scheduler](#kube-scheduler) | The Kueue scheduler decides on quota for Workloads; kube-scheduler puts Pods on nodes. |
| [Workload priority](#workload-priority) vs [Pod priority](#workload-priority) | Kueue uses the Workload priority for queueing and preemption; kube-scheduler uses the Pod priority for Pod preemption. |
| [Partial admission](#partial-admission) vs [partial preemption](#partial-preemption) | Partial admission admits fewer Pods at the start; partial preemption shrinks an admitted PodSet later. |
| [Workload-Aware Scheduling](#workload-aware-scheduling) vs [AdmissionCheck](#admissioncheck) | The WAS simulation runs in the Kueue scheduler during quota reservation; an AdmissionCheck is a gate after quota reservation. |
| [Shallow integration](#scheduler-library-integration) vs [deep integration](#assignment-planner) | The shallow integration asks the scheduler-library only if a Pod can run on a node; the deep integration lets it place all Pods and select preemption victims. |

## Core API objects

### Workload

A Workload is an application that runs to completion.[^kueue-docs-concepts]
It is the unit of admission in Kueue, and it holds the Pod sets, the queue name, the priority and the admission result.
The job controllers of Kueue usually create the Workload for a job.
Code: `kueue.Workload` in `apis/kueue/v1beta2/workload_types.go`; `kubectl` short names `kwl`, `kueueworkload`.
Not the same as: [job](#job).
See: [workload](workload.md), [admission](admission.md).

### Job

A job is the user object that Kueue manages, for example a `batch/v1` Job, a JobSet, a RayJob or a group of plain Pods.
The docs sometimes use "job" as a name for the Workload.[^kueue-docs-concepts]
In this wiki, "job" is the user object and "Workload" is the Kueue object.
Not the same as: [Workload](#workload).
See: [integrations](integrations.md).

### ClusterQueue

A ClusterQueue (CQ) is a cluster-scoped object that governs a pool of resources.[^kueue-docs-concepts]
It sets the quota for each flavor and resource, the queueing strategy, the preemption policy and the AdmissionChecks.
Code: `kueue.ClusterQueue` in `apis/kueue/v1beta2/clusterqueue_types.go`; short name `cq`.
See: [cluster-queue](cluster-queue.md).

### LocalQueue

A LocalQueue (LQ) is a namespaced object that groups the Workloads of one tenant.[^kueue-docs-concepts]
It points to one ClusterQueue with `spec.clusterQueue`.
Users submit jobs to a LocalQueue with the `kueue.x-k8s.io/queue-name` label.
Code: `kueue.LocalQueue` in `apis/kueue/v1beta2/localqueue_types.go`; short names `queue`, `lq`.
See: [local-queue](local-queue.md).

### Cohort

A Cohort is a group of ClusterQueues that can borrow unused quota from each other.[^kueue-docs-concepts]
A ClusterQueue joins a Cohort with `spec.cohortName`.
A Cohort can also be an object with its own quota and a parent Cohort.
Code: `kueue.Cohort` in `apis/kueue/v1beta2/cohort_types.go`; short name `co`.
Not the same as: [ClusterQueue](#clusterqueue). A Cohort does not admit Workloads.
See: [cohort](cohort.md), [borrowing-and-lending](borrowing-and-lending.md).

### ResourceFlavor

A ResourceFlavor (RF) is an object that describes a kind of resource in the cluster, usually a group of nodes.[^kueue-docs-concepts]
It can differ by availability, price, architecture or model, and it holds node labels, node taints and tolerations.
Code: `kueue.ResourceFlavor` in `apis/kueue/v1beta2/resourceflavor_types.go`; short names `flavor`, `rf`.
Not the same as: [flavor fungibility](#flavor-fungibility).
See: [resource-flavor](resource-flavor.md).

### WorkloadPriorityClass

A WorkloadPriorityClass sets a priority value for Workloads, separate from the Pod priority.[^kueue-docs-concepts]
Kueue uses this value only for queueing and preemption of Workloads.
A job selects it with the `kueue.x-k8s.io/priority-class` label.
Code: `kueue.WorkloadPriorityClass` in `apis/kueue/v1beta2/workloadpriorityclass_types.go`; short name `wpc`.
See: [workload-priority](workload-priority.md).

### AdmissionCheck

An AdmissionCheck (AC) is a mechanism that lets internal or external components control when Kueue admits a Workload.[^kueue-docs-concepts]
A ClusterQueue lists its AdmissionChecks, and a controller named in `spec.controllerName` sets the state of each check.
Code: `kueue.AdmissionCheck` in `apis/kueue/v1beta2/admissioncheck_types.go`; short name `ac`.
Not the same as: [ProvisioningRequest](#provisioningrequest), which is one kind of AdmissionCheck.
See: [admission-check](admission-check.md).

### ProvisioningRequestConfig

A ProvisioningRequestConfig holds the parameters of the ProvisioningRequest AdmissionCheck.
It sets the provisioning class, the parameters, the retry strategy and the PodSet merge policy.
`spec.retryStrategy` sets `backoffLimitCount` (default 3), `backoffBaseSeconds` and `backoffMaxSeconds`. After the last retry, Kueue deactivates the Workload.
Code: `kueue.ProvisioningRequestConfig` in `apis/kueue/v1beta2/provisioningrequestconfig_types.go`; short name `prc`.
See: [provisioning-request](provisioning-request.md).

### Topology

A Topology is a cluster-scoped object that describes the levels of the data center, for example blocks, racks and hosts.[^kueue-docs-concepts]
Each level is a node label in `spec.levels[].nodeLabel`.
A ResourceFlavor refers to a Topology to turn on Topology-Aware Scheduling for that flavor.
Code: `kueue.Topology` in `apis/kueue/v1beta2/topology_types.go`; short name `topo`.
See: [topology-aware-scheduling](topology-aware-scheduling.md).

### MultiKueueConfig

A MultiKueueConfig lists the worker clusters that a MultiKueue AdmissionCheck can use.
Code: `kueue.MultiKueueConfig` in `apis/kueue/v1beta2/multikueue_types.go`; short name `mkconf`.
See: [multikueue](multikueue.md).

### MultiKueueCluster

A MultiKueueCluster holds the connection to one worker cluster, through a kubeconfig or a ClusterProfile.
Its `Active` condition tells if Kueue can reach the cluster.
Code: `kueue.MultiKueueCluster` in `apis/kueue/v1beta2/multikueue_types.go`; short name `mkc`.
See: [multikueue](multikueue.md).

### PreemptionConfig

A PreemptionConfig is a cluster-scoped object that declares when preemption can occur and which Workloads are candidates.[^site-content-en-docs-concepts-preemption-configurable_preemption.md]
Code: `PreemptionConfig` in `apis/kueue/v1alpha1/preemptionconfig_types.go`; short name `preempcfg`.
Feature gate: `ConfigurablePreemptions` (Alpha).
See: [configurable-preemptions](configurable-preemptions.md).

### PreemptionLimit

A PreemptionLimit caps the number of preemption events for the PreemptionConfigs that it selects.
Code: `PreemptionLimit` in `apis/kueue/v1alpha1/preemptionlimit_types.go`; short name `preemplim`.
Feature gate: `ConfigurablePreemptionLimits` (Alpha).
See: [configurable-preemptions](configurable-preemptions.md).

### CapacityProvider

A CapacityProvider is a cluster-scoped object that holds the capacity that a provider controller reports.[^site-content-en-docs-concepts-dynamic_quota_orchestration.md]
Dynamic Quota Orchestration reads it to calculate quotas.
Code: `CapacityProvider` in `apis/kueue/v1alpha1/capacityprovider_types.go`; short name `cp`.
See: [dynamic-quota-orchestration](dynamic-quota-orchestration.md).

### DynamicQuotaOrchestrator

A DynamicQuotaOrchestrator splits the capacity from CapacityProviders across a subtree of ClusterQueues and Cohorts.
Code: `DynamicQuotaOrchestrator` in `apis/kueue/v1alpha1/dynamicquotaorchestrator_types.go`; short name `dqo`.
See: [dynamic-quota-orchestration](dynamic-quota-orchestration.md).

### MultiKueueCapacityProviderConfig

A MultiKueueCapacityProviderConfig tells the MultiKueue capacity provider which manager ClusterQueue to use, so that it sums the quota of the related worker ClusterQueues.
Code: `MultiKueueCapacityProviderConfig` in `apis/kueue/v1alpha1/multikueuecapacityproviderconfig_types.go`; field `spec.managerSubtreeRootRef`.
See: [dynamic-quota-orchestration](dynamic-quota-orchestration.md).

### CapacityBufferConfig

A CapacityBufferConfig holds the parameters of the CapacityBuffer AdmissionCheck.
That check makes sure that the cluster has enough capacity before admission, through autoscaler CapacityBuffers.
Code: `CapacityBufferConfig` in `apis/kueue/v1alpha1/capacitybufferconfig_types.go`; short name `cbc`.
Feature gate: `CapacityBufferACC` (Alpha).
See: [admission-check](admission-check.md), [provisioning-request](provisioning-request.md).

### API group and versions

Kueue serves its objects in the `kueue.x-k8s.io` API group.
`v1beta2` is the main version, and `v1alpha1` holds the newer alpha objects.
Kueue no longer serves `v1beta1`.
The Visibility API uses the separate group `visibility.kueue.x-k8s.io`.
See: [api-versions](api-versions.md).

## Workload structure

### PodSet

A PodSet is a group of Pods in a Workload that have the same Pod template.
It is an entry of `spec.podSets` with a name, a template, a `count`, an optional `minCount` and an optional topology request.
Code: `kueue.PodSet` in `apis/kueue/v1beta2/workload_types.go`.
Not the same as: [PodSetAssignment](#podsetassignment).
See: [workload](workload.md).

### PodSetAssignment

A PodSetAssignment is the admission result for one PodSet.
It gives the flavor for each resource, the resource usage, the admitted `count`, and the topology assignment when TAS is in use.
It is an entry of `status.admission.podSetAssignments`.[^apis-kueue-v1beta2-workload_types.go]
Code: `kueue.PodSetAssignment` in `apis/kueue/v1beta2/workload_types.go`.
Not the same as: [PodSet](#podset).

### Admission (status field)

`status.admission` records the ClusterQueue and the PodSetAssignments of a Workload that has a quota reservation.
Kueue writes it at quota reservation, not at admission.
Code: `kueue.Admission` in `apis/kueue/v1beta2/workload_types.go`.
Not the same as: the [admission](#admission) process.

### PodSetInfo

PodSetInfo is the internal set of changes that Kueue applies to a job when it starts the job.
It holds the node selectors, tolerations, labels, annotations, scheduling gates and count of one PodSet.
Code: `podset.PodSetInfo` in `pkg/podset/podset.go`.
See: [job-framework-interface](job-framework-interface.md).

### PodSetUpdate

A PodSetUpdate is a change to a PodSet that an AdmissionCheck controller requests, for example extra labels or a node selector.
Kueue applies the updates to the job when it admits the Workload.
Code: `kueue.PodSetUpdate` in `apis/kueue/v1beta2/workload_types.go`.

### Effective requests

The effective requests are the resource requests that Kueue counts against quota.
Kueue calculates them from the Pod spec, the LimitRange defaults and the RuntimeClass overhead, and then applies resource transformations.
Kueue records the result in `status.resourceRequests`.
See: [workload-resource-adjustment](workload-resource-adjustment.md).

### Workload conditions

Kueue reports the state of a Workload in `status.conditions`.
The main types are `QuotaReserved`, `Admitted`, `PodsReady`, `Evicted`, `Preempted`, `Requeued`, `Finished` and `DeactivationTarget`.[^apis-kueue-v1beta2-workload_types.go]
Other types are `PodsScheduled` (with the alpha `WaitForPodsReadyUnscheduledTimeout` gate), `PartiallyPreempted` (with the alpha `PartialPreemption` gate) and `WaitingForReplacementPods` (Pod groups).
`Admitted` means that the Workload has a quota reservation and all its AdmissionChecks are satisfied.
Code: constants such as `kueue.WorkloadQuotaReserved` in `apis/kueue/v1beta2/workload_types.go`.
See: [workload](workload.md), [workload-lifecycle](workload-lifecycle.md), [unadmitted-workloads-observability](unadmitted-workloads-observability.md).

### Requeued condition

`Requeued` is the Workload condition that tells if Kueue can put the Workload back in its queue.
After an eviction by preemption or node failure, Kueue sets it to `True` at once. After `PodsReadyTimeout` or an AdmissionCheck `Retry`, it stays `False` until the backoff ends.
Code: `kueue.WorkloadRequeued` in `apis/kueue/v1beta2/workload_types.go`; `IsRequeuedOnEviction` in `pkg/workload/evict.go`.
See: [preemption](preemption.md), [workload-lifecycle](workload-lifecycle.md).

### DeactivationTarget

`DeactivationTarget` is a temporary Workload condition that marks the Workload for deactivation, for example after the requeue limit.
The Workload controller then sets `spec.active: false` and removes the condition.
Code: `kueue.WorkloadDeactivationTarget` in `apis/kueue/v1beta2/workload_types.go`.
See: [workload-lifecycle](workload-lifecycle.md), [wait-for-pods-ready](wait-for-pods-ready.md).

### Workload status values

The `pkg/workload` package sorts Workloads into four status values: `pending`, `quotaReserved`, `admitted` and `finished`.[^pkg-workload-workload.go]
Metrics and logs use these values.
Code: `workload.StatusPending` and siblings in `pkg/workload/workload.go`.

### workload.Info

`workload.Info` is the in-memory wrapper of a Workload that the scheduler and the cache use.
It holds the API object, the effective Pod specs and the total requests for each PodSet.
Code: `workload.Info` in `pkg/workload/workload.go`.
See: [cache-architecture](cache-architecture.md).

### Active

`spec.active` tells if Kueue can admit the Workload.
If a user or Kueue changes it from `true` to `false`, Kueue evicts the running Workload and does not requeue it.[^site-content-en-docs-concepts-workload.md]
See: [deactivation](#deactivation).

### Queue name

The queue name is the LocalQueue that a job uses.
A job sets it with the `kueue.x-k8s.io/queue-name` label, and Kueue copies it to `spec.queueName` of the Workload.[^pkg-controller-constants-constants.go]
Code: `constants.QueueLabel` in `pkg/controller/constants/constants.go`.
See: [labels-and-annotations](labels-and-annotations.md).

### Prebuilt Workload

A prebuilt Workload is a Workload that a user or a tool creates before the job.
The job refers to it with the `kueue.x-k8s.io/prebuilt-workload-name` label, and Kueue does not create a new Workload.
Code: `constants.PrebuiltWorkloadLabel` in `pkg/controller/constants/constants.go`.

### Workload annotation

The `kueue.x-k8s.io/workload` annotation on a Pod template gives the name of the Workload of the job.[^pr-15412]
Kueue adds it to the Pod template of every job when it starts the job.
TAS and the scheduling simulator use it to find the Pods of a Workload.
Code: `kueue.WorkloadAnnotation` in `apis/kueue/v1beta2/topology_types.go`.
See: [job-framework-interface](job-framework-interface.md), [labels-and-annotations](labels-and-annotations.md).

## Queueing and admission

### Queueing

Queueing is the state of a Workload from its creation until Kueue admits it on a ClusterQueue.[^kueue-docs-concepts]
During this time, the Workload competes with other Workloads for quota.
See: [queueing-strategy](queueing-strategy.md).

### Pending Workload

A pending Workload is a Workload that has no quota reservation and is in a queue.
The Visibility API and the `pendingWorkloads` status fields show these Workloads.
See: [visibility-api](visibility-api.md).

### QueueingStrategy

The QueueingStrategy of a ClusterQueue sets the order of Workloads with equal priority.[^apis-kueue-v1beta2-clusterqueue_types.go]
`StrictFIFO` orders by creation time, and an old Workload that does not fit blocks newer Workloads.
`BestEffortFIFO` also orders by creation time, but newer Workloads that fit can go before an old Workload that does not fit.
Code: `kueue.QueueingStrategy` in `apis/kueue/v1beta2/clusterqueue_types.go`.
See: [queueing-strategy](queueing-strategy.md).

### Head

The head is the first Workload in the queue of a ClusterQueue.
In each scheduling cycle, the scheduler takes the head of each ClusterQueue and tries to reserve quota for it.
See: [scheduler-internals](scheduler-internals.md).

### Sticky preemptor

In a `BestEffortFIFO` ClusterQueue, a head that issued preemptions stays at the front of the queue until it is admitted, becomes unschedulable, or is deleted.
Thus later Workloads do not take the quota that the preemptions free.
Code: `pkg/cache/queue/cluster_queue.go`.
See: [queueing-strategy](queueing-strategy.md), [cache-architecture](cache-architecture.md).

### Quota reservation

Quota reservation is the process in which the Kueue scheduler locks the resources that a Workload needs in the resource groups of a ClusterQueue.[^kueue-docs-concepts]
People sometimes call it "workload scheduling" or "job scheduling", but it is not Pod scheduling.
When the reservation succeeds, Kueue sets the `QuotaReserved` condition to `True` and writes `status.admission`.
Not the same as: [admission](#admission).
See: [admission](admission.md).

### Admission

Admission is the process that lets a Workload start, so that its Pods are created.[^kueue-docs-concepts]
A Workload is admitted when it has a quota reservation, when TAS (if in use) finds node capacity, and when all its AdmissionCheckStates are `Ready`.
Kueue then sets the `Admitted` condition and unsuspends the job.
Not the same as: [quota reservation](#quota-reservation). Without AdmissionChecks, the two steps occur together.
See: [admission](admission.md).

### Two-phase admission

Two-phase admission is the name for the sequence of quota reservation first and AdmissionChecks second.[^site-content-en-docs-concepts-admission.md]
The design comes from KEP-993.
See: [admission](admission.md), [admission-check](admission-check.md).

### AdmissionCheckState

An AdmissionCheckState is the state of one AdmissionCheck for one Workload, in `status.admissionChecks`.
The state is `Pending`, `Ready`, `Retry` or `Rejected`.[^apis-kueue-v1beta2-admissioncheck_types.go]
`Retry` releases the quota and requeues the Workload; `Rejected` evicts and deactivates it.[^site-content-en-docs-concepts-admission.md]
Code: `kueue.AdmissionCheckState` and `kueue.CheckState` in `apis/kueue/v1beta2/`.

### AdmissionCheck controller

An AdmissionCheck controller is a controller that sets the AdmissionCheckState for the checks with its controller name.
Kueue has built-in controllers for ProvisioningRequest (`kueue.x-k8s.io/provisioning-request`), MultiKueue (`kueue.x-k8s.io/multikueue`) and CapacityBuffer.
Code: `pkg/controller/admissionchecks/`.
See: [admission-check](admission-check.md).

### AdmissionChecksStrategy

`spec.admissionChecksStrategy` of a ClusterQueue lists the AdmissionChecks and, with `onFlavors`, the ResourceFlavors that each check applies to.
Code: `kueue.AdmissionChecksStrategy` in `apis/kueue/v1beta2/clusterqueue_types.go`.

### ProvisioningRequest

ProvisioningRequest is the built-in AdmissionCheck that asks the Cluster Autoscaler for nodes before admission.
Kueue creates a `ProvisioningRequest` object (API group `autoscaling.x-k8s.io`) for each attempt, named `<workload>-<admission-check>-<attempt>`.[^site-content-en-docs-concepts-admission.md]
The check is `Ready` when the Cluster Autoscaler confirms the capacity.
Not the same as: [AdmissionCheck](#admissioncheck), which is the generic mechanism.
See: [provisioning-request](provisioning-request.md).

### Inadmissible Workload

An inadmissible Workload is a pending Workload that the scheduler tried and could not fit.
Kueue keeps it apart from the active queue and requeues it when a relevant change occurs, for example when quota becomes free.
The `inadmissibleWorkloadRequeuer` configuration controls this requeue.
Code: `pkg/cache/queue/inadmissible_workloads.go`.
See: [cache-architecture](cache-architecture.md).

### Inadmissible requeuer

The inadmissible requeuer receives the requests to requeue the inadmissible Workloads of a ClusterQueue without a Cohort, or of a root Cohort, and batches them.
Code: `inadmissibleRequeuer` in `pkg/cache/queue/inadmissible_workloads.go`.
See: [cache-architecture](cache-architecture.md).

### Requeueing

Requeueing puts a Workload back in the queue of its ClusterQueue, so that the scheduler can try it again.
It occurs after an eviction, after a `Retry` AdmissionCheck, and when an inadmissible Workload becomes eligible again.
After an eviction, Kueue sets the `Requeued` condition.[^apis-kueue-v1beta2-workload_types.go]
Not the same as: [re-admission](#re-admission).

### Re-admission

Re-admission is a new admission of a Workload that Kueue evicted before.
It needs a new quota reservation, and the flavors can differ from the first admission.
Not the same as: [requeueing](#requeueing), which only puts the Workload back in the queue.

### Requeue backoff

The requeue backoff delays the next requeue of a Workload after repeated evictions, for example by a WaitForPodsReady timeout.
Kueue records the count and the next time in `status.requeueState`.[^site-content-en-docs-concepts-workload.md]
Code: `kueue.RequeueState` in `apis/kueue/v1beta2/workload_types.go`.
See: [wait-for-pods-ready](wait-for-pods-ready.md).

### Residual TAS Pod

A residual TAS Pod is a bound, non-terminal TAS Pod that no active reservation covers, for example after its Workload is evicted or deleted.
With `TASResidualPodAccounting` (Beta, on since 0.21), TAS counts its usage against its node until it leaves, and a Workload can wait for it in `DeferredFit` instead of preempting.[^pkg-cache-scheduler-tas_residual_pods.go-a3b8]
See: [topology-aware-scheduling](topology-aware-scheduling.md#residual-pod-accounting-on-main-tasresidualpodaccounting-betaon-in-021).

### Second pass

A second pass is a later scheduling attempt for a Workload that already has a quota reservation.
Kueue uses it to calculate a delayed topology assignment, for example after a ProvisioningRequest is `Ready`, or to replace a failed node.
Code: `pkg/cache/queue/second_pass_queue.go`.
See: [scheduler-internals](scheduler-internals.md), [topology-aware-scheduling](topology-aware-scheduling.md).

### Scheduling cycle

A scheduling cycle is one run of the Kueue scheduler loop.
In each cycle, the scheduler takes the heads, makes a snapshot, assigns flavors, finds preemption targets, and reserves quota for the Workloads that fit.
Code: `scheduler.Scheduler` in `pkg/scheduler/scheduler.go`.
See: [scheduler-internals](scheduler-internals.md).

### Nomination

The word has two meanings.
In the Kueue scheduler, nomination is the phase of a cycle that calculates an assignment for each head (`Scheduler.nominate`).
In MultiKueue, a dispatcher nominates worker clusters for a Workload in `status.nominatedClusterNames`. Kueue clears that field when it sets `status.clusterName`.
See: [scheduler-internals](scheduler-internals.md), [multikueue](multikueue.md).

### Kueue scheduler

The Kueue scheduler is the component in the Kueue manager that reserves quota for Workloads.
It does not put Pods on nodes.
Not the same as: [kube-scheduler](#kube-scheduler).
See: [scheduler-internals](scheduler-internals.md), [architecture](architecture.md).

### kube-scheduler

kube-scheduler is the Kubernetes component that binds Pods to nodes.
After admission, kube-scheduler schedules the Pods of the job as usual.
Not the same as: [Kueue scheduler](#kueue-scheduler).

### Snapshot

A snapshot is a copy of the cache state that the scheduler makes at the start of each scheduling cycle.
The scheduler calculates assignments and preemptions on the snapshot, so that cache changes during the cycle do not affect them.
Code: `schdcache.Snapshot` in `pkg/cache/scheduler/snapshot.go`.
See: [cache-architecture](cache-architecture.md).

### Scheduler cache

The scheduler cache holds the in-memory state of ClusterQueues, Cohorts, ResourceFlavors and admitted Workloads, with their usage.
Code: `schdcache.Cache` in `pkg/cache/scheduler/cache.go`.
Not the same as: [queue manager](#queue-manager).
See: [cache-architecture](cache-architecture.md).

### Queue manager

The queue manager holds the pending Workloads of each ClusterQueue and LocalQueue in priority order.
The scheduler takes the heads from it.
Code: `qcache.Manager` in `pkg/cache/queue/manager.go`.
See: [cache-architecture](cache-architecture.md).

### Flavor assignment

Flavor assignment is the step that selects a ResourceFlavor for each resource of each PodSet.
The FlavorAssigner tries the flavors of a resource group in order and returns a mode for each assignment.
Code: `flavorassigner.FlavorAssigner` in `pkg/scheduler/flavorassigner/flavorassigner.go`; the result is `flavorassigner.Assignment` in `pkg/scheduler/flavorassigner/assignment.go`.
See: [scheduler-internals](scheduler-internals.md).

### FlavorAssignmentMode

A FlavorAssignmentMode tells how a PodSet fits on a flavor.
The values, from the lowest to the highest preference, are `NoFit`, `Preempt`, `DeferredFit` and `Fit`.[^pkg-scheduler-flavorassigner-assignment.go]
`Fit` means that the quota is free, and `Preempt` means that the Workload fits only after preemption.
`DeferredFit` means that the Workload fits, but it must wait for a later cycle, for example until preemptions finish.
`NoFit` means that it does not fit.
Code: `flavorassigner.FlavorAssignmentMode` in `pkg/scheduler/flavorassigner/assignment.go`.
See: [scheduler-internals](scheduler-internals.md) for when an entry becomes `DeferredFit`.

### Assignment planner

An assignment planner takes the initial flavor assignment of a Workload and returns the final assignment and the preemption targets.
There are three planners: `KueueNative`, `KubeSchedulerShallowIntegration` and `KubeSchedulerDeepIntegration`.[^pkg-scheduler-assignment-plannerfactory-planner_factory.go]
The ClusterQueue annotation `kueue.x-k8s.io/scheduling-assignment-planner` selects one when `SchedulerLibraryDeepIntegration` (Alpha) is on.[^apis-kueue-v1beta2-constants.go]
Code: `assignment.Planner` in `pkg/scheduler/assignment/planner.go`; `plannerfactory.NewPlanner`.
See: [workload-aware-scheduling](workload-aware-scheduling.md).

### Preemption oracle

The preemption oracle lets the FlavorAssigner ask if preemption or reclaim can free a flavor resource for the Workload.[^pkg-scheduler-preemption-preemption_oracle.go]
It runs the preemption algorithm as a simulation and does not evict.
Code: `preemption.PreemptionOracle` in `pkg/scheduler/preemption/preemption_oracle.go`.
See: [preemption](preemption.md).

### Partial admission

Partial admission lets Kueue admit a PodSet with fewer Pods than `count`, but not fewer than `minCount`.
Kueue uses it when the full count does not fit.
Feature gate: `PartialAdmission` (Beta).
Not the same as: [partial preemption](#partial-preemption).

### Admission gated by

The `kueue.x-k8s.io/admission-gated-by` annotation delays the admission of a Workload until an external controller removes its gate.[^pkg-constants-constants.go]
Feature gate: `AdmissionGatedBy` (Beta).
See: [admission-gated-by-annotation](admission-gated-by-annotation.md).

### StopPolicy

`spec.stopPolicy` stops admission in a ClusterQueue or LocalQueue.[^site-content-en-docs-concepts-cluster_queue.md]
`Hold` stops new admissions and lets admitted Workloads finish.
`HoldAndDrain` also evicts the admitted Workloads.
`None` is normal operation.
The values are the same for a ClusterQueue and a LocalQueue. A stopped LocalQueue is inactive.
Code: `kueue.StopPolicy` in `apis/kueue/v1beta2/constants.go`.
See: [cluster-queue](cluster-queue.md), [local-queue](local-queue.md).

### Scheduling equivalence hash

The scheduling equivalence hash is a hash of the scheduling shape of a Workload.
The scheduler uses it to skip Workloads that have the same shape as a Workload that did not fit in the same cycle.
Code: `workload.EquivalenceHash` in `pkg/workload/`.
Feature gate: `SchedulingEquivalenceHashing` (Beta).
See: [scheduler-internals](scheduler-internals.md).

### Suspend

Kueue holds a job by its suspend field, for example `spec.suspend: true` on a `batch/v1` Job.
Kueue unsuspends the job at admission and suspends it again at eviction.
Integrations without a suspend field use Pod scheduling gates.
See: [integrations](integrations.md).

### Scheduling gate

A scheduling gate is a Kubernetes Pod field that stops kube-scheduler from scheduling the Pod.
Kueue uses the `kueue.x-k8s.io/admission` gate for plain Pods, the `kueue.x-k8s.io/topology` gate for TAS, and the `kueue.x-k8s.io/elastic-job` gate for the Pods of an elastic job until Kueue admits the new WorkloadSlice.[^apis-kueue-v1beta2-constants.go]
See: [integration-plain-pod](integration-plain-pod.md), [topology-aware-scheduling](topology-aware-scheduling.md).

### WaitForPodsReady

WaitForPodsReady is a configuration that gives time-based all-or-nothing semantics for admitted Workloads.[^apis-config-v1beta2-configuration_types.go]
If the Pods of an admitted Workload are not ready within `timeout`, Kueue evicts the Workload with reason `PodsReadyTimeout` and requeues it with backoff.
With `blockAdmission: true`, Kueue admits no other Workloads until the admitted ones are ready.
It acts after admission. It does not change the admission decision.
Code: `config.WaitForPodsReady` in `apis/config/v1beta2/configuration_types.go`; the `PodsReady` condition.
Feature gate: `WorkloadLevelWaitForPodsReady` (Alpha) for the timeouts on each Workload.
See: [wait-for-pods-ready](wait-for-pods-ready.md).

### All-or-nothing scheduling

All-or-nothing scheduling, or gang scheduling, makes sure that all the Pods of a job run together or none run.
Kueue gives it through quota reservation for all Pods at the same time and through WaitForPodsReady.
See: [gang-scheduling](gang-scheduling.md).

## Quota, borrowing and lending

### Resource group

A resource group is a set of resources and the flavors that supply them, in `spec.resourceGroups` of a ClusterQueue or Cohort.
Each flavor in the group gives a quota for every resource in the group.
The order of the flavors is the order of preference.
Code: `kueue.ResourceGroup` in `apis/kueue/v1beta2/clusterqueue_types.go`.
See: [cluster-queue](cluster-queue.md).

### Covered resources

The covered resources are the resource names that a resource group lists in `coveredResources`.
A resource can be in only one resource group of a ClusterQueue.

### FlavorQuotas

FlavorQuotas is the quota of one flavor in a resource group, with one `ResourceQuota` for each resource.
Code: `kueue.FlavorQuotas` in `apis/kueue/v1beta2/clusterqueue_types.go`.

### Nominal quota

The nominal quota (`nominalQuota`) is the amount of a resource that a ClusterQueue owns for one flavor.[^site-content-en-docs-concepts-cluster_queue.md]
The ClusterQueue can always use its nominal quota, if needed by preemption of borrowers.
Not the same as: [borrowingLimit](#borrowinglimit) or [lendingLimit](#lendinglimit).

### borrowingLimit

`borrowingLimit` is the maximum amount of quota that a ClusterQueue can borrow from the unused quota of its Cohort.[^site-content-en-docs-concepts-cluster_queue.md]
If the field is empty, the ClusterQueue can borrow without a limit.
See: [borrowing-and-lending](borrowing-and-lending.md).

### lendingLimit

`lendingLimit` is the maximum amount of unused nominal quota that a ClusterQueue lets other members of the Cohort borrow.[^site-content-en-docs-concepts-cluster_queue.md]
The rest of the nominal quota stays for the ClusterQueue only.
See: [borrowing-and-lending](borrowing-and-lending.md).

### Local quota

The local quota of a ClusterQueue or a Cohort is the part of its quota that only its own subtree can use: `SubtreeQuota - lendingLimit`, or 0 when there is no `lendingLimit`.
Usage above the local quota counts against the parent.
Code: `localQuota` in `pkg/cache/scheduler/resource_node.go`.
See: [borrowing-and-lending](borrowing-and-lending.md).

### Borrowing

Borrowing is the use of quota above the nominal quota of a ClusterQueue, from the unused quota of its Cohort.
A borrowing Workload can be preempted when the owner of the quota needs it back.
See: [borrowing-and-lending](borrowing-and-lending.md).

### Reclaim

Reclaim is the preemption of borrowing Workloads in a Cohort so that a ClusterQueue gets back its nominal quota.
The `reclaimWithinCohort` policy controls it.
See: [preemption](preemption.md).

### Usage

Usage is the quota that admitted Workloads use, for each flavor and resource.
ClusterQueues report it in `status.flavorsUsage` and `status.flavorsReservation`.

### Flavor fungibility

Flavor fungibility is the ClusterQueue policy for when the scheduler stops at a flavor or tries the next flavor.[^apis-kueue-v1beta2-clusterqueue_types.go]
`whenCanBorrow` (default `MayStopSearch`) and `whenCanPreempt` (default `TryNextFlavor`) take the values `MayStopSearch` or `TryNextFlavor`.
Code: `kueue.FlavorFungibility` in `apis/kueue/v1beta2/clusterqueue_types.go`.
Feature gate: `FlavorFungibility` (Beta).
Not the same as: [ResourceFlavor](#resourceflavor).
See: [cluster-queue](cluster-queue.md).

### Hierarchical Cohorts

Hierarchical Cohorts are Cohorts that have a parent Cohort through `spec.parentName`.[^site-content-en-docs-concepts-cohort.md]
They make a tree in which quota and borrowing flow between subtrees.
A Cohort object can also have its own quota in `spec.resourceGroups`.
See: [cohort](cohort.md).

### Root Cohort

The root Cohort is the Cohort at the top of a Cohort tree, with no parent.
All ClusterQueues under one root Cohort can share unused quota, within their limits.

### Implicit Cohort

An implicit Cohort is a Cohort that exists only because a ClusterQueue names it in `spec.cohortName`, with no Cohort object.
It has no quota of its own.
See: [cohort](cohort.md).

### namespaceSelector

`spec.namespaceSelector` of a ClusterQueue selects the namespaces whose Workloads the ClusterQueue can admit.
Code: field of `kueue.ClusterQueueSpec` in `apis/kueue/v1beta2/clusterqueue_types.go`.

### Resource transformation

A resource transformation changes the resource requests of a Workload before Kueue counts quota.
It can replace or retain the input resource and add outputs with a multiplier, for example to count MIG slices or credits.
Code: `resources.transformations` in `apis/config/v1beta2/configuration_types.go`.
See: [resource-transformer](resource-transformer.md).

### Quota check strategy

The quota check strategy tells what Kueue does with a requested resource that no ClusterQueue covers.
`BlockUndeclared` blocks the Workload, and `IgnoreUndeclared` ignores the resource.
Code: `resources.quotaCheckStrategy` in `apis/config/v1beta2/configuration_types.go`.
Feature gate: `QuotaCheckStrategy` (Beta).

### Dynamic reclaim

Dynamic reclaim lets an admitted Workload release the part of its quota reservation that it no longer needs.[^site-content-en-docs-concepts-workload.md]
The job integration sets `status.reclaimablePods` with the number of Pods for each PodSet that no longer need quota.
Feature gate: `ReclaimablePods` (Beta).
Not the same as: the scale-down of an [elastic job](#elastic-job).

## Preemption and eviction

### Eviction

Eviction removes the quota reservation from an admitted Workload and stops its job.
Kueue sets the `Evicted` condition with a reason, for example `Preempted`, `PodsReadyTimeout`, `AdmissionCheck`, `ClusterQueueStopped`, `LocalQueueStopped`, `NodeFailures` or `Deactivated`.[^apis-kueue-v1beta2-workload_types.go]
After most evictions, Kueue requeues the Workload.
Not the same as: [preemption](#preemption), which is one reason for eviction.

### Preemption

Preemption is the process that evicts one or more admitted Workloads to make space for another Workload.[^kueue-docs-concepts]
The evicted Workload has a lower priority, or it borrows resources that its owner ClusterQueue now needs.
Kueue sets the `Evicted` condition with reason `Preempted`, and a `Preempted` condition with the detailed reason.[^site-content-en-docs-concepts-preemption-_index.md]
The detailed reasons are `InClusterQueue`, `InCohortReclamation`, `InCohortFairSharing`, `InCohortReclaimWhileBorrowing` and `ConfigurablePreemption`.
Code: `preemption.Preemptor` in `pkg/scheduler/preemption/preemption.go`.
See: [preemption](preemption.md).

### Deactivation

Deactivation sets `spec.active` of a Workload to `false`.
Kueue then evicts the Workload with reason `Deactivated` and does not requeue it.[^site-content-en-docs-concepts-workload.md]
Kueue deactivates a Workload, for example, when it reaches the requeuing limit, exceeds the maximum execution time, or gets a `Rejected` AdmissionCheck.
Kueue first sets the temporary `DeactivationTarget` condition.
Not the same as: [eviction](#eviction) or [preemption](#preemption).

### Preemptor and preemption target

The preemptor is the pending Workload that needs quota.
A preemption target (or preemptee) is an admitted Workload that Kueue evicts for the preemptor.

### withinClusterQueue

`preemption.withinClusterQueue` controls preemption of Workloads in the same ClusterQueue.[^apis-kueue-v1beta2-clusterqueue_types.go]
The values are `Never`, `LowerPriority` and `LowerOrNewerEqualPriority`.

### reclaimWithinCohort

`preemption.reclaimWithinCohort` controls preemption of Workloads in other ClusterQueues of the Cohort that borrow quota.
The values are `Never`, `LowerPriority` and `Any`.

### borrowWithinCohort

`preemption.borrowWithinCohort` lets a Workload preempt Workloads in other ClusterQueues while the preemptor borrows.
Its `policy` is `Never` or `LowerPriority`, and `maxPriorityThreshold` caps the priority of the targets.
See: [preemption](preemption.md).

### Hierarchical advantage

In hierarchical Cohorts, a preemptor has a hierarchical advantage when its request fits in the quota of its own ClusterQueue, or of a Cohort subtree on its path to the root, and the candidate is in a subtree above nominal quota.
Classic preemption then gives the candidate the variant `HiearchicalReclaim` (spelled so in the code). The `borrowWithinCohort` limits do not apply to it.
Code: `pkg/scheduler/preemption/classical/hierarchical_preemption.go`.
See: [preemption](preemption.md).

### Classic preemption

Classic preemption is the default preemption algorithm that uses the priority and the preemption policies of the ClusterQueue.
The code calls it "classical".
Code: `pkg/scheduler/preemption/classical/`.
Not the same as: the preemption of [Fair Sharing](#fair-sharing).

### Partial preemption

Partial preemption shrinks an admitted PodSet to a smaller count, instead of a full eviction.
Kueue sets the `PartiallyPreempted` condition and releases the quota when the extra Pods are gone.[^apis-kueue-v1beta2-workload_types.go]
Feature gate: `PartialPreemption` (Alpha).
Not the same as: [partial admission](#partial-admission).

### Preemption gate

A preemption gate stops a Workload from preempting other Workloads while the gate is `Closed`.
`spec.preemptionGates` names the gates, and `status.preemptionGates` gives each position, `Open` or `Closed`.
MultiKueue orchestrated preemption and Concurrent Admission use preemption gates.
The MultiKueue gate is `kueue.x-k8s.io/multikueue` (`MultiKueuePreemptionGate`). The manager opens it on one worker copy at a time.
Code: `kueue.PreemptionGate` in `apis/kueue/v1beta2/workload_types.go`.

### Requeuing limit

The requeuing limit is the maximum number of requeues after a WaitForPodsReady timeout, set by `requeuingStrategy.backoffLimitCount`.
When a Workload exceeds it, Kueue deactivates the Workload with the underlying cause `RequeuingLimitExceeded`.

### Maximum execution time

The maximum execution time is the time that a Workload can stay admitted, summed over all its admissions.[^site-content-en-docs-concepts-workload.md]
When the time ends, Kueue deactivates the Workload.
A job sets it with the `kueue.x-k8s.io/max-exec-time-seconds` label.
See: [workload-max-execution-time](workload-max-execution-time.md).

### Configurable Preemptions

Configurable Preemptions is a declarative mechanism that tells when preemption occurs and which Workloads are candidates.[^site-content-en-docs-concepts-preemption-configurable_preemption.md]
It adds to Classic preemption and Fair Sharing, and uses PreemptionConfig objects.
Feature gate: `ConfigurablePreemptions` (Alpha).
See: [configurable-preemptions](configurable-preemptions.md).

### Workload priority

The Workload priority is the value that Kueue uses to order Workloads and to select preemption targets.
It comes from a WorkloadPriorityClass, or else from the Pod PriorityClass of the job.
The Pod priority stays separate, and kube-scheduler uses it.
Code: `spec.priority` and `spec.priorityClassRef` in `apis/kueue/v1beta2/workload_types.go`.
See: [workload-priority](workload-priority.md).

### Priority boost

A priority boost is a value that an external controller adds to the priority of a Workload.
Code: `spec.priorityBoost` in `apis/kueue/v1beta2/workload_types.go`.
Until v0.20, the boost was the `kueue.x-k8s.io/priority-boost` annotation. Since v0.21 (PR #19177), Kueue reads only the field.
Feature gate: `PriorityBoost` (Alpha).
The experimental `kueue-priority-booster` controller in `cmd/experimental/` is one example of such a controller.
See: [preemption-cost](preemption-cost.md), [experimental-tools](experimental-tools.md).

## Fair sharing

### Fair Sharing

Fair Sharing is the set of mechanisms in Kueue that share quota between tenants fairly.[^kueue-docs-concepts]
With Fair Sharing, the preemption and admission order inside a Cohort depend on the share of each ClusterQueue and Cohort.
The `fairSharing` section of the Kueue configuration turns it on and sets the preemption strategies.
See: [fair-sharing](fair-sharing.md).

### Dominant Resource Share

The Dominant Resource Share (DRS) is the value that Fair Sharing compares.
For each resource, Kueue divides the usage above the nominal quota by the lendable resources in the Cohort.
The DRS is the largest of these ratios, divided by the fair sharing weight.
Code: `DominantResourceShare()` in `pkg/cache/scheduler/clusterqueue_snapshot.go` and `pkg/cache/scheduler/cohort_snapshot.go`.
See: [fair-sharing](fair-sharing.md).

### Fair sharing weight

The fair sharing weight (`spec.fairSharing.weight`) tells how much of the shared quota a ClusterQueue or Cohort gets compared to its siblings.
A larger weight gives a smaller share value, so the queue can borrow more.
Code: `kueue.FairSharing` in `apis/kueue/v1beta2/fairsharing_types.go`.

### Fair Sharing preemption strategies

The preemption strategies tell when Fair Sharing can preempt a Workload: `LessThanOrEqualToFinalShare` and `LessThanInitialShare`.
Code: `fairSharing.preemptionStrategies` in `apis/config/v1beta2/configuration_types.go`.

### Admission Fair Sharing

Admission Fair Sharing (AFS) orders the Workloads of LocalQueues by their past usage of resources.
It gives fairness at admission time, without preemption.
A ClusterQueue turns it on with `admissionScope.admissionMode: UsageBasedAdmissionFairSharing`.
Feature gate: `AdmissionFairSharing` (Beta).
See: [admission-fair-sharing](admission-fair-sharing.md).

### usageHalfLifeTime

`usageHalfLifeTime` is the time after which the past usage that AFS records drops by half.
Code: `admissionFairSharing.usageHalfLifeTime` in `apis/config/v1beta2/configuration_types.go`.

### Fair Sharing refill

Fair Sharing refill takes the next Workload from the same ClusterQueue into the current cycle after an admission.
This extra step of the cycle is the refill pass. A per-cycle budget limits how many Workloads it takes.
A refilled Workload is admitted only when it fits without preemption.
Feature gate: `FairSharingRefill` (Alpha).
See: [fair-sharing](fair-sharing.md), [scheduler-internals](scheduler-internals.md).

## Advanced scheduling

### Topology-Aware Scheduling

Topology-Aware Scheduling (TAS) places the Pods of a Workload to give a high network throughput between them.[^kueue-docs-concepts]
Kueue finds a topology domain with enough free node capacity, and then assigns the Pods to it.
Feature gate: `TopologyAwareScheduling` (Beta).
See: [topology-aware-scheduling](topology-aware-scheduling.md).

### Topology level and domain

A topology level is one level of a Topology, for example a block, a rack or a host, defined by a node label.
A topology domain is one value of that label, for example one rack.

### Topology request

A topology request tells TAS how to place a PodSet.
The `kueue.x-k8s.io/podset-required-topology` annotation needs one domain at a level, `podset-preferred-topology` prefers it, and `podset-unconstrained-topology` sets no constraint.
Code: `kueue.PodSetTopologyRequest` in `apis/kueue/v1beta2/workload_types.go`.

### Implicit TAS

If all flavors of a ClusterQueue are TAS flavors, a PodSet without a topology request uses TAS as if it were unconstrained.
Code: `isTASImplied` in `pkg/scheduler/flavorassigner/tas_flavorassigner.go`.
See: [topology-aware-scheduling](topology-aware-scheduling.md).

### PodSet slice

A PodSet slice is a group of Pods in a PodSet that TAS places together in one domain.
The `kueue.x-k8s.io/podset-slice-size` and `podset-slice-required-topology` annotations define it.

### Topology assignment

The topology assignment is the TAS result for a PodSet: the domains and the Pod count in each domain.
Code: `kueue.TopologyAssignment` in `apis/kueue/v1beta2/workload_types.go`.

### BestFit and LeastFreeCapacity

These are the two domain orders of the TAS placement.
BestFit packs a required or preferred PodSet into the fewest domains. LeastFreeCapacity puts an unconstrained PodSet in the most used domains first, so free domains stay whole.
Feature gate: `TASProfileMixed` (GA in 0.21) selects the order from the request.
See: [topology-aware-scheduling](topology-aware-scheduling.md).

### Topology ungater

The topology ungater is the controller that removes the `kueue.x-k8s.io/topology` scheduling gate from Pods.
It also sets the node selector for the assigned domain.
Code: `pkg/controller/tas/topology_ungater.go`.

### Node replacement

Node replacement lets TAS find a new node for the Pods of a Workload when an assigned node fails.
Kueue lists the failed nodes in `status.unhealthyNodes`.
Feature gate: `TASFailedNodeReplacement` (Beta).
See: [topology-aware-scheduling](topology-aware-scheduling.md).

### Delayed topology request

A delayed topology request is a TAS request that Kueue calculates in a second pass, after an AdmissionCheck is `Ready`.
Kueue uses it with ProvisioningRequest, because the nodes do not exist at quota reservation.
Code: `kueue.DelayedTopologyRequestState` in `apis/kueue/v1beta2/workload_types.go`.

### Dynamic Resource Allocation

Dynamic Resource Allocation (DRA) is a Kubernetes API that requests devices, such as GPUs, through ResourceClaims.
Kueue counts quota for DRA devices and maps device classes to resource names with `resources.deviceClassMappings`.
Feature gate: `KueueDRAIntegration` (Beta).
Code: `pkg/dra/`.
See: [dra](dra.md).

### excludeDeviceClassNames

`resources.excludeDeviceClassNames` in the configuration lists DeviceClasses that Kueue does not charge quota for. A listed class must not appear in `deviceClassMappings`.
Feature gate: `KueueDRAExcludeDeviceClasses` (Alpha).
See: [dra](dra.md), [configuration-api](configuration-api.md).

### MultiKueue

MultiKueue (MK) dispatches Workloads from a manager cluster to worker clusters.
It is an AdmissionCheck with the controller name `kueue.x-k8s.io/multikueue`.
Feature gate: `MultiKueue` (Beta).
See: [multikueue](multikueue.md).

### Manager cluster

The manager cluster is the MultiKueue cluster where users create jobs.[^site-content-en-docs-concepts-multikueue.md]
It keeps connections to the worker clusters, creates copies of the Workloads on them, and syncs the status back.
Not the same as: [worker cluster](#worker-cluster).

### Worker cluster

A worker cluster is a MultiKueue cluster that runs the jobs.
It has its own Kueue, which admits the copy of the Workload with its own quota.
Kueue records the selected cluster in `status.clusterName` of the Workload on the manager.

### MultiKueue dispatcher

The MultiKueue dispatcher selects the worker clusters that get a copy of a Workload.
The built-in modes are `kueue.x-k8s.io/multikueue-dispatcher-all-at-once` (AllAtOnce) and `kueue.x-k8s.io/multikueue-dispatcher-incremental` (Incremental).[^apis-config-v1beta2-configuration_types.go-a3b8]
An external controller can also nominate clusters in `status.nominatedClusterNames`.
See: [multikueue](multikueue.md).

### MultiKueueAdapter

A MultiKueueAdapter is the interface that an integration implements to sync its job to worker clusters.
Code: `jobframework.MultiKueueAdapter` in `pkg/controller/jobframework/multikueue.go`.
Feature gate: `MultiKueueAdaptersForCustomJobs` (Beta) for external job types.

### managedBy

`spec.managedBy` is a field of some job APIs that names the controller that syncs the job.
In MultiKueue, the value `kueue.x-k8s.io/multikueue` on the manager stops the job controller there, so the job runs only on the worker.

### MultiKueue orchestrated preemption

MultiKueue orchestrated preemption lets only one worker cluster at a time start preemptions for a Workload.
It uses a preemption gate.
Feature gate: `MultiKueueOrchestratedPreemption` (Beta).
See: [multikueue-orchestrated-preemption](multikueue-orchestrated-preemption.md).

### Elastic job

An elastic job is a job that can change its number of Pods after admission, without suspension.[^site-content-en-docs-concepts-elastic_workload.md]
A job turns it on with the `kueue.x-k8s.io/elastic-job: "true"` annotation.
A scale-down changes the count in the current Workload; a scale-up needs a new WorkloadSlice.
Feature gate: `ElasticJobsViaWorkloadSlices` (Beta).
See: [elastic-jobs](elastic-jobs.md).

### WorkloadSlice

A WorkloadSlice is a new Workload that Kueue creates for a scale-up of an elastic job.[^pkg-workloadslicing-workloadslicing.go]
When Kueue admits the new slice, the old slice is marked `Finished` with reason `WorkloadSliceReplaced`.
The new slice refers to the old one with the `kueue.x-k8s.io/workload-slice-replacement-for` annotation.
Code: `pkg/workloadslicing/`.
Not the same as: [Variant Workload](#variant-workload).

### Concurrent Admission

Concurrent Admission keeps several admission attempts for one Workload, each on a different ResourceFlavor.[^site-content-en-docs-concepts-concurrent_admission.md]
It lets a running Workload move to a more preferred flavor when that flavor becomes free.
Code: `spec.concurrentAdmissionPolicy` of a ClusterQueue; `pkg/controller/concurrentadmission/`.
Feature gate: `ConcurrentAdmission` (Alpha).
See: [concurrent-admission](concurrent-admission.md).

### Parent Workload

A Parent Workload is the original Workload of a job under Concurrent Admission.
Kueue does not queue the Parent; it queues the Variants.
Kueue marks the Parent with the label `kueue.x-k8s.io/concurrent-admission-parent: "true"` (the Concurrent Admission parent label).[^pkg-controller-constants-constants.go]
Job authors cannot copy this label to a Workload: it is in the list of non-inheritable labels.
See: [concurrent-admission](concurrent-admission.md).

### Variant Workload

A Variant Workload is a copy of a Parent Workload that Kueue limits to one ResourceFlavor.[^site-content-en-docs-concepts-concurrent_admission.md]
The Variants try to schedule at the same time, each on its flavor.
Not the same as: [WorkloadSlice](#workloadslice).

### Dynamic Quota Orchestration

Dynamic Quota Orchestration (DQO) sets quotas from the capacity that providers report, not only from `spec.resourceGroups`.[^site-content-en-docs-concepts-dynamic_quota_orchestration.md]
It reads CapacityProviders and splits the capacity across a subtree in proportion to the nominal quotas.
Kueue writes the result to `status.effectiveQuotas`.
Feature gate: `DynamicQuotaOrchestration` (Alpha).
See: [dynamic-quota-orchestration](dynamic-quota-orchestration.md).

### EffectiveQuotaActive

`EffectiveQuotaActive` is a ClusterQueue and Cohort condition. It is `True` while Kueue uses `status.effectiveQuotas` in place of `spec.resourceGroups`.
Feature gate: `DynamicQuotaOrchestration` (Alpha).
Code: `kueue.EffectiveQuotaActive` in `apis/kueue/v1beta2/clusterqueue_types.go`.
See: [dynamic-quota-orchestration](dynamic-quota-orchestration.md).

### Workload-Aware Scheduling

Workload-Aware Scheduling (WAS) is a Kubernetes effort that makes kube-scheduler schedule groups of Pods as one unit.
The Kueue roadmap lists integration with WAS in kube-scheduler.[^README.md]
In Kueue, WAS is the work that embeds `sigs.k8s.io/scheduler-library` to simulate kube-scheduler placement for TAS Workloads during quota reservation.
It is not an AdmissionCheck. The PR label is `area/was`.
Feature gates: `SchedulerLibraryIntegration` (Alpha) and `SchedulerLibraryDeepIntegration` (Alpha).
Not the same as: [AdmissionCheck](#admissioncheck).
See: [workload-aware-scheduling](workload-aware-scheduling.md), [scheduler library integration](#scheduler-library-integration).

### Scheduler library integration

The scheduler library integration lets Kueue use `sigs.k8s.io/scheduler-library` to check Pod placement like kube-scheduler.
`SchedulerLibraryIntegration` (Alpha) needs `TopologyAwareScheduling`. It uses the library only to check if a Pod can run on a node (the shallow integration).
`SchedulerLibraryDeepIntegration` (Alpha) lets a ClusterQueue select the deep planner, which plans Pod placement and preemption with the library `ScheduleWorkload()`.
Code: `pkg/cache/scheduler/was/`, `pkg/cache/scheduler/simulator/`, `pkg/scheduler/assignment/`.
See: [workload-aware-scheduling](workload-aware-scheduling.md).

### Scheduling simulator

The scheduling simulator is an in-memory copy of the nodes and Pods on which the scheduler-library runs kube-scheduler plugins.
Kueue makes one at each scheduling cycle when `SchedulerLibraryIntegration` is on, and every change in it is reverted.[^pkg-cache-scheduler-was-simulator_factory.go]
Code: `simulator.SchedulerSimulator` in `pkg/cache/scheduler/simulator/interface.go`; `wasSimulator` in `pkg/cache/scheduler/was/`.
Not the same as: the [snapshot](#snapshot) of the scheduler cache.
See: [workload-aware-scheduling](workload-aware-scheduling.md).

### Virtual Pod

A virtual Pod is a Pod object that exists only in the scheduling simulator.
Kueue makes virtual Pods from the TAS assignment of a Workload that holds quota, so the simulator sees its capacity before the real Pods run.[^pkg-cache-scheduler-was-virtual_pods.go]
The deep planner also makes candidate virtual Pods for the Workload that it tries to place, and in-memory PodGroups for its gangs.
Code: `was.VirtualPodsForWorkload` in `pkg/cache/scheduler/was/virtual_pods.go`.

### Failure recovery

Failure recovery force-deletes Pods that stay `Terminating` on a failed node.
Feature gate: `FailureRecoveryPolicy` (Alpha).
See: [failure-recovery](failure-recovery.md).

## Job framework and integrations

### Integration

An integration is the Kueue support for one job API, for example `batch/v1` Job, JobSet or RayJob.
The configuration field `integrations.frameworks` turns integrations on.
Code: `pkg/controller/jobs/`.
See: [integrations](integrations.md).

### Job framework

The job framework is the shared library that integrations use to create Workloads and to suspend and start jobs.
Code: `pkg/controller/jobframework/`.
See: [job-framework-interface](job-framework-interface.md).

### GenericJob

`GenericJob` is the interface that each integration implements for its job type.[^pkg-controller-jobframework-interface.go]
It has methods such as `IsSuspended`, `Suspend`, `RunWithPodSetsInfo`, `RestorePodSetsInfo`, `Finished`, `PodSets` and `PodsReady`.
Code: `jobframework.GenericJob` in `pkg/controller/jobframework/interface.go`.

### Optional job interfaces

An integration can implement extra interfaces to change the default behaviour.
Examples are `JobWithReclaimablePods`, `JobWithPriorityClass`, `JobWithCustomValidation`, `JobWithManagedBy` and `ComposableJob`.[^pkg-controller-jobframework-interface.go]
Code: `pkg/controller/jobframework/interface.go`.

### ComposableJob

`ComposableJob` is the interface for a job that is made of several objects, such as a Pod group.
Code: `jobframework.ComposableJob` in `pkg/controller/jobframework/interface.go`.
See: [job-framework-interface](job-framework-interface.md), [pod-group](pod-group.md).

### JobReconciler

`JobReconciler` is the shared reconciler that runs the job framework logic for each integration.
Code: `jobframework.JobReconciler` in `pkg/controller/jobframework/reconciler.go`.

### IntegrationCallbacks

`IntegrationCallbacks` is the set of functions that an integration registers: the reconciler, the webhook, the GVK and others.
Code: `jobframework.IntegrationCallbacks` in `pkg/controller/jobframework/integrationmanager.go`.

### Implicitly enabled framework

An implicitly enabled framework is an integration that Kueue turns on because another enabled integration needs it. For example, Deployment, StatefulSet, LeaderWorkerSet and DisaggregatedSet enable `pod`.
Code: `IntegrationCallbacks.ImplicitlyEnabledFrameworkNames` in `pkg/controller/jobframework/integrationmanager.go`.
See: [job-framework-interface](job-framework-interface.md).

### Plain Pod integration

The plain Pod integration manages Pods that have no other managed owner.
Kueue adds the `kueue.x-k8s.io/admission` scheduling gate and removes it at admission.
See: [integration-plain-pod](integration-plain-pod.md).

### Pod group

A Pod group is a set of plain Pods that Kueue admits as one Workload.
The Pods share the `kueue.x-k8s.io/pod-group-name` label and the `kueue.x-k8s.io/pod-group-total-count` annotation.
See: [pod-group](pod-group.md), [integration-plain-pod](integration-plain-pod.md).

### Role hash

The `kueue.x-k8s.io/role-hash` annotation names the PodSet of a Pod in a Pod group. If it is missing, the Pod webhook writes a hash of the Pod scheduling shape.
Code: `RoleHashAnnotation` in `pkg/controller/jobs/pod/constants/constants.go`.
See: [pod-group](pod-group.md).

### Pod group fast admission

With `kueue.x-k8s.io/pod-group-fast-admission: "true"`, Kueue builds the group Workload before all Pods exist. The Workload has one PodSet with the total count.
See: [pod-group](pod-group.md), [integration-statefulset](integration-statefulset.md).

### Serving pod group

A serving pod group has `kueue.x-k8s.io/pod-group-serving: "true"`. It never finishes, and Kueue removes the finalizers of its terminated Pods on eviction.
StatefulSet and LeaderWorkerSet groups are serving groups.
See: [pod-group](pod-group.md).

### pod-suspending-parent

The Pod annotation `kueue.x-k8s.io/pod-suspending-parent` tells that a parent object (StatefulSet, LeaderWorkerSet or Deployment) manages the Pod. The Pod webhook gates the Pod but does not add the Kueue finalizer.
Code: `SuspendedByParentAnnotation` in `pkg/controller/jobs/pod/constants/constants.go`.
See: [pod-group](pod-group.md), [labels-and-annotations](labels-and-annotations.md).

### is-group-workload

Kueue sets the Workload annotation `kueue.x-k8s.io/is-group-workload: "true"` when it creates a Pod group Workload. The Pod controller adopts an existing Workload only if it has this marker (`PodIntegrationValidateGroupOwner`, Beta).
Code: `NewGroupWorkload` in `pkg/controller/jobs/pod/pod_controller.go`.
See: [pod-group](pod-group.md), [security](security.md).

### Serving workload

A serving workload is a long-running application, such as a Deployment, StatefulSet or LeaderWorkerSet.
Kueue manages its Pods through Pod groups, and the Workload stays admitted while the application runs.
See: [integration-statefulset](integration-statefulset.md), [integration-leaderworkerset](integration-leaderworkerset.md).

### DisaggregatedSet

DisaggregatedSet is a LeaderWorkerSet API kind that runs several LeaderWorkerSets (roles), for example `prefill` and `decode`, as one unit for LLM inference. Kueue admits and preempts each slice as one Workload, and the integration enables `pod`.
Framework: `disaggregatedset.x-k8s.io/disaggregatedset`. Feature gate: `DisaggregatedSetIntegration` (Alpha, v0.21).
Code: `pkg/controller/jobs/disaggregatedset/`.
See: [integrations](integrations.md), [kep-index](kep-index.md) (KEP-11952).

### External framework

An external framework is a job type that a controller outside Kueue integrates with the job framework.
The configuration fields `integrations.externalFrameworks` and `multiKueue.externalFrameworks` list them.

### manageJobsWithoutQueueName

`manageJobsWithoutQueueName` tells Kueue to manage jobs that have no queue name.
Code: field in `apis/config/v1beta2/configuration_types.go`.
See: [manage-jobs-selectively](manage-jobs-selectively.md).

### managedJobsNamespaceSelector

`managedJobsNamespaceSelector` limits the namespaces in which Kueue manages jobs.
Code: field in `apis/config/v1beta2/configuration_types.go`.
See: [manage-jobs-selectively](manage-jobs-selectively.md).

### LocalQueue defaulting

LocalQueue defaulting sets the queue name to `default` for a job without one, when the namespace has a LocalQueue named `default`.
Code: `constants.DefaultLocalQueueName`; `pkg/controller/jobframework/defaults.go`.
See: [local-queue-defaulting](local-queue-defaulting.md).

### Webhook

Kueue uses mutating webhooks to set defaults, and validating webhooks to reject bad objects and bad changes.
See: [webhooks](webhooks.md).

### Finalizers

Kueue uses the `kueue.x-k8s.io/resource-in-use` finalizer on Workloads, ClusterQueues, ResourceFlavors, AdmissionChecks and Topologies.[^pkg-controller-tas-topology_controller.go-a3b8]
Kueue uses the `kueue.x-k8s.io/managed` finalizer on the Pods that it manages.
Kueue must remove each finalizer that it adds.

### Labels and annotations to copy

The configuration fields `integrations.labelKeysToCopy` and `integrations.annotationKeysToCopy` tell Kueue to copy these keys from the job to the Workload.
Feature gate: `AnnotationKeysToCopy` (Beta) for annotations.

## Configuration and feature gates

### Kueue manager

The Kueue manager is the `kueue-controller-manager` Deployment in the `kueue-system` namespace.
It runs the controllers, the scheduler, the webhooks and, when enabled, the visibility server.
Code: `cmd/kueue/`.
See: [architecture](architecture.md), [controller-manager](controller-manager.md), [deployment](deployment.md).

### RoleTracker

The RoleTracker keeps the high-availability role of a manager replica: `leader`, `follower` or `standalone`. Metrics and logs use it.
Code: `roletracker.RoleTracker` in `pkg/util/roletracker/tracker.go`.
See: [controller-manager](controller-manager.md), [metrics](metrics.md).

### Configuration

The Kueue configuration is the `Configuration` object that the manager reads at start.
It holds the integrations, WaitForPodsReady, Fair Sharing, resources, MultiKueue and feature gates.
Code: `apis/config/v1beta2/configuration_types.go`.
See: [configuration-api](configuration-api.md).

### Internal certificate management

With `internalCertManagement.enable: true` (the default), Kueue makes and self-signs the certificates of the webhooks, the metrics endpoint and the visibility endpoint. When it is off, a third party, for example cert-manager, must give them.
Code: `InternalCertManagement` in `apis/config/v1beta2/configuration_types.go`.
See: [configuration-api](configuration-api.md), [deployment](deployment.md).

### Feature gate

A feature gate is a named switch that turns a feature on or off.
Kueue declares its gates in `pkg/features/kube_features.go`.
New logic goes behind a feature gate.
See: [feature-gates](feature-gates.md).

### Feature stages

Alpha features are off by default, and their API can change.
Beta features are usually on by default.
GA features are always on, and Kueue later removes their gate.
Deprecated gates stay for a time before removal.
See: [feature-gates](feature-gates.md).

### objectRetentionPolicies

`objectRetentionPolicies.workloads` tells Kueue to delete Workloads some time after they finish (`afterFinished`) or after Kueue deactivates them (`afterDeactivatedByKueue`).
See: [workload-garbage-collection](workload-garbage-collection.md).

## Observability and tools

### Metrics

Kueue exports Prometheus metrics with the prefix `kueue_`, for ClusterQueues, LocalQueues, Cohorts and the scheduler.
Feature gate: `LocalQueueMetrics` (Beta) for the LocalQueue metrics.
See: [metrics](metrics.md).

### replica_role label

All Kueue metrics except `kueue_feature_enabled` and `kueue_build_info` have the `replica_role` label: `leader`, `follower` or `standalone`.
See: [metrics](metrics.md).

### underlying_cause label

The `underlying_cause` metric label gives a finer cause next to `reason`. On eviction metrics, it is the detail of the eviction reason. On `kueue_unadmitted_workloads`, it is the `QuotaReserved=False` reason.
See: [metrics](metrics.md), [unadmitted-workloads-observability](unadmitted-workloads-observability.md).

### Visibility API

The Visibility API shows the pending Workloads of a ClusterQueue or LocalQueue, in queue order.
It is the `pendingworkloads` subresource in the `visibility.kueue.x-k8s.io/v1beta2` API.
Feature gate: `VisibilityOnDemand` (Beta).
See: [visibility-api](visibility-api.md).

### KueueViz

KueueViz is the web dashboard of Kueue.
Code: `cmd/kueueviz/`.
See: [dashboard](dashboard.md).

### kueuectl

`kueuectl` is the `kubectl` plugin of Kueue, used as `kubectl kueue`.
It lists, creates, stops and resumes Kueue objects.
Code: `cmd/kueuectl/`.
See: [kueuectl](kueuectl.md).

### kueue-importer

The importer is a tool that brings running Pods under Kueue management.
It was in `cmd/importer/` until PR #21265. It is now in the `kubernetes-sigs/kueue-addons` repository.
See: [importer](importer.md).

### Experimental integrations

The experimental integrations are controllers in `cmd/experimental/` that are not part of the Kueue binary, for example `kueue-priority-booster`.[^cmd-experimental-README.md]
Kueue releases do not include their images, and the project does not promise long-term support for them.
See: [experimental-tools](experimental-tools.md).

### kueue-populator

`kueue-populator` is a controller that creates a LocalQueue in each namespace that the `namespaceSelector` of a ClusterQueue selects.
It was in `cmd/experimental/kueue-populator/` until PR #21370. It is now in the `kubernetes-sigs/kueue-addons` repository.
See: [experimental-tools](experimental-tools.md).

### kueue-priority-booster

`kueue-priority-booster` is an experimental controller that sets `spec.priorityBoost` on Workloads, for example for time sharing.
Code: `cmd/experimental/kueue-priority-booster/`.
See: [experimental-tools](experimental-tools.md), [preemption-cost](preemption-cost.md).

### Agent skills

The Kueue repository keeps skills for AI coding agents in `cmd/experimental/skills/`, for example `reviewer`, `kep-writing` and `kueue-flake-debugger`. The root `AGENTS.md` gives the agent instructions.
See: [experimental-tools](experimental-tools.md).

### Scheduling stats

`status.schedulingStats.evictions` counts the evictions of a Workload by reason and underlying cause.[^site-content-en-docs-concepts-workload.md]

### Unadmitted Workloads observability

This feature gives detailed reasons on the `QuotaReserved` condition of a pending Workload, for example `WaitingForQuota` or `NoMatchingFlavor`.
Feature gate: `UnadmittedWorkloadsObservability` (Beta).
See: [unadmitted-workloads-observability](unadmitted-workloads-observability.md).

## Project process

### Prow

Prow is the Kubernetes CI and automation system.
It runs the tests, reads slash commands in PR comments, and sets labels.
See: [review-practices](review-practices.md#prow-commands).

### Tide

Tide is the Prow component that merges a PR when it has the required labels and the tests pass.

### /lgtm

`/lgtm` is the Prow command with which a reviewer says that the change looks good.
It adds the `lgtm` label.
A new push removes the label.

### /approve

`/approve` is the Prow command with which an approver from `OWNERS` accepts the change.
It adds the `approved` label.
A PR needs both `lgtm` and `approved` to merge.

### /hold

`/hold` stops the merge of a PR with the `do-not-merge/hold` label.
`/hold cancel` or `/unhold` removes the hold.

### /retest

`/retest` runs the failed CI jobs of a PR again.

### /ok-to-test

`/ok-to-test` lets CI run on a PR from an author who is not a member of the organization.
It removes the `needs-ok-to-test` label.

### /kind and /area

`/kind` sets the type label of a PR, for example `kind/bug`, `kind/feature`, `kind/cleanup`, `kind/documentation` or `kind/kep`.[^.github-PULL_REQUEST_TEMPLATE.md]
`/area` sets the area label, for example `area/tas`, `area/multikueue` or `area/was`.

### needs-rebase

`needs-rebase` is the label that Prow sets when a PR has merge conflicts with its base branch.
Rebase the branch to remove it.

### /cherry-pick

`/cherry-pick release-0.X` asks the cherry-pick bot to open a PR with the same change on a release branch, after the merge.
The form `/cherrypick` also works.
See: [release-process](release-process.md).

### Release branch

A release branch, `release-0.X`, holds the patch releases of one minor version.
Bug fixes go to `main` first and then go to release branches by cherry-pick.
See: [release-process](release-process.md).

### Release note

Each PR has a `release-note` block in its description.[^.github-PULL_REQUEST_TEMPLATE.md]
The note tells the change from the view of the user; write `NONE` when the user sees no change.
Add an `ACTION REQUIRED:` section when users must do upgrade steps.
See: [code-quality](code-quality.md).

### OWNERS

An `OWNERS` file lists the reviewers and approvers for a directory or for file patterns.[^OWNERS]
`OWNERS_ALIASES` defines groups, such as `kueue-approvers` and `kueue-reviewers`.
See: [review-practices](review-practices.md#owners-files-and-aliases).

### Reviewer and approver

A reviewer can give `/lgtm`.
An approver can also give `/approve` for the files that its `OWNERS` entry covers.
An emeritus approver is a former approver with no active role.
See: [review-practices](review-practices.md#the-approval-process).

### KEP

A KEP (Kubernetes Enhancement Proposal) is a design document for a new feature or an API change.
Kueue keeps its KEPs in `keps/<issue number>-<name>/`, with a `README.md` and a `kep.yaml`.
Take API changes and new mechanisms through a KEP first.
See: [code-quality](code-quality.md), [kep-index](kep-index.md).

### Unit, integration and e2e tests

Unit tests are `_test.go` files next to the code.
Integration tests in `test/integration/` run the controllers against an `envtest` API server, without nodes.
E2E tests in `test/e2e/` run Kueue in `kind` clusters.
See: [testing](testing.md), [testing-integration](testing-integration.md), [testing-e2e](testing-e2e.md), [build-system](build-system.md).

### envtest

envtest is the controller-runtime test environment that starts a real `kube-apiserver` and `etcd`, without nodes. The integration tests use it, and `setup-envtest` downloads its binaries.
See: [testing-integration](testing-integration.md).

### E2E_MODE and the e2e suites

`E2E_MODE` sets the life cycle of the kind clusters in an e2e run: `ci` (the default) creates and deletes them, and `dev` reuses and keeps them.
The suites are in `test/e2e/`: `singlecluster`, `multikueue`, `certmanager`, `dra`, `kueueviz`, `networkpolicy`, `sequential` and `config`.
Code: `hack/testing/e2e-common.sh`.
See: [testing-e2e](testing-e2e.md).

### Flake

A flake is a test that sometimes fails without a code change.
Kueue tracks flakes in issues with the `kind/flake` label.
See: [testing](testing.md).

## Abbreviations

| Abbreviation | Meaning | Entry |
| :---- | :---- | :---- |
| AC | AdmissionCheck | [AdmissionCheck](#admissioncheck) |
| AFS | Admission Fair Sharing | [Admission Fair Sharing](#admission-fair-sharing) |
| CA | Cluster Autoscaler | [ProvisioningRequest](#provisioningrequest) |
| CQ | ClusterQueue | [ClusterQueue](#clusterqueue) |
| CRD | CustomResourceDefinition | [API group and versions](#api-group-and-versions) |
| DQO | Dynamic Quota Orchestration, also the `DynamicQuotaOrchestrator` object | [Dynamic Quota Orchestration](#dynamic-quota-orchestration) |
| DRA | Dynamic Resource Allocation | [Dynamic Resource Allocation](#dynamic-resource-allocation) |
| DRS | Dominant Resource Share | [Dominant Resource Share](#dominant-resource-share) |
| e2e | End-to-end test | [Unit, integration and e2e tests](#unit-integration-and-e2e-tests) |
| FG | Feature gate | [Feature gate](#feature-gate) |
| FS | Fair Sharing | [Fair Sharing](#fair-sharing) |
| GA | General availability | [Feature stages](#feature-stages) |
| GVK | Group, Version, Kind | [IntegrationCallbacks](#integrationcallbacks) |
| KEP | Kubernetes Enhancement Proposal | [KEP](#kep) |
| LQ | LocalQueue | [LocalQueue](#localqueue) |
| LWS | LeaderWorkerSet | [Serving workload](#serving-workload) |
| MK | MultiKueue | [MultiKueue](#multikueue) |
| PR | Pull request | [Prow](#prow) |
| PRC | ProvisioningRequestConfig | [ProvisioningRequestConfig](#provisioningrequestconfig) |
| ProvReq | ProvisioningRequest | [ProvisioningRequest](#provisioningrequest) |
| RF | ResourceFlavor | [ResourceFlavor](#resourceflavor) |
| SSA | Server-side apply | none |
| TAS | Topology-Aware Scheduling | [Topology-Aware Scheduling](#topology-aware-scheduling) |
| WAS | Workload-Aware Scheduling | [Workload-Aware Scheduling](#workload-aware-scheduling) |
| WL | Workload | [Workload](#workload) |
| WPC | WorkloadPriorityClass | [WorkloadPriorityClass](#workloadpriorityclass) |

[^kueue-docs-concepts]: [Kueue concepts](https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/site/content/en/docs/concepts/_index.md)
[^site-content-en-docs-concepts-admission.md]: [Admission](https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/site/content/en/docs/concepts/admission.md)
[^site-content-en-docs-concepts-workload.md]: [Workload](https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/site/content/en/docs/concepts/workload.md)
[^site-content-en-docs-concepts-cohort.md]: [Cohort](https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/site/content/en/docs/concepts/cohort.md)
[^site-content-en-docs-concepts-preemption-_index.md]: [Preemption](https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/site/content/en/docs/concepts/preemption/_index.md)
[^site-content-en-docs-concepts-cluster_queue.md]: [Cluster Queue](https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/site/content/en/docs/concepts/cluster_queue.md)
[^site-content-en-docs-concepts-preemption-configurable_preemption.md]: [Configurable Preemptions](https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/site/content/en/docs/concepts/preemption/configurable_preemption.md)
[^site-content-en-docs-concepts-elastic_workload.md]: [Elastic Workloads](https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/site/content/en/docs/concepts/elastic_workload.md)
[^site-content-en-docs-concepts-concurrent_admission.md]: [Concurrent Admission](https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/site/content/en/docs/concepts/concurrent_admission.md)
[^site-content-en-docs-concepts-dynamic_quota_orchestration.md]: [Dynamic Quota Orchestration](https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/site/content/en/docs/concepts/dynamic_quota_orchestration.md)
[^site-content-en-docs-concepts-multikueue.md]: [MultiKueue](https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/site/content/en/docs/concepts/multikueue.md)
[^apis-kueue-v1beta2-workload_types.go]: [workload_types.go](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go)
[^apis-kueue-v1beta2-clusterqueue_types.go]: [clusterqueue_types.go](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/clusterqueue_types.go)
[^apis-kueue-v1beta2-admissioncheck_types.go]: [admissioncheck_types.go](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/admissioncheck_types.go)
[^apis-config-v1beta2-configuration_types.go]: [configuration_types.go](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/config/v1beta2/configuration_types.go)
[^pkg-features-kube_features.go]: [kube_features.go](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go)
[^pkg-workload-workload.go]: [workload.go](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/workload.go)
[^pkg-workloadslicing-workloadslicing.go]: [workloadslicing.go](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workloadslicing/workloadslicing.go)
[^pkg-controller-jobframework-interface.go]: [interface.go](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/interface.go)
[^pkg-constants-constants.go]: [pkg/constants/constants.go](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/constants/constants.go)
[^pkg-controller-constants-constants.go]: [pkg/controller/constants/constants.go](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/constants/constants.go)
[^.github-PULL_REQUEST_TEMPLATE.md]: [PR template](https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/.github/PULL_REQUEST_TEMPLATE.md)
[^OWNERS]: [OWNERS](https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/OWNERS)
[^apis-kueue-v1beta2-constants.go]: [apis/kueue/v1beta2/constants.go](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/constants.go)
[^pkg-scheduler-flavorassigner-assignment.go]: [assignment.go](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/flavorassigner/assignment.go)
[^pkg-scheduler-assignment-plannerfactory-planner_factory.go]: [planner_factory.go](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/assignment/plannerfactory/planner_factory.go)
[^pkg-cache-scheduler-was-simulator_factory.go]: [simulator_factory.go](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/was/simulator_factory.go)
[^pkg-cache-scheduler-was-virtual_pods.go]: [virtual_pods.go](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/was/virtual_pods.go)
[^pkg-scheduler-preemption-preemption_oracle.go]: [preemption_oracle.go](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/preemption_oracle.go)
[^cmd-experimental-README.md]: [cmd/experimental/README.md](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/experimental/README.md)
[^pr-15412]: [PR #15412](https://github.com/kubernetes-sigs/kueue/pull/15412)
[^README.md]: [Kueue README](https://github.com/kubernetes-sigs/kueue/blob/b75cd1fefb77b2082b2cf86368ebcee22fb2c26f/README.md)
[^pkg-cache-scheduler-tas_residual_pods.go-a3b8]: [`pkg/cache/scheduler/tas_residual_pods.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/tas_residual_pods.go)
[^apis-config-v1beta2-configuration_types.go-a3b8]: [`apis/config/v1beta2/configuration_types.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/config/v1beta2/configuration_types.go#L451)
[^pkg-controller-tas-topology_controller.go-a3b8]: [`pkg/controller/tas/topology_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/tas/topology_controller.go#L126)
