---
okf_version: "0.3"
title: Kueue LLM Wiki
description: "Knowledge about Kueue, the Kubernetes job queueing system (concepts, features, integrations, internals, testing, security and reviewer practice), made from its GitHub issues, pull requests, source code and CVE data; use it to answer questions about how Kueue works and why."
license: Apache-2.0
---

# Kueue Wiki — Index

## Start here

* [Glossary](glossary.md) - Short definitions of Kueue terms, with links to the pages that explain them.
* [Kueue overview](kueue-overview.md) - What Kueue is, who uses it, and the class of problems it solves.
* [Architecture](architecture.md) - Controllers, scheduler, webhooks, manager, and how they fit together.
* [Feature gates](feature-gates.md) - Feature gate lifecycle and how features graduate from alpha → beta → GA; 2026-11 batch of graduations, removals (incl. `TASReplaceNodeDueToNotReadyOverFixedTime`) and new gates.
* [API versions: v1beta1 → v1beta2](api-versions.md) - **[Action required in v0.20]** `v1beta1` is no longer served (and is deleted entirely on main); migrating stored objects and `storedVersions` to `v1beta2`, the migration script.

## Core API objects

* [ClusterQueue](cluster-queue.md) - Cluster-scoped quota pool; flavors, resource groups, cohort membership, preemption policy.
* [LocalQueue](local-queue.md) - Namespace-scoped handle that binds Workloads to a ClusterQueue.
* [Cohort](cohort.md) - Group of ClusterQueues that can borrow/lend unused quota; supports hierarchy; pending Workloads are requeued when a borrowing member leaves; child-Cohort deletion requeues the former parent.
* [ResourceFlavor](resource-flavor.md) - Label/toleration descriptor that differentiates otherwise-equivalent resources (GPU models, spot vs on-demand); webhook rejects toleration values the apiserver rejects for Pods.
* [Workload](workload.md) - Kueue's internal representation of a gated job; the unit that gets admitted, preempted, and counted against quota.
* [Workload lifecycle](workload-lifecycle.md) - The states of a Workload (pending, quota reserved, admitted, finished, evicted, requeued, deactivated), the conditions that mark them, the component that writes each condition, and what the Workload reconciler does on each event.
* [Workload effective resources (LimitRange, RuntimeClass, pod-level requests)](workload-resource-adjustment.md) - How a Workload's effective (quota-counted) requests are recomputed from LimitRange defaults, and the raw-vs-adjusted gotchas.

## Admission and scheduling

* [Admission](admission.md) - The admission flow: QuotaReservation, AdmissionChecks, and `.spec.suspend` toggling.
* [AdmissionCheck](admission-check.md) - Pluggable gates after quota reservation (ProvisioningRequest, MultiKueue dispatch, custom checks); `DeactivationTarget` message truncation; rune-aware (valid UTF-8) condition/event truncation.
* [ProvisioningRequest](provisioning-request.md) - Canonical capacity-gating check; `IdenticalWorkloadSchedulingRequirements` merge now compares limits-derived requests; creates a Cluster Autoscaler `ProvisioningRequest` per Workload and passes once nodes are provisioned; PodTemplate default-aware comparison and cache-safe ownership transfer; existing request is replaced (Pending) or deleted (Ready) when its parameters diverge from config plus `provreq.kueue.x-k8s.io/` annotation overrides. Merge policy also compares RuntimeClass overhead and sidecars; unbacked `volumeDevices` dropped; CapacityBuffer shares PodTemplate sanitising.
* [Queueing strategy](queueing-strategy.md) - StrictFIFO vs BestEffortFIFO and priority-within-queue behavior.
* [Preemption](preemption.md) - Within-ClusterQueue, reclaim-within-cohort, and preemption-while-borrowing; a target deleted mid-eviction counts as preempted; cached candidates merged with a heap.
* [Fair sharing](fair-sharing.md) - DRF-style sharing of unused quota across a cohort; preemption strategies, final-target verification, partial-borrowing loop fix, weighted-share edge cases, equal-share Cohort tie-break.
* [Admission Fair Sharing](admission-fair-sharing.md) - **[Beta]** Admission-time ordering by historical usage; fairness without preemption; per-ClusterQueue candidate sorting fix; usage sampling continues while the ClusterQueue is inactive; sampling continues while a LocalQueue is held; a pending entry penalty no longer bypasses the sampling interval.
* [Borrowing and lending](borrowing-and-lending.md) - Borrowing limits, lending limits, and how cohorts redistribute idle capacity.
* [Workload priority](workload-priority.md) - PriorityClass vs WorkloadPriorityClass, priority-sorting within cohort; `JobsWatchWorkloadPriorityClasses` reconciles jobs when their class is created.
* [Preemption Cost (Priority Boost)](preemption-cost.md) - **[Alpha]** External controllers dynamically boost the effective priority of a Workload through the `spec.priorityBoost` field (the annotation is ignored since PR #19177); `kueue-priority-booster` rejects negative `negativeBoost`.
* [WaitForPodsReady: timeouts, per-workload overrides, unscheduled timeout, max not-ready](wait-for-pods-ready.md) - WaitForPodsReady config, defaults, per-workload override, unscheduled timeout, succeeded pods counted as ready; `DisableWaitForPodsReady` deprecation (removal in 0.23); adding a queue-name re-validates the annotation against `maxTimeoutOnWorkload`.
* [Configurable preemptions (PreemptionConfig)](configurable-preemptions.md) - PreemptionConfig API, evaluator, candidate filters including `priorityClassSelector` and `timeConstraints`, eviction reasons, RBAC, `PreemptionLimit` controller/scheduler wiring and its fail-closed behaviour (Alpha, 0.20); deterministic blocking-limit message.
* [Dynamic Quota Orchestration (DQO, CapacityProvider)](dynamic-quota-orchestration.md) - DQO / CapacityProvider: externally orchestrated flavor quota, per-flavor resource limit, `ObservedGeneration` contract, requeue on external quota release (Alpha).
* [Unadmitted workloads observability (tiered QuotaReserved reasons)](unadmitted-workloads-observability.md) - Tiered QuotaReserved reasons and pending-workload gauges.
* [Gang scheduling](gang-scheduling.md) - All-or-nothing admission via WaitForPodsReady and scheduler ordering.
* [Elastic jobs](elastic-jobs.md) - Dynamic scale-up/scale-down of admitted jobs via WorkloadSlices.
* [Concurrent Admission](concurrent-admission.md) - **[Alpha]** Pursue multiple ResourceFlavors simultaneously via Variant Workloads; v0.21 fixes for queue moves and `RetainFirstAdmission` migration; stale reserved Variants replaced when a queued Parent changes.
* [Admission Gated By Annotation](admission-gated-by-annotation.md) - **[Beta]** Delay admission until an external controller clears a gate annotation.

## Advanced scheduling

* [Topology-Aware Scheduling (TAS)](topology-aware-scheduling.md) - Pack pods within a topology domain (rack/block/zone) to reduce cross-node latency; NotReady nodes are failed immediately without pod-termination mode, fixed-time gate removed; spreading groups are part of the scheduling hash. Elastic from-zero leader panic fixed; non-TAS Pod resource drop requeues; shallow PodSet template copy; bound Pods on recovered nodes, snapshot-stable reservation index (backported to 0.21/0.20), bound Pods indexed directly by Workload, elastic ungater fix. `TopologyPlacementFailed` when quota fits without preemption targets; reclaimable PodSets release topology; group-aware node replacement; CapacityBuffer delay; MultiKueue needs the manager Topology; known limits for Pods created with TAS off and zero-replica elastic jobs.
* [MultiKueue](multikueue.md) - Dispatch Workloads across multiple worker clusters from a manager cluster; resync on watch reconnect, local status reset on requeue, no nomination while evicting, `managedBy` defaulted for jobs created in a held LocalQueue, open churn/shared-Job gaps. Terminal RayJob status through replaced slices; deferred cleanup when a shared-worker cluster entry disconnects. `Active` condition updates when a ClusterProfile is deleted.
* [MultiKueue Orchestrated Preemption](multikueue-orchestrated-preemption.md) - **[Beta]** Serialize preemption across MultiKueue worker clusters to avoid unnecessary disruptions; a missing gate state means closed.
* [Dynamic Resource Allocation (DRA)](dra.md) - **[Beta; some sub-gates Alpha]** ConsumableCapacity Beta in v0.21; Quota management for DRA-based devices (docs corrections: constraints/config/adminAccess accepted, path separation) (GPUs via ResourceClaimTemplates or extended resources); CEL device check searches across requests, `firstAvailable` Beta in v0.21; device-feasibility preemption release, per-resource extended-resource decisions; recreated ResourceClaimTemplate requeues pending Workloads.
* [Resource Transformer](resource-transformer.md) - **[Stable]** Rewrite workload resource requests into quota units (MIG GPU slicing, budget credits).
* [Workload-Aware Scheduling (WAS) and the scheduling simulator](workload-aware-scheduling.md) - **[Alpha]** How Kueue uses the kube-scheduler code in `sigs.k8s.io/scheduler-library` to check node feasibility and to plan Pod placement and preemption, with the assignment planners and the simulator.

## Integrations

* [Integrations](integrations.md) - Overview of supported job APIs and what "integration" means.
* [Job Framework Interface](job-framework-interface.md) - **[Stable]** How to write a new Kueue integration; GenericJob interface and base reconciler.
* [Integration: batch/v1 Job](integration-batchjob.md) - `batch/v1` Job.
* [Integration: JobSet](integration-jobset.md) - JobSet (the recommended multi-template gang-scheduled primitive).
* [Integration: Kubeflow training jobs](integration-kubeflow.md) - PyTorchJob, TFJob, MPIJob, PaddleJob, JAXJob, XGBoostJob (Training Operator v1).
* [Integration: TrainJob](integration-trainjob.md) - **[Beta]** TrainJob (Kubernetes Training Operator v2); runtime lookup keeps error cause.
* [Integration: RayJob and RayCluster](integration-rayjob.md) - RayJob, RayCluster and RayService; `RayClusterHeadPodReady` head-based PodsReady.
* [Integration: LeaderWorkerSet (LWS)](integration-leaderworkerset.md) - LeaderWorkerSet (LWS), including the MultiKueue adapter and shared remote LWS cleanup. FailedCreateWorkload events.
* [Integration: AppWrapper](integration-appwrapper.md) - AppWrapper (Project CodeFlare).
* [Integration: Argo Workflows](integration-argo-workflow.md) - Kueue has no Argo Workflows integration code; with the `pod` integration on, Kueue gates and admits each Pod of a Workflow as a plain Pod.
* [Integration: plain Pods](integration-plain-pod.md) - The Pod integration gates single Pods with a scheduling gate at creation, makes one Workload for each Pod, and removes the gate when the Workload is admitted; pod groups have their own page.
* [Pod groups](pod-group.md) - How the Pod integration admits a set of Pods as one Workload: the group labels and annotations, the group Workload on the ComposableJob path, finalizers, failed-Pod replacement and excess-Pod removal.
* [Integration: StatefulSet](integration-statefulset.md) - **[Stable]** StatefulSet; uses pod scheduling gates instead of spec.suspend.
* [Integration: SparkApplication](integration-spark.md) - **[Alpha]** SparkApplication (Kubeflow Spark Operator v2); `RestorePodSetsInfo` compares tolerations by value. PodsReady counts running ready executor Pods.

## Operator tooling
* [Configuration API](configuration-api.md) - The Kueue Configuration API (config v1beta2): sections, defaults, validation and where the manager reads them.
* [Labels and annotations](labels-and-annotations.md) - The labels, annotations, finalizers, gates and condition types that Kueue owns, with their setters, readers and code constants.

* [kueuectl](kueuectl.md) - The `kubectl-kueue` CLI, including pass-through commands and their aliases (`cohort`, `topology`); `delete workload` confirmation order; `--for TYPE/NAME` format validation; mixed label/annotation Pod-group listing fix; `list workload` slice/`--for` fixes, empty-key tolerations rejected.
* [Visibility API](visibility-api.md) - Pending-workload visibility per ClusterQueue and LocalQueue.
* [Metrics](metrics.md) - Prometheus metrics surface; Cohort subtree gauges written under the cache read lock; custom metric labels, execution-time histograms, gauge-staleness fixes (relabeled terminating ClusterQueues), **[Alpha]** `MetricsAccessControl` for loopback scraping; TAS second-pass admission-check wait time.
* [Dashboard (KueueViz)](dashboard.md) - KueueViz web UI; per-user SubjectAccessReview authz on WebSockets, auth-mode validation, shutdown behaviour. Implicit Cohorts shown; `Upgrade: websocket` auth-bypass fix.
* [Webhooks](webhooks.md) - Validating and mutating admission webhooks.
* [Importer](importer.md) - The importer was a one-time CLI that created admitted Workloads for existing plain Pods; PR #21265 moved it from Kueue to kueue-addons.
* [LocalQueue Defaulting](local-queue-defaulting.md) - **[Stable]** Auto-assign a default LocalQueue to jobs that lack a queue-name label.
* [Managing Jobs Selectively](manage-jobs-selectively.md) - **[Stable]** `manageJobsWithoutQueueName` + `managedJobsNamespaceSelector` for per-namespace control.
* [Workload Garbage Collection](workload-garbage-collection.md) - **[Stable]** Auto-delete finished or deactivated Workload objects after a retention period.
* [Workload Maximum Execution Time](workload-max-execution-time.md) - **[Stable]** Enforce a maximum wall-clock execution time per workload.
* [Failure Recovery](failure-recovery.md) - **[Alpha]** Force-delete zombie pods stuck Terminating after node failure.
* [Experimental and developer tools](experimental-tools.md) - The tools in the Kueue repository outside the main binary: experimental controllers, developer tools in `hack/`, and the agent skills and AI-agent files, with the status and path of each.

## Lifecycle and performance

* [Release process](release-process.md) - Release cycle and timelines, branching, versioning, release table (v0.20.2 / v0.19.9 and earlier; v0.19.16, v0.20.9 and v0.21.0 rows; v0.21.2 and v0.20.11 rows), ChatOps release automation (commands run in comment order, result markers).
* [Performance and scale](performance-and-scale.md) - Scalability benchmarks and known bottlenecks.

## Developer workflow

* [Testing](testing.md) - Landing page: test pyramid, prerequisites, make targets, CI job map, focus strategies, flake debugging.
* [Integration tests](testing-integration.md) - `envtest`-based integration suites; main/baseline/extended/multikueue variants; writing and labeling tests.
* [E2E tests](testing-e2e.md) - Kind-based e2e; `E2E_MODE=dev` loop; full MultiKueue invocation; per-suite matrix.
* [Performance tests](testing-performance.md) - Scheduler perf benchmarks and TAS perf variant.
* [Debugging Guide](debugging-guide.md) - Diagnosing workloads stuck in pending (quota, flavors, admission checks, TAS, zombie pods), plus symptom→cause tables for scheduling, integrations, metrics, CLI and dashboard (incl. every v0.20.2 / v0.19.9 fix).
* [Scheduler Internals](scheduler-internals.md) - Startup wait for the initial cache sync, the 6-phase scheduling cycle, scheduling-hash inputs (incl. TAS spreading), FlavorAssigner modes and `FlavorScanState`, quota tiers, exact request arithmetic, fair-sharing iterator.
* [Cache Architecture](cache-architecture.md) - In-memory scheduler cache, initial-sync barrier, per-cycle snapshot, hierarchy manager, queue manager and per-LocalQueue pending counts.
* [Controller Manager Startup](controller-manager.md) - How the kueue-controller-manager binary starts, from flag parsing and configuration load to the manager, certificates, caches, indexers, controllers, webhooks, the scheduler, leader election and the health probes, in code order.
* [Build system](build-system.md) - The Kueue make targets for build, code generation, lint, verify, tests, images, Helm and release, with the hack/make fragments and the tool pins.
* [Deployment](deployment.md) - How to install Kueue: the kustomize overlays under config/, the Helm chart and its main values, the certificate options, and the optional components.

## Reviewers and code quality

* [Review Practices in Kueue](review-practices.md) - The review process of the Kueue project and the review rules that come back again and again in its public PR reviews, grouped by topic.
* [Code Quality in Kueue](code-quality.md) - Shared technical quality bar enforced across all reviewers: upgrade safety, tests, naming, API versioning, scope, performance, logging, release notes.
* [KEP index](kep-index.md) - A table of every Kueue Enhancement Proposal (KEP) folder in keps/, with the status and stage from kep.yaml and the wiki page that describes it.

## Code security

* [Security in Kueue](security.md) - Threat model for Kueue and how the 882-CVE corpus in `raw/cve/` (none a Kueue advisory) maps to its code surface.
* [Security Code Patterns (review checklist)](security-code-patterns.md) - Master checklist of patterns to flag in review, grouped by category and CWE.
* [Security — Denial of Service](security-denial-of-service.md) - DoS patterns: unbounded loops, missing timeouts, nil-pointer crashes, invalid-spec wedges.
* [Security — Authentication, Authorization, RBAC, and Privilege Escalation](security-authn-authz.md) - Authentication bypass, RBAC misconfiguration, privilege escalation, MultiKueue credential boundary, opt-in NetworkPolicies.
* [Security — Information Disclosure](security-information-disclosure.md) - Log hygiene, metrics label cardinality, visibility-api scoping, credential handling.
* [Security — Injection, Input Validation, Path Traversal, and Code Execution](security-injection-and-input-validation.md) - Injection, input validation, path traversal, code execution, dashboard XSS/CSRF.
* [Security — Supply Chain](security-supply-chain.md) - Image pinning, signature verification, `go.mod` and CI-workflow hygiene.
* [Security — Best Practices Checklist for Kueue](security-best-practices.md) - Actionable Kueue-specific checklist for contributors and reviewers.
