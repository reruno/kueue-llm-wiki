---
type: Concept
title: Kueue overview
description: "Kueue is a Kubernetes-native job queueing system: it decides when a job waits, when Kubernetes can create its Pods, and when Kueue stops it, and it does not replace `kube-scheduler` or the job controllers."
tags: [start-here]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: site-data-adopters.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/site/data/adopters.yaml
  - id: pr-18209
    resource: https://github.com/kubernetes-sigs/kueue/pull/18209
  - id: pr-17456
    resource: https://github.com/kubernetes-sigs/kueue/pull/17456
  - id: pr-17718
    resource: https://github.com/kubernetes-sigs/kueue/pull/17718
  - id: pr-17543
    resource: https://github.com/kubernetes-sigs/kueue/pull/17543
  - id: pr-17807
    resource: https://github.com/kubernetes-sigs/kueue/pull/17807
  - id: pr-17842
    resource: https://github.com/kubernetes-sigs/kueue/pull/17842
  - id: pr-17766
    resource: https://github.com/kubernetes-sigs/kueue/pull/17766
  - id: pr-17770
    resource: https://github.com/kubernetes-sigs/kueue/pull/17770
  - id: README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/README.md
  - id: site-content-en-docs-getting-started-installation.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/site/content/en/docs/getting-started/installation.md
  - id: site-content-en-docs-tasks-troubleshooting-troubleshooting_delete_clusterqueue.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/site/content/en/docs/tasks/troubleshooting/troubleshooting_delete_clusterqueue.md
  - id: pkg-controller-jobs
    resource: https://github.com/kubernetes-sigs/kueue/tree/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs
  - id: pkg-controller-jobframework-defaults.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/defaults.go
  - id: pkg-controller-jobframework-reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/reconciler.go
  - id: pkg-scheduler-scheduler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/scheduler.go
  - id: pkg-cache-queue-manager.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/manager.go
  - id: pkg-cache-scheduler-snapshot.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/snapshot.go
  - id: apis-kueue-v1beta2
    resource: https://github.com/kubernetes-sigs/kueue/tree/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2
  - id: pkg-podset-podset.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/podset/podset.go
  - id: pkg-controller-admissionchecks-provisioning-controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T13:16:13Z" }
x-code-commit: "a3b839e52762f045b814769e0ea8cf9434a12a34"
---

# Kueue overview

## What Kueue is

Kueue is a SIG-Scheduling subproject (home: `kubernetes-sigs/kueue`) that sits between users and existing job APIs. It is a lightweight add-on: rather than re-implementing scheduling, Kueue leaves Pod placement to `kube-scheduler` and instead gates *which* Workloads reach it by toggling `.spec.suspend` on jobs or injecting Pod scheduling gates.

The unit of quota and priority in Kueue is the **job** — not the Pod. Decisions about admission, preemption, and borrowing are made at the [workload](workload.md) level, which is Kueue's wrapper around an underlying job object.

## Problems it solves

- **Batch scheduling on Kubernetes.** `kube-scheduler` is pod-centric; it has no notion of "this is one job of 256 Pods that must all start together." Kueue adds that layer.
- **Multi-tenant quota sharing.** Hierarchical [cluster-queue](cluster-queue.md)s, [local-queue](local-queue.md)s, and [cohort](cohort.md)s let multiple teams share a cluster with enforceable fair-shares and borrowing/lending between teams.
- **Heterogeneous workload support.** One Kueue installation manages many job types. At the snapshot, `pkg/controller/jobs` has integrations for `batch/v1` Job, JobSet, the Kubeflow jobs (PyTorchJob, TFJob, XGBoostJob, PaddleJob, JAXJob, MPIJob), TrainJob, RayJob, RayCluster, RayService, SparkApplication, AppWrapper, LeaderWorkerSet, Deployment, StatefulSet, DisaggregatedSet and plain Pods[^pkg-controller-jobs]. Argo Workflows run through the plain Pod integration. See [integrations](integrations.md).
- **Gang scheduling.** All-or-nothing admission for jobs that require a minimum Pod count to make progress; see [gang-scheduling](gang-scheduling.md).
- **Topology-aware placement.** Co-locate Pods within a rack/block/zone for bandwidth-sensitive training — see [topology-aware-scheduling](topology-aware-scheduling.md).
- **Multi-cluster dispatch.** From a manager cluster, queue a Workload once and let Kueue pick a worker cluster with free capacity — see [multikueue](multikueue.md).

## API objects at a glance

All Kueue objects are in the API group `kueue.x-k8s.io`, version `v1beta2`[^apis-kueue-v1beta2]. The `v1alpha1` version holds opt-in alpha objects; see [api-versions](api-versions.md).

| Kind | Scope | Short names | Role | Page |
| :--- | :--- | :--- | :--- | :--- |
| `Workload` | Namespaced | `kwl` | The unit of admission. One Workload stands for one job. | [workload](workload.md) |
| `LocalQueue` | Namespaced | `queue`, `lq` | The queue that tenants submit to. It points to one ClusterQueue. | [local-queue](local-queue.md) |
| `ClusterQueue` | Cluster | `cq` | Owns the quota, the queueing strategy and the preemption policy. | [cluster-queue](cluster-queue.md) |
| `Cohort` | Cluster | `co` | Groups ClusterQueues and Cohorts that share unused quota. | [cohort](cohort.md) |
| `ResourceFlavor` | Cluster | `flavor`, `rf` | Describes one kind of node with labels, taints and tolerations. | [resource-flavor](resource-flavor.md) |
| `AdmissionCheck` | Cluster | `ac` | A gate that a controller must set to `Ready` before admission. | [admission-check](admission-check.md) |
| `WorkloadPriorityClass` | Cluster | `wpc` | A priority for queueing and preemption only. | [workload-priority](workload-priority.md) |
| `Topology` | Cluster | `topo` | The node levels for Topology-Aware Scheduling. | [topology-aware-scheduling](topology-aware-scheduling.md) |
| `ProvisioningRequestConfig` | Cluster | `prc` | Parameters of the ProvisioningRequest AdmissionCheck. | [admission-check](admission-check.md) |
| `MultiKueueConfig`, `MultiKueueCluster` | Cluster | `mkconf`, `mkc` | Worker clusters for MultiKueue. | [multikueue](multikueue.md) |

The arrows show which field points to which object:

```mermaid
graph LR
  Job["Job (batch/v1, JobSet, RayJob, ...)"] -- "label kueue.x-k8s.io/queue-name" --> LQ[LocalQueue]
  Job -- "owner of" --> WL[Workload]
  WL -- "spec.queueName" --> LQ
  LQ -- "spec.clusterQueue" --> CQ[ClusterQueue]
  CQ -- "spec.cohortName" --> CO[Cohort]
  CO -- "spec.parentName" --> CO
  CQ -- "spec.resourceGroups[].flavors[].name" --> RF[ResourceFlavor]
  CQ -- "spec.admissionChecksStrategy" --> AC[AdmissionCheck]
  RF -- "spec.topologyName" --> TP[Topology]
  WL -- "spec.priorityClassRef" --> WPC[WorkloadPriorityClass]
```

## How a job goes through Kueue

1. A user creates a job with the `kueue.x-k8s.io/queue-name` label. If a LocalQueue named `default` exists in the namespace, the webhook adds the label (see [local-queue-defaulting](local-queue-defaulting.md)).
2. The mutating webhook of the integration suspends the job: `IntegrationManager.ApplyDefaultForSuspend`[^pkg-controller-jobframework-defaults.go] ([`defaults.go:38`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/defaults.go#L38)).
3. The job reconciler of the integration creates the Workload and owns it: `JobReconciler.ensureOneWorkload`[^pkg-controller-jobframework-reconciler.go] ([`reconciler.go:1303`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/reconciler.go#L1303)). The Workload reconciler does not create Workloads.
4. The queue manager puts the Workload in the heap of its ClusterQueue. In each cycle, the scheduler takes the heads with `Manager.Heads`[^pkg-cache-queue-manager.go] ([`manager.go:1074`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/manager.go#L1074)) and a snapshot of the cache with `Cache.Snapshot`[^pkg-cache-scheduler-snapshot.go] ([`snapshot.go:316`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/snapshot.go#L316)).
5. The scheduler assigns flavors, preempts if necessary, and writes `status.admission` with `QuotaReserved=True`: `Scheduler.schedule`[^pkg-scheduler-scheduler.go] ([`scheduler.go:381`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/scheduler.go#L381)). See [scheduler-internals](scheduler-internals.md).
6. If the ClusterQueue has AdmissionChecks, their controllers set each check state. When all checks are `Ready`, the Workload gets `Admitted=True`. See [admission](admission.md).
7. The job reconciler injects the flavor node labels and tolerations into the Pod templates and unsuspends the job: `JobReconciler.startJob` ([`reconciler.go:2135`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/reconciler.go#L2135)). For TAS, it also adds the `kueue.x-k8s.io/topology` scheduling gate[^pkg-podset-podset.go], which the TAS ungater removes later.
8. `kube-scheduler` places the Pods. When the job finishes, the job reconciler sets `Finished=True` and the cache releases the quota.

## Where the code lives

| Path | Content |
| :--- | :--- |
| [`apis/kueue/v1beta2`](https://github.com/kubernetes-sigs/kueue/tree/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2) | The Go types and the CEL rules of the API objects. |
| [`apis/config/v1beta2`](https://github.com/kubernetes-sigs/kueue/tree/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/config/v1beta2) | The `Configuration` type of the manager. |
| [`client-go`](https://github.com/kubernetes-sigs/kueue/tree/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/client-go) | The generated clientset, informers, listers and apply configurations. See [api-versions](api-versions.md#generated-client-go). |
| [`cmd/kueue`](https://github.com/kubernetes-sigs/kueue/tree/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueue) | The `kueue-controller-manager` binary. |
| [`pkg/scheduler`](https://github.com/kubernetes-sigs/kueue/tree/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler) | The scheduling loop, the flavor assigner and preemption. |
| [`pkg/cache/scheduler`](https://github.com/kubernetes-sigs/kueue/tree/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler) | The scheduler cache: quota, usage, the Cohort tree and TAS. |
| [`pkg/cache/queue`](https://github.com/kubernetes-sigs/kueue/tree/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue) | The queue manager: the heaps of pending Workloads. |
| [`pkg/controller/core`](https://github.com/kubernetes-sigs/kueue/tree/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core) | Reconcilers for Workload, ClusterQueue, LocalQueue, Cohort, ResourceFlavor and AdmissionCheck. |
| [`pkg/controller/jobframework`](https://github.com/kubernetes-sigs/kueue/tree/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework) | The `GenericJob` interface and the shared job reconciler. |
| [`pkg/controller/jobs`](https://github.com/kubernetes-sigs/kueue/tree/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs) | One package for each integration. |
| [`pkg/controller/admissionchecks`](https://github.com/kubernetes-sigs/kueue/tree/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks) | The built-in AdmissionCheck controllers: MultiKueue, ProvisioningRequest, CapacityBuffer. |
| [`pkg/controller/tas`](https://github.com/kubernetes-sigs/kueue/tree/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/tas) | TAS controllers, for example the topology ungater. |
| [`pkg/webhooks`](https://github.com/kubernetes-sigs/kueue/tree/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/webhooks) | Webhooks for the Kueue objects. The job webhooks are in the integration packages. |
| [`pkg/visibility`](https://github.com/kubernetes-sigs/kueue/tree/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/visibility) | The on-demand visibility API server. |

For the controllers and the in-memory state, see [architecture](architecture.md) and [cache-architecture](cache-architecture.md).

## Who uses it

Primary users are **platform teams** running shared Kubernetes clusters for ML/AI training, HPC, data processing, or CI. Fair-share quota enforcement across teams on expensive accelerators (GPUs, TPUs) is the most common motivation.

Recurring themes in the issue tracker confirm this audience: RayJob adoption ([issue #10438](https://github.com/kubernetes-sigs/kueue/issues/10438)), PyTorchJob gang-scheduling ([issue #2796](https://github.com/kubernetes-sigs/kueue/issues/2796)), DRA/device support ([PR #3071](https://github.com/kubernetes-sigs/kueue/pull/3071)), and topology-aware placement for ML training ([issue #2724](https://github.com/kubernetes-sigs/kueue/issues/2724)).

### Public adopters list

The website's adopters page renders `site/data/adopters.yaml` as text cards. Each entry has a name, a URL, a type (`End User` or `Provider`), a one-sentence description and an optional contact. PR #17456 added Etsy to the list. PR #18209 expanded the file to 31 organizations and removed the old `integrations` field. At kueue@68f405c26 the list has these organizations: Canva, CyberAgent, DaoCloud, WattIQ, Horizon, FAR AI, Shopee, Mondoo, Google Cloud, Onna Technologies, IBM Research, Innovatrics, Red Hat, Octue, LY Corporation, Preferred Networks, Wayve, Krea AI, Parasail, Netflix, the NYCU Office of AI Affairs, CoreWeave, Etsy, AI21 Labs, Ant Group, Apple, CERN, China Merchants Bank, Cohere, Meta and Runway. The Etsy entry says that its ML platform runs elastic RayClusters through ProvisioningRequest admission[^site-data-adopters.yaml][^pr-17456][^pr-18209]. To add an organisation, append an entry to that file in a PR with `/area website`.

## Supported Kubernetes versions

Kubernetes **1.35 or newer** is recommended. Only those versions are officially supported and tested; older ones may work. Kueue drops a Kubernetes minor when it reaches end of life: 1.34 was removed from the e2e matrix and the docs on its EOL date, 2026-10-27[^pr-17807][^README.md][^site-content-en-docs-getting-started-installation.md]. The tested set and how it changes: [release-process: Kubernetes version support](release-process.md#kubernetes-version-support).

## The landing README

pr-17718 (merged 2026-10-27, by mimowo) turned `README.md` into a short landing page:

- capabilities at a glance;
- a **Get started** section with the support statement, one `kubectl apply --server-side` of the latest `manifests.yaml`, and a link to the quick start;
- collapsible sections for integrations, roadmap, configuration and operations guides, production readiness, and testing and compatibility, which includes the TestGrid dashboards per Kubernetes version.

The PR says every earlier link was kept (146 unique links); only the badge images were dropped. pr-17543 added **Help Kueue grow**: star the repository, add your organisation to `site/data/adopters.yaml`, or share an experience on Medium with the `kueue` tag[^pr-17718][^pr-17543]. On release branches, `make prepare-release-branch` rewrites the README's doc links to the branch's versioned docs (`/v0.X/docs/`)[^pr-17842] (see [release-process](release-process.md)).

## Uninstalling: delete Kueue objects first

Kueue puts the `kueue.x-k8s.io/resource-in-use` finalizer on Workloads, ClusterQueues, ResourceFlavors, AdmissionChecks and Topologies, and `kueue.x-k8s.io/managed` on the Pods it manages. **Only the Kueue controller removes them.** Deleting the release manifests or the Helm release while such objects exist removes the controller together with the CRDs, and the objects and CRDs stay `Terminating`. The installation guide (pr-17766, published to the website by pr-17770) now says to delete, while the controller still runs, in this order:

1. Jobs submitted to Kueue (Jobs, JobSets, Pods and so on).
2. Leftover Workloads, for example a prebuilt Workload that no job adopted.
3. LocalQueues and ClusterQueues.
4. Cohorts, ResourceFlavors and AdmissionChecks.
5. Topologies.

LocalQueues and Cohorts carry no finalizer and are in the list only because of what references them. If Kueue was already uninstalled, the troubleshooting page ("What if Kueue was uninstalled first?") says to remove **only** Kueue's finalizer entry from each stuck object and keep other controllers' finalizers. Never do that while the controller runs, because it bypasses checks such as deleting a ClusterQueue whose quota is still in use[^pr-17766][^site-content-en-docs-getting-started-installation.md][^site-content-en-docs-tasks-troubleshooting-troubleshooting_delete_clusterqueue.md]. See [cluster-queue](cluster-queue.md), [workload](workload.md).

## What Kueue is not

- It is **not** a replacement for `kube-scheduler`. It does not make placement decisions (which node a Pod lands on); it only decides *when* a Pod gets to exist.
- It is **not** a job runtime. The actual job execution is handled by `Job`, `JobSet`, `RayJob`, etc. — the upstream controllers Kueue integrates with.
- It is **not** a cluster autoscaler, though it can integrate with one through the [admission-check](admission-check.md) + ProvisioningRequest mechanism. The built-in controller handles AdmissionChecks with `controllerName: kueue.x-k8s.io/provisioning-request`[^pkg-controller-admissionchecks-provisioning-controller.go].

## Related pages

- [architecture](architecture.md) — how the pieces fit together.
- [api-versions](api-versions.md) — `v1beta2`, the alpha APIs and the generated client-go.
- [workload](workload.md) — the gated-job object.
- [cluster-queue](cluster-queue.md) — the quota pool.
- [integrations](integrations.md) — which job APIs are supported.
- [release-process](release-process.md) — releases, supported Kubernetes versions.
- [kueuectl](kueuectl.md), [dashboard](dashboard.md) — the CLI and the KueueViz UI.

[^site-data-adopters.yaml]: [`site/data/adopters.yaml`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/site/data/adopters.yaml)
[^pr-18209]: [PR #18209](https://github.com/kubernetes-sigs/kueue/pull/18209)
[^pr-17456]: [PR #17456](https://github.com/kubernetes-sigs/kueue/pull/17456)
[^pr-17807]: [PR #17807](https://github.com/kubernetes-sigs/kueue/pull/17807)
[^README.md]: [`README.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/README.md)
[^site-content-en-docs-getting-started-installation.md]: [`site/content/en/docs/getting-started/installation.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/site/content/en/docs/getting-started/installation.md)
[^pr-17718]: [PR #17718](https://github.com/kubernetes-sigs/kueue/pull/17718)
[^pr-17543]: [PR #17543](https://github.com/kubernetes-sigs/kueue/pull/17543)
[^pr-17842]: [PR #17842](https://github.com/kubernetes-sigs/kueue/pull/17842)
[^pr-17766]: [PR #17766](https://github.com/kubernetes-sigs/kueue/pull/17766)
[^site-content-en-docs-tasks-troubleshooting-troubleshooting_delete_clusterqueue.md]: [`site/content/en/docs/tasks/troubleshooting/troubleshooting_delete_clusterqueue.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/site/content/en/docs/tasks/troubleshooting/troubleshooting_delete_clusterqueue.md)
[^pkg-controller-jobs]: [`pkg/controller/jobs`](https://github.com/kubernetes-sigs/kueue/tree/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs)
[^apis-kueue-v1beta2]: [`apis/kueue/v1beta2`](https://github.com/kubernetes-sigs/kueue/tree/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2)
[^pkg-controller-jobframework-defaults.go]: [`pkg/controller/jobframework/defaults.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/defaults.go)
[^pkg-controller-jobframework-reconciler.go]: [`pkg/controller/jobframework/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/reconciler.go)
[^pkg-cache-queue-manager.go]: [`pkg/cache/queue/manager.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/manager.go)
[^pkg-cache-scheduler-snapshot.go]: [`pkg/cache/scheduler/snapshot.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/snapshot.go)
[^pkg-scheduler-scheduler.go]: [`pkg/scheduler/scheduler.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/scheduler.go)
[^pkg-podset-podset.go]: [`pkg/podset/podset.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/podset/podset.go#L80)
[^pkg-controller-admissionchecks-provisioning-controller.go]: [`pkg/controller/admissionchecks/provisioning/controller.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go#L1066)
