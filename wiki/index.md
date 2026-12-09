# Kueue Wiki — Index

**Summary**: Table of contents for the Kueue knowledge base. Each entry is one link and a one-line blurb.

**Sources**: `raw/github/kubernetes-sigs__kueue/` (scraped issues and PRs from `kubernetes-sigs/kueue`, through 2026-12-01), `raw/kueue/` (source snapshot, kueue@966f00d21) and `raw/cve/` (Kubernetes-ecosystem CVE corpus, 882 entries).

**Last updated**: 2026-12-09

---

## Start here

- [[kueue-overview]] — What Kueue is, who uses it, and the class of problems it solves.
- [[architecture]] — Controllers, scheduler, webhooks, manager, and how they fit together.
- [[feature-gates]] — Feature gate lifecycle and how features graduate from alpha → beta → GA; 2026-11 batch of graduations, removals (incl. `TASReplaceNodeDueToNotReadyOverFixedTime`) and new gates.
- [[api-versions]] — **[Action required in v0.20]** `v1beta1` is no longer served (and is deleted entirely on main); migrating stored objects and `storedVersions` to `v1beta2`, the migration script.

## Core API objects

- [[cluster-queue]] — Cluster-scoped quota pool; flavors, resource groups, cohort membership, preemption policy.
- [[local-queue]] — Namespace-scoped handle that binds Workloads to a ClusterQueue.
- [[cohort]] — Group of ClusterQueues that can borrow/lend unused quota; supports hierarchy; pending Workloads are requeued when a borrowing member leaves; child-Cohort deletion requeues the former parent.
- [[resource-flavor]] — Label/toleration descriptor that differentiates otherwise-equivalent resources (GPU models, spot vs on-demand); webhook rejects toleration values the apiserver rejects for Pods.
- [[workload]] — Kueue's internal representation of a gated job; the unit that gets admitted, preempted, and counted against quota.
- [[workload-resource-adjustment]] — How a Workload's effective (quota-counted) requests are recomputed from LimitRange defaults, and the raw-vs-adjusted gotchas.

## Admission and scheduling

- [[admission]] — The admission flow: QuotaReservation, AdmissionChecks, and `.spec.suspend` toggling.
- [[admission-check]] — Pluggable gates after quota reservation (ProvisioningRequest, MultiKueue dispatch, custom checks); `DeactivationTarget` message truncation; rune-aware (valid UTF-8) condition/event truncation.
- [[provisioning-request]] — Canonical capacity-gating check; `IdenticalWorkloadSchedulingRequirements` merge now compares limits-derived requests; creates a Cluster Autoscaler `ProvisioningRequest` per Workload and passes once nodes are provisioned; PodTemplate default-aware comparison and cache-safe ownership transfer; existing request is replaced (Pending) or deleted (Ready) when its parameters diverge from config plus `provreq.kueue.x-k8s.io/` annotation overrides. Merge policy also compares RuntimeClass overhead and sidecars; unbacked `volumeDevices` dropped; CapacityBuffer shares PodTemplate sanitising.
- [[queueing-strategy]] — StrictFIFO vs BestEffortFIFO and priority-within-queue behavior.
- [[preemption]] — Within-ClusterQueue, reclaim-within-cohort, and preemption-while-borrowing; a target deleted mid-eviction counts as preempted; cached candidates merged with a heap.
- [[fair-sharing]] — DRF-style sharing of unused quota across a cohort; preemption strategies, final-target verification, partial-borrowing loop fix, weighted-share edge cases, equal-share Cohort tie-break.
- [[admission-fair-sharing]] — **[Beta]** Admission-time ordering by historical usage; fairness without preemption; per-ClusterQueue candidate sorting fix; usage sampling continues while the ClusterQueue is inactive; sampling continues while a LocalQueue is held; a pending entry penalty no longer bypasses the sampling interval.
- [[borrowing-and-lending]] — Borrowing limits, lending limits, and how cohorts redistribute idle capacity.
- [[workload-priority]] — PriorityClass vs WorkloadPriorityClass, priority-sorting within cohort; `JobsWatchWorkloadPriorityClasses` reconciles jobs when their class is created.
- [[preemption-cost]] — **[Alpha]** External controllers dynamically boost a workload's effective priority via annotation; `kueue-priority-booster` rejects negative `negativeBoost`.
- [[wait-for-pods-ready]] — WaitForPodsReady config, defaults, per-workload override, unscheduled timeout, succeeded pods counted as ready; `DisableWaitForPodsReady` deprecation (removal in 0.23); adding a queue-name re-validates the annotation against `maxTimeoutOnWorkload`.
- [[configurable-preemptions]] — PreemptionConfig API, evaluator, candidate filters including `priorityClassSelector` and `timeConstraints`, eviction reasons, RBAC, `PreemptionLimit` controller/scheduler wiring and its fail-closed behaviour (Alpha, 0.20); deterministic blocking-limit message.
- [[dynamic-quota-orchestration]] — DQO / CapacityProvider: externally orchestrated flavor quota, per-flavor resource limit, `ObservedGeneration` contract, requeue on external quota release (Alpha).
- [[unadmitted-workloads-observability]] — Tiered QuotaReserved reasons and pending-workload gauges.
- [[gang-scheduling]] — All-or-nothing admission via WaitForPodsReady and scheduler ordering.
- [[elastic-jobs]] — Dynamic scale-up/scale-down of admitted jobs via WorkloadSlices.
- [[concurrent-admission]] — **[Alpha]** Pursue multiple ResourceFlavors simultaneously via Variant Workloads; v0.21 fixes for queue moves and `RetainFirstAdmission` migration; stale reserved Variants replaced when a queued Parent changes.
- [[admission-gated-by-annotation]] — **[Beta]** Delay admission until an external controller clears a gate annotation.

## Advanced scheduling

- [[topology-aware-scheduling]] — Pack pods within a topology domain (rack/block/zone) to reduce cross-node latency; NotReady nodes are failed immediately without pod-termination mode, fixed-time gate removed; spreading groups are part of the scheduling hash. Elastic from-zero leader panic fixed; non-TAS Pod resource drop requeues; shallow PodSet template copy; bound Pods on recovered nodes, snapshot-stable reservation index (backported to 0.21/0.20), bound Pods indexed directly by Workload, elastic ungater fix.
- [[multikueue]] — Dispatch Workloads across multiple worker clusters from a manager cluster; resync on watch reconnect, local status reset on requeue, no nomination while evicting, `managedBy` defaulted for jobs created in a held LocalQueue, open churn/shared-Job gaps. Terminal RayJob status through replaced slices; deferred cleanup when a shared-worker cluster entry disconnects. `Active` condition updates when a ClusterProfile is deleted.
- [[multikueue-orchestrated-preemption]] — **[Beta]** Serialize preemption across MultiKueue worker clusters to avoid unnecessary disruptions; a missing gate state means closed.
- [[dra]] — **[Beta]** Quota management for DRA-based devices (docs corrections: constraints/config/adminAccess accepted, path separation) (GPUs via ResourceClaimTemplates or extended resources); CEL device check searches across requests, `firstAvailable` Beta in v0.21; device-feasibility preemption release, per-resource extended-resource decisions; recreated ResourceClaimTemplate requeues pending Workloads.
- [[resource-transformer]] — **[Stable]** Rewrite workload resource requests into quota units (MIG GPU slicing, budget credits).

## Integrations

- [[integrations]] — Overview of supported job APIs and what "integration" means.
- [[job-framework-interface]] — **[Stable]** How to write a new Kueue integration; GenericJob interface and base reconciler.
- [[integration-batchjob]] — `batch/v1` Job.
- [[integration-jobset]] — JobSet (the recommended multi-template gang-scheduled primitive).
- [[integration-kubeflow]] — PyTorchJob, TFJob, MPIJob, PaddleJob, JAXJob, XGBoostJob (Training Operator v1).
- [[integration-trainjob]] — **[Alpha]** TrainJob (Kubernetes Training Operator v2); runtime lookup keeps error cause.
- [[integration-rayjob]] — RayJob, RayCluster and RayService; `RayClusterHeadPodReady` head-based PodsReady.
- [[integration-leaderworkerset]] — LeaderWorkerSet (LWS), including the MultiKueue adapter and shared remote LWS cleanup. FailedCreateWorkload events.
- [[integration-appwrapper]] — AppWrapper (Project CodeFlare).
- [[integration-argo-workflow]] — Argo Workflows.
- [[integration-plain-pod]] — Plain Pods and PodGroups; a controller-owned same-named Workload is never finalized by a pod group, annotation or not.
- [[integration-statefulset]] — **[Stable]** StatefulSet; uses pod scheduling gates instead of spec.suspend.
- [[integration-spark]] — **[Alpha]** SparkApplication (Kubeflow Spark Operator v2); `RestorePodSetsInfo` compares tolerations by value. PodsReady counts running ready executor Pods.

## Operator tooling

- [[kueuectl]] — The `kubectl-kueue` CLI, including pass-through commands and their aliases (`cohort`, `topology`); `delete workload` confirmation order; `--for TYPE/NAME` format validation; mixed label/annotation Pod-group listing fix; `list workload` slice/`--for` fixes, empty-key tolerations rejected.
- [[visibility-api]] — Pending-workload visibility per ClusterQueue and LocalQueue.
- [[metrics]] — Prometheus metrics surface; Cohort subtree gauges written under the cache read lock; custom metric labels, execution-time histograms, gauge-staleness fixes (relabeled terminating ClusterQueues), **[Alpha]** `MetricsAccessControl` for loopback scraping; TAS second-pass admission-check wait time.
- [[dashboard]] — KueueViz web UI; per-user SubjectAccessReview authz on WebSockets, auth-mode validation, shutdown behaviour. Implicit Cohorts shown; `Upgrade: websocket` auth-bypass fix.
- [[webhooks]] — Validating and mutating admission webhooks.
- [[importer]] — The `kueue-importer` tool for onboarding existing workloads; in-cluster `pods/finalizers` RBAC and conflict revalidation; per-namespace `End pods list` logging; `errPodReplaced`.
- [[local-queue-defaulting]] — **[Stable]** Auto-assign a default LocalQueue to jobs that lack a queue-name label.
- [[manage-jobs-selectively]] — **[Stable]** `manageJobsWithoutQueueName` + `managedJobsNamespaceSelector` for per-namespace control.
- [[workload-garbage-collection]] — **[Stable]** Auto-delete finished or deactivated Workload objects after a retention period.
- [[workload-max-execution-time]] — **[Stable]** Enforce a maximum wall-clock execution time per workload.
- [[failure-recovery]] — **[Alpha]** Force-delete zombie pods stuck Terminating after node failure.

## Lifecycle and performance

- [[release-process]] — Release cycle and timelines, branching, versioning, release table (v0.20.2 / v0.19.9 and earlier; v0.19.16, v0.20.9 and v0.21.0 rows), ChatOps release automation.
- [[performance-and-scale]] — Scalability benchmarks and known bottlenecks.

## Developer workflow

- [[testing]] — Landing page: test pyramid, prerequisites, make targets, CI job map, focus strategies, flake debugging.
- [[testing-integration]] — `envtest`-based integration suites; main/baseline/extended/multikueue variants; writing and labeling tests.
- [[testing-e2e]] — Kind-based e2e; `E2E_MODE=dev` loop; full MultiKueue invocation; per-suite matrix.
- [[testing-performance]] — Scheduler perf benchmarks and TAS perf variant.
- [[debugging-guide]] — Diagnosing workloads stuck in pending (quota, flavors, admission checks, TAS, zombie pods), plus symptom→cause tables for scheduling, integrations, metrics, CLI and dashboard (incl. every v0.20.2 / v0.19.9 fix).
- [[scheduler-internals]] — Startup wait for the initial cache sync, the 6-phase scheduling cycle, scheduling-hash inputs (incl. TAS spreading), FlavorAssigner modes and `FlavorScanState`, quota tiers, exact request arithmetic, fair-sharing iterator.
- [[cache-architecture]] — In-memory scheduler cache, initial-sync barrier, per-cycle snapshot, hierarchy manager, queue manager and per-LocalQueue pending counts.

## Reviewers and code quality

- [[reviewers]] — OWNERS structure, Prow approval workflow, and how the active reviewers divide responsibility.
- [[code-quality]] — Shared technical quality bar enforced across all reviewers: upgrade safety, tests, naming, API versioning, scope, performance, logging, release notes.
- [[reviewer-mimowo]] — @mimowo: naming, tests, upgrade-safety, log levels; the project's hard blocker on correctness.
- [[reviewer-tenzen-y]] — @tenzen-y: release management, cherry-picks, TAS annotation semantics, release-note accuracy.
- [[reviewer-gabesaba]] — @gabesaba: scheduler invariants, preemption correctness, performance, MultiKueue edge cases.
- [[reviewer-mbobrovskyi]] — @mbobrovskyi: test infrastructure, dependency bumps, code consolidation, SSA migration.
- [[reviewer-pbundyra]] — @PBundyra: API design, Kubernetes versioning rules, Concurrent Admission KEP, fair sharing.

## Code security

- [[security]] — Threat model for Kueue and how the 882-CVE corpus in `raw/cve/` (none a Kueue advisory) maps to its code surface.
- [[security-code-patterns]] — Master checklist of patterns to flag in review, grouped by category and CWE.
- [[security-denial-of-service]] — DoS patterns: unbounded loops, missing timeouts, nil-pointer crashes, invalid-spec wedges.
- [[security-authn-authz]] — Authentication bypass, RBAC misconfiguration, privilege escalation, MultiKueue credential boundary, opt-in NetworkPolicies.
- [[security-information-disclosure]] — Log hygiene, metrics label cardinality, visibility-api scoping, credential handling.
- [[security-injection-and-input-validation]] — Injection, input validation, path traversal, code execution, dashboard XSS/CSRF.
- [[security-supply-chain]] — Image pinning, signature verification, `go.mod` and CI-workflow hygiene.
- [[security-best-practices]] — Actionable Kueue-specific checklist for contributors and reviewers.
