# Wiki Update Log

Entries are grouped by date, with the newest date first.

## 2027-01-02

### Audit of kueue-overview.md against kueue@6fb14d21a: about 90 claims checked, 12 fixed.

- [kueue-overview](kueue-overview.md): `JobReconciler.handleJobWithNoWorkload` creates the Workload. The page named `ensureOneWorkload`, which only finds, updates or deletes Workloads. LeaderWorkerSet, StatefulSet and DisaggregatedSet have their own reconcilers.
- [kueue-overview](kueue-overview.md): Kueue limits the nodes of a Pod with flavor labels and TAS domains. The page said that Kueue makes no placement decisions.
- [kueue-overview](kueue-overview.md): Pod-based integrations use a scheduling gate. The page said that the webhook suspends each job.
- [kueue-overview](kueue-overview.md): The default LocalQueue label also needs a managed namespace and a job without a managed owner.
- [kueue-overview](kueue-overview.md): `Admitted=True` also waits for a pending TAS topology assignment.
- [kueue-overview](kueue-overview.md): A LeaderWorkerSet has one Workload for each replica. The page said one Workload for each job.
- [kueue-overview](kueue-overview.md): SparkApplication, DisaggregatedSet and CapacityBuffer need Alpha feature gates.
- [kueue-overview](kueue-overview.md): Added the missing reconcilers in `pkg/controller/core`.
- [kueue-overview](kueue-overview.md): Only the objects in the table are all `v1beta2`. The page said all Kueue objects.
- [kueue-overview](kueue-overview.md): Issue #10438 is a flaky test and PR #3071 was closed without a merge. Issues #13243 and #2941 replace them as examples.
- [kueue-overview](kueue-overview.md): The "Production readiness" section of the README is not collapsible.
- [kueue-overview](kueue-overview.md): PR #17718 kept 110 earlier links. The number 146 is the total after the PR. The code links moved to kueue@6fb14d21a. Set `x-code-commit`.

### Audit of failure-recovery.md against kueue@6fb14d21a: about 60 claims checked, 7 fixed.

- [failure-recovery](failure-recovery.md): The merged code of PR #9651 accepted a terminated Pod only if it already had the `KueueFailureRecovery` condition. The page said that it accepted all `Failed` Pods. PR #10853 removed the phase check.
- [failure-recovery](failure-recovery.md): The eviction of a running Workload that loses a Pod uses `recoveryTimeout`. The page cited the KEP, which does not describe this, and named the restart policy.
- [failure-recovery](failure-recovery.md): A pod group with stuck Pods releases its quota after the deadline only if its Workload is evicted.
- [failure-recovery](failure-recovery.md): The Node watch also enqueues Pods on a create event for a node that already has the `unreachable` taint.
- [failure-recovery](failure-recovery.md): Only the leader acts when leader election is on. Without leader election, `core.WithLeadingManager` does not wrap the controller.
- [failure-recovery](failure-recovery.md): The text about the old annotation `safe-to-forcefully-terminate` now says that PR #9651 renamed it.
- [failure-recovery](failure-recovery.md): The link about the Pod deletion deadline now goes to `pod-group.md`. Set `x-code-commit`.

### Audit of integration-batchjob.md against kueue@6fb14d21a: about 75 claims checked, 8 fixed.

- [integration-batchjob](integration-batchjob.md): The `batch/v1` Job webhook checks `max-exec-time-seconds` on each update, also when the value did not change. The page said that Jobs with an older invalid value stay updatable.
- [integration-batchjob](integration-batchjob.md): The StatefulSet and LeaderWorkerSet webhooks do not check `max-exec-time-seconds`. The page said "every job integration".
- [integration-batchjob](integration-batchjob.md): The reset of the copied `active` count waits for unreadable worker clusters only while the Workload holds quota.
- [integration-batchjob](integration-batchjob.md): The default for `spec.managedBy` also needs a MultiKueue AdmissionCheck on the ClusterQueue.
- [integration-batchjob](integration-batchjob.md): A `parallelism` change through WorkloadSlices also needs the `elastic-job` annotation.
- [integration-batchjob](integration-batchjob.md): Added `JobWithPartialPreemption` to the list of interfaces.
- [integration-batchjob](integration-batchjob.md): The description now says that a Job always has one PodSet.
- [integration-batchjob](integration-batchjob.md): Corrected the link for the TTL code. The code map links moved to kueue@6fb14d21a. Set `x-code-commit`.

### Audit of workload-priority.md against kueue@6fb14d21a: about 80 claims checked, 10 fixed.

- [workload-priority](workload-priority.md): A `priority-class` label change on a StatefulSet now updates the existing Workload, and a missing class emits the event (PR #13846, fixes issue #13827). The old behaviour is now history.
- [workload-priority](workload-priority.md): PR #14699 was closed without a merge. Issue #14698 is now a known limitation: a direct edit of `spec.priority` does not last.
- [workload-priority](workload-priority.md): The effective priority is also part of the scheduling equivalence hash. The page named three places only.
- [workload-priority](workload-priority.md): While quota is reserved, the name in `priorityClassRef` can still change from one WorkloadPriorityClass to another.
- [workload-priority](workload-priority.md): The WorkloadPriorityClass controller skips MultiKueue remote Workloads. The behaviour before PR #14963 is now history.
- [workload-priority](workload-priority.md): The function is `workload.IsFinished`, not `workloadfinish.IsFinished`. Removed the claim that the priority path is the only writer without this check.
- [workload-priority](workload-priority.md): The job webhook also rejects the removal of the priority label.
- [workload-priority](workload-priority.md): The DisaggregatedSet mutating webhook also runs on update.
- [workload-priority](workload-priority.md): A user can add a class to a running Deployment (PR #18287). The section about defaulting on updates said the opposite.
- [workload-priority](workload-priority.md): The sweep section is above the defaulting section, not below it. Set `x-code-commit`.

## 2027-01-01

### Audit of dashboard.md against kueue@7baadf04d: about 130 claims checked, 12 fixed.

- [dashboard](dashboard.md): Issue #10105 was closed as not planned. KueueViz has no MultiKueue code. The page said that the issue "opened the path".
- [dashboard](dashboard.md): `/api/:resourceType/:name` returns only YAML, in a JSON response, and needs `output=yaml`. The page said "YAML or JSON".
- [dashboard](dashboard.md): The frontend, not the backend, closed the WebSocket without a status (PR #14788).
- [dashboard](dashboard.md): By default the browser connects to the host of the backend Ingress, not directly to the backend Service.
- [dashboard](dashboard.md): Per-user authorization also exists on release-0.21.
- [dashboard](dashboard.md): The secondary `watch` checks (PR #17207) shipped in v0.21.0 and v0.20.4.
- [dashboard](dashboard.md): The owner-reference fix (PR #17536) shipped in v0.20.4 and v0.19.11.
- [dashboard](dashboard.md): The dashboard row key fix (PR #17493) shipped in v0.21.0.
- [dashboard](dashboard.md): The LocalQueue rows of the ClusterQueue detail page do not use `workloadKey`.
- [dashboard](dashboard.md): The Helm schema checks `kueueViz.backend.auth.mode` only when `enableKueueViz` is `true`.
- [dashboard](dashboard.md): The Pod index rule of PR #16696 is now history. Pods without `controller-uid` are indexed when they have a Workload name.
- [dashboard](dashboard.md): Not every frontend source file has a test. Set `x-code-commit`.

### Audit of integration-statefulset.md against kueue@7baadf04d: about 70 claims checked, 2 fixed.

- [integration-statefulset](integration-statefulset.md): A change of the `priority-class` label now updates the existing Workload (PR #13846, fixes issue #13827). The old behaviour is now history.
- [integration-statefulset](integration-statefulset.md): Corrected the `ValidateUpdate` link. The code map links moved to kueue@7baadf04d. Set `x-code-commit`.

### Audit of pod-group.md against kueue@7baadf04d: about 120 claims checked, 11 fixed.

- [pod-group](pod-group.md): PR #14728 was closed without a merge. PR #21594 replaces it. The known limitation of issue #14533 stays.
- [pod-group](pod-group.md): With `FinalizeTerminatingPodGroups`, the representative Pod is the first Pod that is not terminating, not the first item of the list.
- [pod-group](pod-group.md): `sortInactivePods` puts older Pods before newer Pods. The code comment says the opposite.
- [pod-group](pod-group.md): Any Workload with the group name blocks the finalization of an all-terminating group. `PodIntegrationValidateGroupOwner` has no effect on this.
- [pod-group](pod-group.md): The role-request check uses the `overhead` of the PodSet template before the RuntimeClass overhead (PR #17588).
- [pod-group](pod-group.md): `DeleteRemoteObject` deletes the remote Pod of each local Pod of the group. It does not list the remote Pods.
- [pod-group](pod-group.md): DisaggregatedSet also sets the group metadata and creates a prebuilt group Workload. A user can also set `role-hash`.
- [pod-group](pod-group.md): `FinalizeTerminatingPodGroups` is Alpha and off on release-0.18 too (PR #15666).
- [pod-group](pod-group.md): The mixed-group fix (#17501, #17505) shipped in v0.20.3 and v0.19.10.
- [pod-group](pod-group.md): `DeclareWorkloadFailureOnUnretriablePodGroups` shipped in v0.20.5 and v0.19.12, off by default.
- [pod-group](pod-group.md): Corrected the text of the link to the role-hash forgery section. Set `x-code-commit`.

### Audit of workload.md against kueue@7baadf04d: 140 claims checked, 13 fixed.

- [workload](workload.md): The quota release does not clear `status.reclaimablePods`. A later reconcile writes the current counts. This fixes the errata report `2026-12-26-workload-reclaimable-pods-survive-release`.
- [workload](workload.md): `SetQuotaReservation` now clears `status.resourceRequests` (PR #21458). The limitation of issue #21431 is now history.
- [workload](workload.md): `status.admission` fields can change in two cases: the TAS fields, and the partial-preemption fields.
- [workload](workload.md): `podSets` with a quota reservation: added the `minCount` exception. The webhook does not check that a Workload is elastic when `count` goes down.
- [workload](workload.md): The scheduler checks `preemptionGates` only with `MultiKueueOrchestratedPreemption` or `ConcurrentAdmission`.
- [workload](workload.md): `UnrecordableResourceUsage` also shipped in v0.20.4 and v0.19.11. With `UnadmittedWorkloadsObservability` off, the reason is `Pending`.
- [workload](workload.md): The `PreemptionGated` reason on `QuotaReserved` also needs `UnadmittedWorkloadsObservability`.
- [workload](workload.md): Priority is not derived only once. The job reconciler resolves the class again when the label changes.
- [workload](workload.md): The `requeuingStrategy` backoff applies to `PodsReadyTimeout`, not to preemption.
- [workload](workload.md): Kueue ignores an invalid `wait-for-pods-ready` annotation and records a Warning event (PR #19938).
- [workload](workload.md): `FlavorScanState` stays across Workload updates only with `FlavorFungibilityPreserveScanProgress`.
- [workload](workload.md): `GenerateWorkloadNamePrefix` was removed (PR #21587). Names with an extra part have a 10-character hash (PR #21176).
- [workload](workload.md): The quota release of ownerless Workloads also shipped in v0.20.8 and v0.19.15. Set `x-code-commit`.

## 2026-12-25

### Audit of deployment.md against kueue@48134195f: 62 claims checked, 1 fixed.

- [deployment](deployment.md): PR #19898 is merged. The `integrationWebhooks.objectSelector` row now cites PR #19898 for main and the chart template at kueue@48134195f. PR #21301 is the release-0.21 backport. The intro no longer says that all links are at `0d9e89905`. Set `x-code-commit`.

### Audit of unadmitted-workloads-observability.md against kueue@48134195f: 34 claims checked, 1 fixed.

- [unadmitted-workloads-observability](unadmitted-workloads-observability.md): "The hybrid `NoReservationUnsatisfiedChecks` is not used" is true only when the gate is on. When the gate is off, `SyncAdmittedCondition` still sets `NoReservationUnsatisfiedChecks` and `UnsatisfiedChecks`.
- [unadmitted-workloads-observability](unadmitted-workloads-observability.md): PR #20416 is merged. The text about `TopologyPlacementFailed` was already correct. The `BlockedPreemptionReason` link moved to kueue@48134195f (L452). Set `x-code-commit`.

### Audit of integration-leaderworkerset.md against kueue@48134195f: 58 claims checked, 4 fixed.

- [integration-leaderworkerset](integration-leaderworkerset.md): Issue #10178 is closed as "not planned" (2026-12-16). On main, the webhook still rejects a `nodeSelector` change on a managed LWS, because `nodeSelector` is part of `SpecShape`.
- [integration-leaderworkerset](integration-leaderworkerset.md): The queue-name quota-reservation fix (#17307, #17310) shipped in v0.20.3 and v0.19.10. The text said that no release had it.
- [integration-leaderworkerset](integration-leaderworkerset.md): The shared remote LWS fix (#17644, #17647) shipped in v0.20.4 and v0.19.11. The text said that v0.20.3 and v0.19.10 did not have it, with no later release.
- [integration-leaderworkerset](integration-leaderworkerset.md): Code links moved to kueue@48134195f. The `setDefault` (L642), `syncTolerations` (L539) and `go.mod` (L50) anchors changed. Set `x-code-commit`.

### Audit of feature-gates.md against kueue@48134195f: 40 claims checked, 2 fixed.

- [feature-gates](feature-gates.md): `ElasticJobsViaWorkloadSlicesWithPartialReplicaScaleUp`: the RayCluster worker `minCount` does not need `minReplicas`. It is the effective worker count. A `batch/v1` Job gets its Pod count, and a new slice copies the `minCount` of the latest active slice. This fixes the errata report `2026-12-24-feature-gates-partial-scale-up-mincount`.
- [feature-gates](feature-gates.md): SparkApplication partial scale-up: the first slice is all or nothing on main (PR #19250). "At least `minExecutors` on the first admission" is now history of PR #18064.
- [feature-gates](feature-gates.md): The stage table (146 gates) and the dependency table (39 gates) match `kube_features.go`. `kube_features.go` did not change after kueue@8b7997538. Set `x-code-commit`.

### Audit of concurrent-admission.md against kueue@48134195f: 62 claims checked, 2 fixed.

- [concurrent-admission](concurrent-admission.md): "Only one Variant per Parent may be admitted" is now the KEP intent. The code keeps it only without AdmissionChecks. The scheduler examines only `Admitted` siblings (`findAdmittedSiblingMatching`), and `syncAdmittedCondition` does not examine siblings. Thus two Variants with checks can be `Admitted`. This fixes the errata report `2026-12-24-concurrent-admission-one-admitted-variant`.
- [concurrent-admission](concurrent-admission.md): Story 2: with `TryPreferredFlavors`, the controller deactivates only less preferred Variants. A more preferred Variant keeps its checks and can also be admitted.
- [concurrent-admission](concurrent-admission.md): Set `x-code-commit`.

### Audit of admission-check.md against kueue@48134195f: 64 claims checked, 1 fixed.

- [admission-check](admission-check.md): `Retry`: the eviction write sets all checks to `Pending` (`ResetChecksOnEviction`). The quota release comes after it, not before it. `reconcileBackoff` resets a `Retry` again if a check sets it after the eviction. This fixes the errata report `2026-12-25-admission-check-retry-reset-order`.
- [admission-check](admission-check.md): PR #20829 is merged. The page already gave its behaviour (`PodUsesResources` matches non-zero `ResourceUsage`). The citation now points to the code at kueue@48134195f.
- [admission-check](admission-check.md): Set `x-code-commit`.

## 2026-12-24

### Audit of testing.md against kueue@e79c27d20: 85 claims checked, 5 fixed.

- [testing](testing.md): The top-level `Makefile` includes one experimental fragment (`kueue-priority-booster.mk`), not two. PR #21370 removed `kueue-populator.mk`.
- [testing](testing.md): The writing-tests guide now allows `ginkgo.DescribeTable` for webhook and CRD validation tests. Fixed two sentences that said "unit tests only".
- [testing](testing.md): The `ruleguard` rule file has five rules besides `asyncAssertionFunc`, not two. Listed `discardedContext`, `errorMatcherWithMessage` and `flatTableCases` too.
- [testing](testing.md): Flat case structs: issue #20776 is closed. Since PR #21402, `make ci-lint` (`flatTableCases`) reports nested `args`, `fields`, `want`, `req` and `resp` structs.
- [testing](testing.md): Set `x-code-commit`.

### Audit of job-framework-interface.md against kueue@e79c27d20: 72 claims checked, 0 fixed.

- [job-framework-interface](job-framework-interface.md): No text changes. PR #21089 (`UnretryableError(format, args...)`, `errors.As`) and PR #21186 (`Pod.Run` wraps an `Invalid` patch error in `podset.PermanentStartError`) are merged. The page already gives their behaviour on main, without a PR state. Set `x-code-commit`.

### Audit of kueuectl.md against kueue@e79c27d20: 48 claims checked, 1 fixed.

- [kueuectl](kueuectl.md): "Queue position": the code confirms the Forbidden handling. PR #20065 is merged and closed issue #19972. Added PR #20065 as a source, and moved the code citation from old commits to `list_workload.go` L496-L536 at kueue@e79c27d20.

### Audit of elastic-jobs.md against kueue@e79c27d20: 54 claims checked, 1 fixed.

- [elastic-jobs](elastic-jobs.md): Annotations table, row `WorkloadSliceReplaced`: the scheduler sets the reason after the quota reservation patch of the replacement, not after its admission. The job reconciler also sets it (`normalizeActiveSlices`, `FinishReplacedWorkloadSlices`). Fixes errata `2026-12-24-elastic-jobs-replaced-reason-after-reservation`.

## 2026-12-23

### Audit of configurable-preemptions.md against kueue@2e8a48c0e: 68 claims checked, 3 fixed.

- [configurable-preemptions](configurable-preemptions.md): API table and candidate-selector list: changed "main, v0.21 dev" to "since v0.21.0" for `preemptorPriorityClassSelector` and `priorityClassSelector`. The v0.21.0 release notes list PR #16684.
- [configurable-preemptions](configurable-preemptions.md): Priority-class selector section: added that release v0.21.0 includes the selectors, with the CHANGELOG as source.
- [configurable-preemptions](configurable-preemptions.md): Time constraints heading: changed "v0.21 development" to "milestone v0.21". v0.21 is released.
- [configurable-preemptions](configurable-preemptions.md): No change for the lint findings on PR #19951 and PR #20069: the page already gives the merged behaviour of main (PreemptionConfig in the scheduler cache, `candidateSearchFailed` and `appendCandidateSearchMessage`).

### Audit of topology-aware-scheduling.md against kueue@2e8a48c0e: 62 claims checked, 1 fixed.

- [topology-aware-scheduling](topology-aware-scheduling.md): `TopologyPlacementFailed` section: removed the claim that `blockPreempt` sets `WaitingForQuota` when only the `KueueDRADeviceFeasibility` device check fails. `blockPreempt` at kueue@2e8a48c0e has no such branch. The old behaviour stays as history, with a new code link.
- [topology-aware-scheduling](topology-aware-scheduling.md): The note on `HasTopologyPlacementFailure()` now names kueue@2e8a48c0e. The function is still not in the code.
- [topology-aware-scheduling](topology-aware-scheduling.md): No change for the lint findings: the section already says that PR #20416 fixed issue #20415 and gives the behaviour of main.

### Audit of queueing-strategy.md against kueue@2e8a48c0e: 34 claims checked, 2 fixed.

- [queueing-strategy](queueing-strategy.md): Requeue table: `BestEffortFIFO` also requeues `DeferredMidCycle` at once. This requeue keeps the preemptor record.
- [queueing-strategy](queueing-strategy.md): Code links moved to kueue@2e8a48c0e with the new line numbers (`baseCompareFunc`, `queueOrderingFunc`, `RequeueIfNotPresent`, `requeueIfNotPresent`, `GetQueueOrderTimestamp`, scheduler, feature gates).
- [queueing-strategy](queueing-strategy.md): No change for the lint findings: the text already says that PR #21068 added the shared Namespace lookup and that PR #21179 fixed issue #21082.

### Audit of elastic-jobs.md against kueue@2e8a48c0e: 72 claims checked, 9 fixed.

- [elastic-jobs](elastic-jobs.md): "Why this is hard": the scheduler finishes the old slice after the quota reservation of the replacement, not after its admission (errata 2026-12-22).
- [elastic-jobs](elastic-jobs.md): Scale-up flow: `normalizeActiveSlices` keeps the slice with a quota reservation and at most one pending replacement, not only one slice.
- [elastic-jobs](elastic-jobs.md): Slice names: `GenerateWorkloadNamePrefix` does not exist at HEAD. The truncated prefix depends on the hash length.
- [elastic-jobs](elastic-jobs.md): Sequence diagram: the scheduler reserves quota for the new slice. AdmissionChecks can still be pending.
- [elastic-jobs](elastic-jobs.md): Scheduler paragraph: the old slice is finished after the quota reservation patch, not after admission.
- [elastic-jobs](elastic-jobs.md): Replacement correctness: the residual window keeps two quota reservations, not two admitted slices.
- [elastic-jobs](elastic-jobs.md): `normalizeActiveSlices` invariant: it keeps at most one slice with a quota reservation, checks `HasQuotaReservation` and not `Admitted` (errata 2026-12-22).
- [elastic-jobs](elastic-jobs.md): `podAdmissionCompatible` also compares the node-selector entries.
- [elastic-jobs](elastic-jobs.md): MultiKueue workers: the scheduler reserves quota for the replacement, then finishes the old slice.

## 2026-12-22

### Audit of feature-gates.md against kueue@8b7997538: 211 claims checked, 5 fixed.

- [feature-gates](feature-gates.md): Corrected the quote of the error for CLI and Configuration gates together: "cannot both be specified".
- [feature-gates](feature-gates.md): Stage table: removed `DeferRayServiceFinalizationForRedisCleanup`, because main no longer registers it (PR #21198). The removed-gates table keeps it.
- [feature-gates](feature-gates.md): Stage table: added `TASKeepNodeWithSucceededPods` (0.22 Beta on).
- [feature-gates](feature-gates.md): Stage table: added `RayJobRetainQuotaUntilClusterShutdown` (0.22 Alpha off).
- [feature-gates](feature-gates.md): Moved the stage table, the dependency table and the `kube_features.go` source to kueue@8b7997538, with the new line numbers. The table now has 146 gates.

### Audit of dashboard.md against kueue@8b7997538: 64 claims checked, 5 fixed.

- Frontend layout: `utils/`, `hooks/` and `context/` are `.ts`/`.tsx` since PR #21446; replaced the removed `constants/` row with `types/`, and added the `.test.ts(x)` test names.
- `WorkloadConditionType` is now a TypeScript enum in `types/kueue.ts` with `Evicted` added; kept PR #21208 (`constants/workloadConditions.js`) as history.
- Added the `typecheck` npm script, `verify-npm-typecheck` and `make npm-typecheck`; moved the `package.json` and `verify.mk` links to the audit commit.
- `utils/taints.js` is now `utils/taints.ts`.
- `getWorkloadStatus` lives in `utils/workloadStatus.ts`; moved the `workloadStatus` footnote from the removed `.js` file to the `.ts` file.
- Checked, no change: PR #21208 and PR #21242 are merged, and the page already described them as merged.

### Audit of provisioning-request.md against kueue@8b7997538: 58 claims checked, 3 fixed.

- [provisioning-request](provisioning-request.md): The section about issue #20802 was a known limitation. PR #20803 merged, so the section now describes main. A `Pending` check of an admitted Workload becomes `Ready` without a request. A `Ready` or `Rejected` check of an admitted Workload keeps its request when the config is missing or changed. `CapacityRevoked` still rejects it. The old behaviour is now history.
- [provisioning-request](provisioning-request.md): Controller and API object: the statement that a missing config sets the check to `Pending` now gives the exception for admitted Workloads.
- [provisioning-request](provisioning-request.md): Parameter sync: a `Ready` check deletes a request whose parameters do not match only when the Workload is not admitted. An admitted Workload keeps the request.
- [provisioning-request](provisioning-request.md): PR #20829 (DRA logical resources in `managedResources`) merged. The text already gives it as history, and `PodUsesResources` on main matches `ResourceUsage`. No change.

### Audit of admission.md against kueue@8b7997538: 31 claims checked, 2 fixed.

- [admission](admission.md): State machine, `Evicted`: Kueue releases the quota when `IsActive()` of the job is false, not when the job has no active Pods. For a `batch/v1` Job, `IsActive()` reads only `status.active` (errata report).
- [admission](admission.md): When quota is released: the same fix. The text no longer says "when Pods get a `deletionTimestamp`". It says that Kueue does not look at the Pods, and that `status.active` does not count terminating Pods. Cites KEP-10076 (errata report).

### Audit of scheduler-internals.md against kueue@8b7997538: 46 claims checked, 4 fixed.

- [scheduler-internals](scheduler-internals.md): PR #11502 fixed only scenario 1 of issue #11480 (the stuck preemption, seen in production). Scenario 2 (the oversubscription) was only reproduced, and main does not fix it (errata report).
- [scheduler-internals](scheduler-internals.md): The scheduler clears the preemption expectation when the admission patch returns no error, not when the Workload becomes `Admitted`. The section now lists the other places that clear it (errata report).
- [scheduler-internals](scheduler-internals.md): The doc comment of `UntilWithBackoff` no longer says "1ms to 100ms". It names `initialBackoff` and `maxBackoff` (two places).
- [scheduler-internals](scheduler-internals.md): The cherry-picks of PR #11502 (PR #11648, PR #11647) are automated, not manual.

### Audit of preemption.md against kueue@8b7997538: 52 claims checked, 4 fixed.

- [preemption](preemption.md): The `preemptionExpectations` section now says that PR #11502 fixed only scenario 1 of issue #11480 (the stuck preemption, seen in production). It does not fix scenario 2 (the oversubscription), which was only reproduced (errata report).
- [preemption](preemption.md): The scheduler clears the preemption expectation when the admission patch returns no error, not when the Workload becomes `Admitted` (errata report).
- [preemption](preemption.md): The call of `IssuePreemptions` moved from `scheduler.go:863` to `scheduler.go:871`.
- [preemption](preemption.md): The borrowing-attempt order now cites `classical_strategy.go` at kueue@8b7997538 and PR #20498, which merged and closed issue #19971.

## 2026-12-21

### Ingest of data-collection c27c70c278e3..45822ae421a8 (part 9/9)

Sources used: pr-21441, pr-21442, pr-21447, pr-21458, pr-21460, pr-21461, pr-21462, pr-21464, pr-21481, pr-21482, pr-21488, pr-21490, pr-7312, pr-8472, pr-9651, pr-9697. Code checked at kueue@354e0027e. The wiki already covers the topics of the older merged PRs that only got new "referenced in" events: pr-2574, pr-5361, pr-7061, pr-7669, pr-7899, pr-8563, pr-8775, pr-8985, pr-9615 and pr-9850. The other files of this part are open PRs without a known limitation on main (pr-21453, pr-21469, pr-21477, pr-21483, pr-21487), PRs closed without a merge (pr-4662, pr-6572, pr-6905, pr-7511, pr-7532, pr-7673, pr-8844, pr-9626, pr-9737, pr-9770, pr-9874, pr-21459), KEP text (pr-7311), OWNERS changes (pr-9692), and test and dependency changes (pr-3702, pr-21450, pr-21451).

- [concurrent-admission](concurrent-admission.md): Known limitation: `cleanupParentAndVariants` removes the Parent label before it deletes the Variants, so a failed delete is not retried (issue #21433; PR #21447 and PR #21490 propose a fix).
- [workload](workload.md): The short name `wl` was removed (PR #8472). PR #21458 proposes a fix for the `resourceRequests` limitation of issue #21431.
- [provisioning-request](provisioning-request.md): The issue #20045 limitation also applies after the sidecar and overhead merge changes. PR #21482 proposes a fix.
- [scheduler-internals](scheduler-internals.md): The `SpeedSignal` backoff from 1 ms to 10 ms, the stale "100ms" doc comment, and the history of PR #9697. Known limitation: other `Eventf` calls still use the message as the format string (PR #21481 proposes a fix).
- [failure-recovery](failure-recovery.md): New history section: the first controller only set `Failed` (PR #7312); PR #9651 added the forced delete, renamed the annotation to `safe-to-forcefully-delete` and allowed retries for `Failed` Pods.
- [wait-for-pods-ready](wait-for-pods-ready.md): PR #21441 backported the invalid-annotation fix (PR #19938) to release-0.21.
- [multikueue](multikueue.md): The reason for the PR #20670 fix, and its release-0.21 backport (PR #21442).
- [elastic-jobs](elastic-jobs.md): The 10-character slice names were backported to release-0.21 (PR #21462) and release-0.20 (PR #21464).
- [kueuectl](kueuectl.md): The continue-token fix (PR #21426) was backported to release-0.21 and release-0.20 (PR #21460, PR #21461).
- [deployment](deployment.md): `metrics.serviceMonitor.authorization` was backported to the release-0.21 chart (PR #21488).

### Ingest of data-collection c27c70c278e3..45822ae421a8 (part 8/9)

Sources used: pr-21271, pr-21368, pr-21325, pr-21405, pr-21426, pr-21252, pr-21276, pr-21370, pr-21265, pr-21241, pr-21301 (cherry-pick of pr-19898), pr-21411. Code checked at kueue@354e0027e. The wiki already covers the main PRs of the cherry-picks pr-21255/pr-21256 (PR #21179), pr-21266/pr-21267 (PR #21178), pr-21282/pr-21283 (PR #21023), pr-21369/pr-21372 (PR #19951) and pr-21423/pr-21424 (PR #21089). pr-21285/pr-21286/pr-21287 are TAS allocation optimizations without a behaviour change. The other files of this part are open PRs (for example pr-21244, pr-21254, pr-21277, pr-21313, pr-21407, pr-21408, pr-21418), PRs closed without a merge, OWNERS and docs-site changes, and test, lint, CI and dependency changes.

- [dynamic-quota-orchestration](dynamic-quota-orchestration.md): New section on scoped ClusterQueue update events: `mapClusterQueueUpdate` enqueues only the DQOs on the old or new Cohort path, the root DQO and the owner DQOs, with the fallbacks to all DQOs (PR #21368). The write-order bullet now gives how `planEffectiveQuotasUpdate` classifies a target, the renew-only exceptions of `renewableQuotas`, and the cases that the order does not protect (PR #21271).
- [queueing-strategy](queueing-strategy.md): PR #21325 moved the inflight status check into `admissibilityStatusChanged`, added `reclaimablePods`, `requeueState`, `Evicted` and `Requeued`, and made `PushOrUpdate` react only to a gate that opens.
- [scheduler-internals](scheduler-internals.md): The requeue Warning events use the fixed format `"%s"`, so a literal `%s` in the message is kept (PR #21405).
- [kueuectl](kueuectl.md): `list workload --for` follows continue tokens past empty pages before it starts the owner-reference fallback (PR #21426). New text on the `JOB TYPE` column and `apiResourceType` (PR #21252, PR #21276). Corrected the stale "first page has no continue token" rule.
- [deployment](deployment.md): New Helm value `integrationWebhooks.objectSelector` (PR #19898 via pr-21301). `make artifacts` no longer renders the kueue-populator config (PR #21370).
- [manage-jobs-selectively](manage-jobs-selectively.md): History note that PR #21370 moved the kueue-populator to kueue-addons, with the action-required upgrade note.
- [glossary](glossary.md): The importer and kueue-populator entries no longer give `cmd/` paths on main; both tools are in kueue-addons (PR #21265, PR #21370).

### Ingest of data-collection c27c70c278e3..45822ae421a8 (part 7/9)

Sources used: pr-19419, pr-19550, pr-19557, pr-19909, pr-20829, pr-19951, pr-19952, pr-20069, pr-20628, pr-20737, pr-21144, pr-21176, pr-21179, pr-21068. Code checked at kueue@354e0027e. The wiki already covers these merged PRs: pr-19658, pr-19806, pr-19828, pr-19934, pr-19936, pr-19938, pr-20065, pr-20406, pr-20498, pr-20755, pr-21023, pr-21054, and the backports pr-21026 and pr-21048. The other files of this part are open PRs, PRs closed without a merge, refactors (pr-19921, pr-20112, pr-20114), release-branch cherry-picks, OWNERS changes, and test, lint and dependency changes.

- [admission-check](admission-check.md): CapacityBuffer timeout measured from the quota reservation and checked before buffer creation (PR #19419); a check added to an admitted Workload is `Ready` without a timeout (PR #19557); explicit `Pending` guard and errors that do not stop the loop over checks (PR #19550); `managedResources` matching of Pod-level and DRA logical resources (PR #19909, PR #20829).
- [configurable-preemptions](configurable-preemptions.md): Corrected the stale text that the scheduler reads the PreemptionConfig with `client.Get`: it reads the snapshot that the controller fills (PR #19951). New text on the generic initialization-error notice in the Workload condition (PR #20069), the `{}` defaults of the selector fields (PR #20628, PR #21144), and citations for PR #19952 and PR #20737.
- [elastic-jobs](elastic-jobs.md): New section on the 10-character slice-name hash, the collision that stopped scale-ups, and the legacy 5-character name match (PR #21176).
- [provisioning-request](provisioning-request.md): History of the Pod-level `managedResources` match (PR #19909).
- [queueing-strategy](queueing-strategy.md): Immediate requeue when an admissibility status field (also the preemption gate) changes while the Workload is inflight (PR #21179); one shared Namespace read for each inadmissible requeue pass (PR #21068).

### Ingest of data-collection c27c70c278e3..45822ae421a8 (part 6/9)

Sources used: pr-13116, pr-13497, pr-13514, pr-12697, pr-12891, pr-12510, pr-13154, pr-11872, pr-10463, pr-18627, pr-1554, issue-3279, issue-21489. Code checked at kueue@354e0027e. The wiki already covers these merged PRs and closed issues: pr-1039, pr-11255, pr-11502, pr-12838, pr-13067, pr-13797, pr-13863, pr-14490, pr-14590, pr-14616, pr-14784, pr-15562, pr-15623, pr-16343, pr-16436, pr-16493, pr-16850, pr-17285, pr-17675, pr-18176, pr-18180, pr-18314, pr-18404, pr-18552, pr-18594, pr-18613, pr-18654, pr-18706, pr-18874, pr-18990, pr-19068, issue-21470. The other files of this part are open PRs, KEPs and feature requests, PRs closed without a merge, and CI, test, build and release changes.

- [feature-gates](feature-gates.md): The removal PRs of `MultiKueueBatchJobWithManagedBy` (PR #13116), `ObjectRetentionPolicies` (PR #13514) and `MultiKueueAllowInsecureKubeconfigs` (PR #13497), with their ranges in `removed_feature_list.yaml`.
- [admission-fair-sharing](admission-fair-sharing.md): New section on how `initializeAfsIfNeeded` seeds the ledger from the persisted status (PR #12891); the lost-update race fix and the atomic `Update` contract (PR #12697).
- [unadmitted-workloads-observability](unadmitted-workloads-observability.md): History of the reason resolution in the workload controller (PR #12510).
- [fair-sharing](fair-sharing.md): The verbose DRS tournament log and the `+Inf` JSON fix (PR #13154).
- [concurrent-admission](concurrent-admission.md): History of the Concurrent Admission preemption gate (PR #11872); the gate backfill of the PR is not confirmed in the code.
- [failure-recovery](failure-recovery.md): History of the Node watch for a taint that comes after the threshold (PR #10463).
- [provisioning-request](provisioning-request.md): Cited PR #18627 for the merge of PodSets with requests from limits.
- [controller-manager](controller-manager.md), [visibility-api](visibility-api.md): History of the replica split for visibility API HA (PR #1554).
- [integration-statefulset](integration-statefulset.md): Issue #3279 is closed without resize support; the webhook `TODO` stays.
- [configurable-preemptions](configurable-preemptions.md): Known limitation: a missing preemptor numeric label shows only in the logs, not in a Workload condition (issue #21489).

### Ingest of data-collection c27c70c278e3..45822ae421a8 (part 5/9)

Sources used: issue-19971, issue-19972, issue-20626, issue-20667, issue-20719, issue-20730, issue-21197, issue-21262, issue-21339, issue-21431, issue-18780. Code checked at kueue@354e0027e. The wiki already covers these closed issues: issue-16666, issue-17022, issue-17542, issue-17907, issue-18653, issue-19933, issue-19937, issue-20663, issue-21079, issue-21083, issue-21152, issue-16276. The other files of this part are feature requests, umbrellas, investigations, flakes, cleanups and test changes, issues with only an open fix PR and too little detail (for example issue-21433, issue-21466), and issue-21434, which a comment names a duplicate of issue-13320 (already on [fair-sharing](fair-sharing.md)).

- [preemption](preemption.md): The classical borrowing attempts at HEAD: a ClusterQueue at or above nominal quota now also gets the `allowBorrowing=false` attempt, so a same-queue preemption plus a cohort reclaim is found (issue-19971, PR #20498).
- [configurable-preemptions](configurable-preemptions.md): A change of the `preemption-config-name` annotation on a ClusterQueue retries its inadmissible Workloads (`preemptionConfigChangedEffectively`; issue-20730, PR #20737).
- [dynamic-quota-orchestration](dynamic-quota-orchestration.md): `applyEffectiveQuotas` writes increases, then mixed, then decreases, and defers the rest after a failed increase (issue-21262, PR #21271). Code-map row updated.
- [provisioning-request](provisioning-request.md): How a PodSet matches `managedResources`, including the `ResourceUsage` check for DRA logical resources (issue-20719, PR #20829).
- [dra](dra.md): DeviceClass names are validated as DNS-1123 subdomains (issue-18780, PR #18990). New known limitation: a mapping with capacity sources for two drivers refuses or double-charges requests (issue-21197).
- [kueuectl](kueuectl.md): `list workload` continues with an empty position column and a warning on a Forbidden visibility call (issue-19972, PR #20065).
- [deployment](deployment.md): New Helm value `metrics.serviceMonitor.authorization` (issue-21339, PR #21411).
- [local-queue-defaulting](local-queue-defaulting.md): New known limitation: a held `default` LocalQueue lets jobs run outside Kueue (issue-20626).
- [cluster-queue](cluster-queue.md): New known limitation: a PodSet with only skipped requests stops flavor assignment (issue-20667).
- [workload](workload.md): New known limitation: `status.resourceRequests` is not cleared at quota reservation with `WorkloadRequestUseMergePatch` (issue-21431).

### Ingest of data-collection c27c70c278e3..45822ae421a8 (part 4/9)

Sources used: pr-21471, pr-21333, pr-21338, pr-21373, pr-21401, pr-21399, issue-13320, issue-20725. Code checked at kueue@354e0027e. The other files of this part are WAS PRs that the wiki already covers (pr-13045, pr-13192, pr-13261, pr-16483, pr-17679, pr-17680, pr-17681, pr-21134 with issue-21121, pr-15001), open PRs and KEPs (for example pr-17402, pr-20798, pr-20861, pr-20968, pr-21119, pr-21127, pr-21199, pr-21352, pr-21445, pr-21474), test, CI, fixture and docs-site changes (for example pr-21162, pr-21193, pr-21253, pr-21268, pr-21270, pr-21294 to pr-21297, pr-21314, pr-21316, pr-21422, pr-21440, pr-21205, pr-18119, pr-21194, pr-21315, pr-21468), the closed pr-21403, open feature requests, and issues that the triage bot closed as not planned. Issue-15838 (Concurrent Admission) is already on [concurrent-admission](concurrent-admission.md). Issue-12913, issue-13697 and issue-12480 are closed, and the wiki already has their changes.

- [experimental-tools](experimental-tools.md): New `kueue-why-pending` skill (pr-21471): the RBAC check, the Workload lookup, the two sets of `QuotaReserved` reasons. The skill count is now 19.
- [build-system](build-system.md): New `make verify-commit-subjects` check, with the reason (the v0.20.11 release notes linked the wrong PR) and the presubmit-only behaviour (pr-21333).
- [testing](testing.md): Flat case structs and `wantErr error` in table-driven unit tests (pr-21401). The `forbidigo` rule that bans the Gomega `*WithOffset` variants (pr-21338, pr-21373).
- [code-quality](code-quality.md): The `forbidigo` row now names the `*WithOffset` ban and `analyze-types` (pr-21338).
- [testing-performance](testing-performance.md): New section on the Fair Sharing, `FairSharingRefill` and refill budget knobs of the scheduler harness (pr-21399).
- [fair-sharing](fair-sharing.md): New known limitation: `FairSharingPrioritizeNonBorrowing` uses the subtree borrowing state at each tournament level, not the leaf ClusterQueue, with the maintainer mitigation (issue-13320).
- [workload-aware-scheduling](workload-aware-scheduling.md): New known limitation: a Workload that the deep planner does not support blocks a `StrictFIFO` queue and retries with the 10 ms backoff (issue-20725).

### Ingest of data-collection c27c70c278e3..45822ae421a8 (part 3/9)

Sources used: pr-20416, issue-20415, pr-21412, pr-21413, pr-15219, pr-17515, pr-21178, pr-19570, pr-21153, pr-20675, issue-20340, issue-20396, pr-20146, issue-20129, pr-21209, pr-21335, pr-21336, pr-21337, pr-21345, issue-20935, issue-20936. Code checked at kueue@354e0027e. The other files of this part are open PRs and proposals (for example the release coordinator series pr-21210 to pr-21214, and many TAS PRs), closed PRs that did not merge, test, CI and fixture cleanups (for example pr-16893, pr-16996, pr-20205, pr-20606, pr-20974, pr-20777, pr-20818), small performance or refactor changes (pr-20519, pr-21196, pr-21280, pr-21281), open release tracking issues, and merged PRs that the wiki already covers (pr-13956, pr-15111, pr-16468, pr-18503, pr-20699, pr-20716, pr-20740, pr-21157, pr-14089, pr-20963, pr-21010).

- [topology-aware-scheduling](topology-aware-scheduling.md): New sections: `TopologyPlacementFailed` when quota fits and no preemption target exists (pr-20416, with the `BlockedPreemptionReason` logic and a note that the PR names a helper that the code does not have); a fully reclaimable PodSet releases its topology (pr-15219); node replacement keeps a PodSet group in one domain (pr-17515); balanced placement rounds the inner slice layers (pr-21178); TAS waits for CapacityBuffer checks (pr-19570); MultiKueue ClusterQueues need the Topology on the manager (pr-21153). Added the `orderedgroups` grouping order (pr-20675).
- [topology-aware-scheduling](topology-aware-scheduling.md): New known limitations: Pods created while TAS was off never start (issue-20340, pr-20756 proposes a fix), and elastic jobs that start at zero replicas ignore the topology (issue-20396, pr-20397 proposes a fix).
- [admission-check](admission-check.md): New CapacityBuffer section on the delayed TAS assignment, the separate check list, and the topology timeout (pr-19570).
- [cluster-queue](cluster-queue.md): `TopologyNotFound` now applies to MultiKueue ClusterQueues (pr-21153). CapacityBuffer checks do not count for `MultiKueueWithProvisioningRequest` (pr-19570).
- [unadmitted-workloads-observability](unadmitted-workloads-observability.md): `TopologyPlacementFailed` versus `WaitingForQuota` without a preemption target (pr-20416).
- [release-process](release-process.md): ChatOps commands run in comment order through `select_release_command.py`, with a note where the PR text and the code differ on the seed of old commands (pr-20146, issue-20129). `release-result` markers in `report-result` (pr-21209). Release table rows for v0.21.2 and v0.20.11.

### Ingest of data-collection c27c70c278e3..45822ae421a8 (part 2/9)

Sources used: pr-21186, pr-21185, pr-21089, pr-21449, pr-12587, pr-9721, pr-12011, pr-21172, pr-21198, pr-21049, pr-21050, pr-21142, pr-21169, pr-20946, pr-21041, pr-21097, pr-21047, pr-21421. Code checked at kueue@354e0027e. The other files of this part are KEP PRs (proposals), open feature requests, issues closed as not planned, closed PRs that did not merge, dependency bumps, README and OWNERS-only changes, and merged PRs that the wiki already covers (for example pr-18125, pr-18232, pr-18277, pr-18407, pr-19181, pr-19738, pr-20212, pr-20670, pr-11141, pr-11207, pr-11305, pr-12778, pr-13469, pr-13749, pr-16235, pr-18111, pr-18666).

- [job-framework-interface](job-framework-interface.md): `podset.PermanentStartError` and the single-Pod exception to the `ComposableJob` retry of `Invalid` start errors (pr-21186). `UnretryableError` takes a format string (pr-21089). The release-0.20 backport pr-21185 is in v0.20.11.
- [integration-plain-pod](integration-plain-pod.md): New section: an `Invalid` start error finishes a single-Pod Workload with `FailedToStart` (pr-21186).
- [security-authn-authz](security-authn-authz.md): `isValidHostname` uses `url.URL.Hostname()`, so portless IPv6 worker URLs pass (pr-21449).
- [multikueue-orchestrated-preemption](multikueue-orchestrated-preemption.md): New section: manager and worker preemption gates are independent, with the history of the create/delete loop (pr-12587) and the first implementation (pr-9721).
- [multikueue](multikueue.md): `clusterProfile.accessProviders` and the deprecated `credentialsProviders`; the code rejects both together, and the PR description differs (pr-12011). The `SkipChildJobSuspension` dependency removal is in v0.20.11 (pr-21172).
- [integration-rayjob](integration-rayjob.md): New known limitation: worker group names that collide after lowercasing (pr-20946 proposes a fix). Named the proposed fixes for issue-20995 (pr-21041) and issue-21092 (pr-21097).
- [integration-spark](integration-spark.md): Named the proposed fix for issue-20989 (pr-21047).
- [preemption](preemption.md): New known limitation: partial preemption can shrink the manager copy of a MultiKueue Workload (issue-21414, pr-21421 proposes a fix).
- [feature-gates](feature-gates.md): `DeferRayServiceFinalizationForRedisCleanup` added to the removed-gates table (pr-21198).
- [review-practices](review-practices.md): MultiKueue and Ray aliases also own their tests, docs and examples (pr-21049, pr-21050, pr-21142, pr-21169).

### Ingest of data-collection c27c70c278e3..45822ae421a8 (part 1/9)

Sources used: pr-17642, pr-20443, issue-21472, issue-19215, issue-17525, issue-21486, issue-19946, issue-14533, pr-21284, pr-21208, pr-20954, pr-21160, pr-21242, pr-21128 (with pr-21326, pr-21327). Code checked at kueue@354e0027e. The other files of this part are dependency bumps, test or CI changes, release-branch copies of cleanups, items that the wiki already covers, open PRs or open feature requests. Issue #21299 was closed as not a bug, so no page changed for it.

- [dra](dra.md): New section on one DeviceClass in several capacity mappings, the validation rules of `mergeDeviceClassMapping`, and the V(4) log for a rounded capacity charge (pr-17642).
- [dra](dra.md): The ResourceClaimTemplate requeue section now gives the handler rules: create, UID change on update, no action on delete, and the skip of single Pods, pod groups and scaled-up slices (pr-20443).
- [dra](dra.md): New known limitations: a DeviceClass update does not requeue ResourceClaimTemplate Workloads (issue-21472), and a CEL error on a device of another node rejects the Workload (issue-19215).
- [fair-sharing](fair-sharing.md): New section on the preemption loops that remain on main: equal shares (issue-17525) and `LessThanInitialShare` cycles (issue-21486).
- [workload-priority](workload-priority.md): Known limitation: a running job that changes its label to a missing WorkloadPriorityClass never finishes its Workload (issue-19946).
- [pod-group](pod-group.md): Known limitation: `Object().GetUID()` of a pod group is the UID of an unsorted first member Pod (issue-14533).
- [dashboard](dashboard.md): New frontend source layout, the `WorkloadConditionType` constants, and the ESLint and Prettier checks in `make verify`. Added the release-0.20 backport of the Preempted column fix (pr-21128).

### Audit of release-process against kueue@354e0027e

Audit of release-process against kueue@354e0027e: 48 claims checked, 4 fixed.

- [release-process](release-process.md): `image-pushing-postsubmit` no longer pushes the kueue-populator image, and `image-pushing-periodic` builds only the Ray-mini image. PR #21265 and PR #21370 moved the importer and the kueue-populator to `kueue-addons`. The text now says this as history.
- [release-process](release-process.md): `hack/helm-chart-package.sh` packages only the `kueue` and `kueue-priority-booster` charts. The page now says that the release scripts on main still promote the kueue-populator for release-0.20 and release-0.21.
- [release-process](release-process.md): The release artifacts no longer include `kueue-populator.yaml`.
- [release-process](release-process.md): The v0.20.10 tracking issue #20093 is now marked as closed.

### Audit of review-practices against kueue@354e0027e

Audit of review-practices against kueue@354e0027e: 36 claims checked, 2 fixed.

- [review-practices](review-practices.md): The page said that the "cache coherency under churn" invariant came from a review on PR #10082. That review named the sticky Workload invariant. The cache point came from the review on PR #8484. The page now gives each invariant its own source.
- [review-practices](review-practices.md): The line anchors of the `hack/make/verify.mk` footnote were stale. They now point to the lint recipes (L201-L226) and to the `ci-lint` and `lint-api` targets (L504-L527). All code links now use commit 354e0027e.
- [multikueue](multikueue.md): Lint fix only. Added the missing source entry and footnote definition for issue #18115.

### Audit of multikueue against kueue@354e0027e

Audit of multikueue against kueue@354e0027e: 40 claims checked, 9 fixed.

- [multikueue](multikueue.md): The known limitation of issue #18115 (one ended watch disconnects the whole worker) was stale. PR #18125 fixed it. The page now says that each watch opens again in its goroutine, and that only the Workload watch decides the connection (without exec credentials).
- [multikueue](multikueue.md): The `watch-ended` trigger said that the event comes each time a watch goroutine exits. It now lists the cases of PR #18125.
- [multikueue](multikueue.md): `refreshed` no longer needs every adapter watcher. An adapter watcher that fails to open is retried in its goroutine.
- [multikueue](multikueue.md): Added the second resync path: the Workload watch goroutine resyncs after it opens the watch again.
- [multikueue](multikueue.md): `watchEstablishing` is now one flag for each watch kind, and `errWatchEstablishInProgress` on an adapter watch defers the connection only with exec credentials.
- [multikueue](multikueue.md): The worker-lost time can now come from the pending loss that `recordPendingDisconnect` records when the Workload watch ends.
- [multikueue](multikueue.md): The `Active` message of a connected cluster is not always `Connected`. It lists adapter watches that have failed for at least `workerLostTimeout`.
- [multikueue](multikueue.md): `localJobHandler` now enqueues one Workload for each worker and skips finished, evicted and deleted Workloads (PR #19181).
- [multikueue](multikueue.md): Step 5 of `reconcileGroup`: `isRemoteSpecOutOfSync` now ignores `spec.waitForPodsReady` (PR #20670).

### Audit of workload-lifecycle against kueue@354e0027e

Audit of workload-lifecycle against kueue@354e0027e: 64 claims checked, 4 fixed.

- [workload-lifecycle](workload-lifecycle.md): The writers of `Finished` did not list the job reconciler paths `reconcileSuspendedJob` (`FailedToStart`) and `ensurePrebuiltWorkloadInSync` (`OutOfSync`). The table now names them (errata `2026-12-20-workload-lifecycle-finished-writers`).
- [workload-lifecycle](workload-lifecycle.md): Step 11 of `Reconcile` and the `QuotaReserved` row said that the Workload reconciler writes only the reason of a missing or stopped queue. With `UnadmittedWorkloadsObservability` (Beta, on by default since 0.20), it also writes `Deactivated`, `Misconfigured`, `AdmissionGated`, a cached no-fit reason and `PendingEvaluation`.
- [workload-lifecycle](workload-lifecycle.md): `handleUpdate` removes a pending Workload from the queue when it is not admissible, not only when it is on hold. The text now says so.
- [workload-lifecycle](workload-lifecycle.md): The code links now use kueue@354e0027e. The line numbers of `prepareWorkload`, `backoffWaitingTimeExpired`, `SetupWithManager` and the `SkipReassignmentForPodOwnedWorkloads` gate moved.

### Audit of scheduler-internals against kueue@354e0027e

Audit of scheduler-internals against kueue@354e0027e: 62 claims checked, 3 fixed.

- [scheduler-internals](scheduler-internals.md): The list of events that move inadmissible Workloads back to the heaps said "a Workload finishes or is evicted". The write of `Evicted=True` alone does not move them. The list now names the transitions that `handleUpdate` and `handleDelete` use (errata `2026-12-21-scheduler-internals-eviction-requeue-trigger`).
- [scheduler-internals](scheduler-internals.md): The list of scheduler requeue reasons did not have `DeferredMidCycle` (PR #19934). The page now names it and its effect on the preemptor record.
- [scheduler-internals](scheduler-internals.md): The requeue guard said that `IsAdmissible` is false when the owner is gone. The code does not check the owner. The page now gives the conditions of `IsAdmissible`, with the deletion timestamp check of PR #21023.

## 2026-12-20

### Audit of code-quality against kueue@228b26ad0

Audit of code-quality against kueue@228b26ad0: 34 claims checked, 2 fixed.

- [code-quality](code-quality.md): PR #10082 closed without a merge. The page now says that its priority-before-sticky change is not on main. The review quote stays as an example.
- [code-quality](code-quality.md): The `ruleguard` row named four Kueue rules. `hack/tools/ruleguard/rules.go` has a fifth rule, `errorMatcherWithMessage` (PR #21010). The row now names it.

### Audit of workload-aware-scheduling against kueue@228b26ad0

Audit of workload-aware-scheduling against kueue@228b26ad0: 58 claims checked, 3 fixed.

- [workload-aware-scheduling](workload-aware-scheduling.md): PR #21134 merged and closed issue #21121. The "known limitation" section about a long `podSetGroupName` is now history. The page says what main does: `virtualGroupName` keeps the hash, truncates the Workload name first, then the group ID, and stays at 253 characters or less.
- [workload-aware-scheduling](workload-aware-scheduling.md): The e2e test text said that all deep targets set `E2E_EXTRA_KUEUE_FEATURE_GATES`. The target `test-e2e-was-deep-tas-baseline-basic-fit` uses the config folder `tasapi/deepintegration` instead.
- [workload-aware-scheduling](workload-aware-scheduling.md): Moved code links with stale line numbers (feature gates, `getAssignments`, `nativeNodeEvaluator`, `TrackPod`, `SimulatePodRemoval`, `SimulatorFor`, `NewSimulator`, `BuildVirtualPodGroups`, `BuildTopologyAssignmentsForPodSet`) to kueue@228b26ad0.

### Audit of wait-for-pods-ready against kueue@228b26ad0

Audit of wait-for-pods-ready against kueue@228b26ad0: 42 claims checked, 1 fixed.

- [wait-for-pods-ready](wait-for-pods-ready.md): PR #19938 merged and closed issue #19937. The "known limitation" section now says what main does: `ParseWaitForPodsReady` validates the annotation, `NewWorkload` falls back to the cluster-level configuration, and `SyncWaitForPodsReady` keeps the Workload unchanged and records an `InvalidWaitForPodsReady` Warning event. The old behaviour stays as history.

## 2026-12-18

### Audit of dashboard against kueue@71dbd206e

Audit of dashboard against kueue@71dbd206e: 58 claims checked, 5 fixed.

- [dashboard](dashboard.md): The Pod Sets Count source now links `cmd/kueueviz/frontend/src/pages/WorkloadDetail.jsx`. PR #21284 moved the page files into `pages/`.
- [dashboard](dashboard.md): The `--listen` and `--log-level` flags (PR #16522) shipped in v0.21.0. The page said "main only".
- [dashboard](dashboard.md): PR #15591 made the yaml-processor generate the frontend ConfigMap template. The template keeps the `Code generated by yaml-processor` marker. The page said that the marker was removed.
- [dashboard](dashboard.md): Workload details (PR #17906) use `status.admission.clusterQueue` first. The `get localqueues` check and the LocalQueue read occur only when the Workload has no admitted ClusterQueue.
- [dashboard](dashboard.md): The owner-reference tests of PR #17536 are in `WorkloadDetail.test.jsx` and `Workloads.test.jsx`, not in `WorkloadDetailOwner.test.jsx`.

### Audit of build-system against kueue@71dbd206e

Audit of build-system against kueue@71dbd206e: 62 claims checked, 11 fixed.

- [build-system](build-system.md): The `Makefile` includes four fragments, not five. `hack/make/kueue-populator.mk` is gone. A history note names PR #21370, which moved the populator to `kueue-addons`.
- [build-system](build-system.md): Removed the `make importer-build` row. A history note names PR #21265, which moved the importer to `kueue-addons`.
- [build-system](build-system.md): `RELEASE_VERSION` is `v0.21.2`, not `v0.21.1`.
- [build-system](build-system.md): The yq pin is v4.55.1, not v4.54.3.
- [build-system](build-system.md): The ginkgo pin is v2.37.0, not v2.36.0.
- [build-system](build-system.md): The hugo pin is v0.172.3, not v0.172.0.
- [build-system](build-system.md): Removed the `importer-image` and `kueue-populator-image` targets from the image table. `image-presubmit` now lists its three images.
- [build-system](build-system.md): `image-pushing-postsubmit` no longer pushes a populator image.
- [build-system](build-system.md): `helm-chart-package` packages only the `kueue` and `kueue-priority-booster` charts.
- [build-system](build-system.md): `prepare-release-branch` updates only the `kueue-priority-booster` experimental chart. `toc-update` updates all Markdown files under `keps/`, not only the KEP READMEs.
- [build-system](build-system.md): Moved all code links and line ranges to kueue@71dbd206e.

### Audit of experimental-tools against kueue@71dbd206e

Audit of experimental-tools against kueue@71dbd206e: 45 claims checked, 6 fixed.

- [experimental-tools](experimental-tools.md): PR #21370 removed `cmd/experimental/kueue-populator`. The page removed the populator row from the tool table. The populator text is now history that names its move to `kubernetes-sigs/kueue-addons`.
- [experimental-tools](experimental-tools.md): The `go.mod` note now names only `kueue-priority-booster`. It cites the Dockerfile of the booster.
- [experimental-tools](experimental-tools.md): The postsubmit job pushes a staging image only for the priority booster. The populator image is no longer in the `Makefile`.
- [experimental-tools](experimental-tools.md): `hack/make/kueue-populator.mk` is gone. Only `hack/make/kueue-priority-booster.mk` stays.
- [experimental-tools](experimental-tools.md): PR #21241 removed `hack/debugpod` and the debug image targets. The page removed the debugpod row and added a note: `kueue-addons` builds the image now, and `dump_cache.sh` keeps the same default image.
- [experimental-tools](experimental-tools.md): Updated the stale line anchors (`Makefile`, `kube_features.go`, `verify.mk`) and moved all code links to kueue@71dbd206e.

## 2026-12-17

### Audit of topology-aware-scheduling against kueue@4deb3fef7

Audit of topology-aware-scheduling against kueue@4deb3fef7: 48 claims checked, 1 fixed.

- [topology-aware-scheduling](topology-aware-scheduling.md): PR #21157 merged and closed issue #21120. A PodSet group with more than two PodSets now fails TAS placement with a reason (`findGroupAssignments`). It does not panic the scheduler. The panic text is now history.

### Audit of fair-sharing against kueue@4deb3fef7

Audit of fair-sharing against kueue@4deb3fef7: 62 claims checked, 4 fixed.

- [fair-sharing](fair-sharing.md): PR #19934 merged. The refill section now says that a deferred refill uses the reason `DeferredMidCycle` and keeps the preemptor record. The old limitation is history.
- [fair-sharing](fair-sharing.md): issue #10872 does not track a documentation gap. The bot closed it as not planned.
- [fair-sharing](fair-sharing.md): `ZeroWeightBorrows()` now checks `IsBorrowing()`, not `!IsZero()`. The PR #14765 text is now history.
- [fair-sharing](fair-sharing.md): the final-target check runs in `PreemptionStrategy.accepts` from `searchTargets`, and its log is at V(5), not V(6) in `Preemptor.getTargets`.

### Audit of importer against kueue@4deb3fef7

Audit of importer against kueue@4deb3fef7: 38 claims checked, 6 fixed.

- [importer](importer.md): PR #21265 removed `cmd/importer` from Kueue and moved it to `kubernetes-sigs/kueue-addons`. A new "Status on main" section says this and marks the rest of the page as history.
- [importer](importer.md): the description and the index entry now say that the importer moved to kueue-addons.
- [importer](importer.md): the flag table, the `run-in-cluster/` manifests and the "plain Pods only" caveat now use the past tense.
- [importer](importer.md): `LocalQueueForPod` is no longer "the only production caller on main". The text now says "before the removal".
- [importer](importer.md): each footnote to removed importer code now says "removed by PR #21265".
- [importer](importer.md): new source `pr-21265`.

## 2026-12-16

### Audit of release-process against kueue@2d1f9f681

Audit of release-process against kueue@2d1f9f681: 46 claims checked, 2 fixed.

- [release-process](release-process.md): `image-pushing-periodic` pushes only the importer and Ray-mini images. The page also named a debug image.
- [release-process](release-process.md): `cluster-autoscaler/apis` is still pinned to an unreleased pseudo-version on main. The page called it history. Issue #1896 is now closed as "not planned".

### Audit of configurable-preemptions against kueue@2d1f9f681

Audit of configurable-preemptions against kueue@2d1f9f681: 34 claims checked, 1 fixed.

- [configurable-preemptions](configurable-preemptions.md): issue #21079 limitation. The issue is closed and PR #21080 did not merge. Main still evaluates configurable candidates in `shrinkPass`. The text now says this, with code links at 2d1f9f681.

### Audit of concurrent-admission against kueue@2d1f9f681

Audit of concurrent-admission against kueue@2d1f9f681: 46 claims checked, 2 fixed.

- [concurrent-admission](concurrent-admission.md): issue #21083 limitation. PR #21084 proposed a fix but did not merge. The ClusterQueue watch still ignores create events on main. The text now says this, with a code link at 2d1f9f681.
- [concurrent-admission](concurrent-admission.md): removed the state of issue #15838 ("still open").

### Audit of job-framework-interface against kueue@2d1f9f681

Audit of job-framework-interface against kueue@2d1f9f681: 74 claims checked, 4 fixed.

- [job-framework-interface](job-framework-interface.md): `MultiKueueRayInTreeAutoscaling` depends on `MultiKueue` and `ElasticJobsViaWorkloadSlices` only. The `SkipChildJobSuspension` dependency (PR #16470) is history, because PR #20212 removed it (errata report fixed).
- [job-framework-interface](job-framework-interface.md): the child-job suspension race under MultiKueue autoscaling is history. Since PR #20212, `shouldSuspendChildJob` does not suspend the child while an admitted slice of the ancestor's prebuilt slice chain exists.
- [job-framework-interface](job-framework-interface.md): `JobWithSkip` implementers are Pod and RayJob. `RayService` does not implement it on main.
- [job-framework-interface](job-framework-interface.md): `finalizeWorkloads` finalizes only the Workloads with a deletion timestamp while the job still exists with a deletion timestamp.

### Audit of integration-rayjob against kueue@2d1f9f681

Audit of integration-rayjob against kueue@2d1f9f681: 62 claims checked, 2 fixed.

- [integration-rayjob](integration-rayjob.md): the `DeferRayServiceFinalizationForRedisCleanup` section is now history. PR #21198 removed the gate and `RayService.Skip`, so `RayService` does not implement `JobWithSkip` on main.
- [integration-rayjob](integration-rayjob.md): `MultiKueueRayInTreeAutoscaling` depends on `MultiKueue` and `ElasticJobsViaWorkloadSlices` only. The `SkipChildJobSuspension` dependency (PR #16470) is history, because PR #20212 removed it (errata report fixed).

### Audit of debugging-guide against kueue@2d1f9f681

Audit of debugging-guide against kueue@2d1f9f681: about 75 claims checked, 3 fixed. Most release rows are history from the changelogs. The audit checked the gate, reason, log, metric and field claims in the code.

- [debugging-guide](debugging-guide.md): the `MultiKueueRayInTreeAutoscaling` row gives the `SkipChildJobSuspension` dependency as v0.20.1 to v0.21 history. On main, PR #20212 removed it (errata report fixed).
- [debugging-guide](debugging-guide.md): `Failed to admit workload` is the pending message when the scheduler cannot assume the Workload in its cache. A failed admission write logs `Could not admit Workload and assign flavors in apiserver`.
- [debugging-guide](debugging-guide.md): the pr-17746 log bullet says that `LogLevelForSchedulerMainLoop` exists only on release-0.20 and release-0.19, not on main (lint finding).

## 2026-12-15

### Audit of feature-gates against kueue@bb9d0e8ab

Audit of feature-gates against kueue@bb9d0e8ab: 205 claims checked, 5 fixed. The 145 stage rows were checked by the diff of `pkg/features/` after kueue@a3b839e5 (no spec changes) and 8 spot checks. The 39 dependency rows and about 20 other claims were checked by hand.

- [feature-gates](feature-gates.md): `MultiKueueRayInTreeAutoscaling` no longer depends on `SkipChildJobSuspension` on main (PR #20212). The gate bullet and the dependency table give that dependency as v0.20.1 to v0.21 history (errata report fixed).
- [feature-gates](feature-gates.md): the `SkipChildJobSuspension` row of the 2026-10 new-gates table now gives the Ray dependency as history, with PR #20212.
- [feature-gates](feature-gates.md): the gate loader is now `features.LoadAndValidateFeatureGates` in `pkg/features/kube_features.go`, not `config.LoadAndValidateFeatureGates` (PR #20963).
- [feature-gates](feature-gates.md): `parseFlagsAndInitLogger` runs before `loadAndValidateConfig`, not in it.
- [feature-gates](feature-gates.md): PR #18179 (GA of `PrioritySortingWithinCohort`) was closed without a merge. The text now reads as history.

### Audit of multikueue against kueue@bb9d0e8ab

Audit of multikueue against kueue@bb9d0e8ab: 30 claims checked, 3 fixed.

- [multikueue](multikueue.md): the child-job suspension race of issue #19572 was a known limitation with a proposed fix. PR #20212 merged. The page now says that `shouldSuspendChildJob` does not suspend the child while an admitted slice of the prebuilt slice chain exists. It keeps the old behaviour as history.
- [multikueue](multikueue.md): the page said that `MultiKueueRayInTreeAutoscaling` depends on `SkipChildJobSuspension`. PR #20212 removed this dependency on `main`. The page now gives the dependency as v0.20.1-v0.21 history.
- [multikueue](multikueue.md): `admittedReplacementOfPrebuiltSlice` now calls `workloadslicing.FindLatestAdmittedWorkload`, not `FindLatestAdmittedWorkloadForSlice`.

### Audit of scheduler-internals against kueue@bb9d0e8ab

Audit of scheduler-internals against kueue@bb9d0e8ab: 31 claims checked, 1 fixed.

- [scheduler-internals](scheduler-internals.md): the requeue-backoff item said that `AddFromLocalQueue` does not check the backoff and that PR #18654 proposes a fix. PR #18654 merged and closed issue #18653. The page now says that `AddFromLocalQueue` puts a Workload whose backoff did not expire in the inadmissible set, and keeps the old behaviour as history.

## 2026-12-14

### Audit of api-versions against kueue@0d9e89905

Audit of api-versions against kueue@0d9e89905: 46 claims checked, 2 fixed.

- [api-versions](api-versions.md): the v0.20 text said that no conversion path is left. It now says that v0.20.6 registers the `/convert` webhook again (PR #18411).
- [api-versions](api-versions.md): the claim that `quotaReleaseStrategy` is not in the Configuration API now cites `configuration_types.go` at kueue@0d9e89905, not the old kueue@8922c563e snapshot.

### Audit of workload-max-execution-time against kueue@0d9e89905

Audit of workload-max-execution-time.md against kueue@0d9e89905: 24 claims checked, 3 fixed.

- Issue #19931 is closed by PR #19932. A suspended job that changes the label now gets the value check. The known-limitation section is now history.
- The PR #18218 section said that the update path only checks immutability. It now says that a changed value on a suspended job gets the value check.
- `maximumExecutionTimeSeconds ≤ 0` is rejected by the CRD schema (`Minimum=1`), not by a webhook. The page notes that KEP-3125 says webhook.

### Audit of failure-recovery against kueue@0d9e89905

Audit of failure-recovery.md against kueue@0d9e89905: 31 claims checked, 1 fixed.

- Grace period: KEP-6757 does not plan a configurable grace period for Beta. It only plans to re-evaluate a `FailureRecoveryPolicy` API. The page now marks this as a KEP plan.

### Audit of local-queue against kueue@0d9e89905

Audit of local-queue.md against kueue@0d9e89905: 34 claims checked, 1 fixed.

- Metrics lifecycle: `LocalQueueReconciler.Delete()` does not call `ClearLocalQueueMetrics()` directly now. `Cache.DeleteLocalQueue()` calls it under the cache write lock, after `Manager.DeleteLocalQueue()`.
- Moved the code links from commit `272f3f31d96b` to `0d9e89905562`. The cited line numbers did not change.

### Audit of security-information-disclosure against kueue@0d9e89905

Audit of security-information-disclosure.md against kueue@0d9e89905: 22 claims checked, 6 fixed.

- Logging: Kueue logs through `logr` with a zap backend, not `klog`. Level 2 is confirmed. Replaced the unconfirmed "up to v=6" with a cited `V(5)` example.
- AdmissionCheck: `spec.parameters` is only a reference. The referenced object can hold credentials, not the AdmissionCheck.
- Metrics labels: existing metrics also use the LocalQueue `name` with `namespace`, not only `cluster_queue` or `namespace`.
- Helm chart: it has visibility and KueueViz Services too, not only metrics and webhook Services.
- `MetricsAccessControl`: it is in v0.21 (was "main only"). The warning logs at verbosity 1. Added the loopback validation and the gate citation at a fixed commit.
- Logging example: replaced the `klog.InfoS` example with the `log.Info(..., klog.KObj(...))` style of the Kueue code.

### Audit of security-best-practices against kueue@0d9e89905

Audit of security-best-practices against kueue@0d9e89905: 16 claims checked, 2 fixed.

- [security-best-practices](security-best-practices.md): Wrong logging API. Kueue uses the `logr` logger from `ctrl.LoggerFrom(ctx)` with `klog.KObj`, not `klog.InfoS` / `klog.ErrorS`.
- [security-best-practices](security-best-practices.md): Wrong field. `cq.Spec.Cohort` does not exist. The field is `cq.Spec.CohortName`, a string. Used `cq.Spec.FairSharing` as the optional pointer example.

### Audit of security-injection-and-input-validation against kueue@0d9e89905

Audit of [security-injection-and-input-validation](security-injection-and-input-validation.md) against kueue@0d9e89905: 14 claims checked, 2 fixed.

- MultiKueue `locationType: Path` confinement: added that `MultiKueueKubeConfigPathValidation` is Beta and on by default since v0.20, and that a disabled gate accepts any path.
- Webhook bypass examples: removed `kubectl --validate=false`, which turns off only schema validation, not admission webhooks.

### Audit of security-denial-of-service against kueue@0d9e89905

Audit of security-denial-of-service against kueue@0d9e89905: 12 claims checked, 3 fixed.

- [security-denial-of-service](security-denial-of-service.md): a tenant cannot create ResourceFlavors, because they are cluster-scoped. The CRD limits `spec.podSets` to 18 items.
- [security-denial-of-service](security-denial-of-service.md): `cq.Spec.Cohort` does not exist. `CohortName` is a string type, and `rf.Spec.NodeLabels` is a map, so neither is a nil-dereference risk.
- [security-denial-of-service](security-denial-of-service.md): `integrations.podOptions.namespaceSelector` is not in the v1beta2 Configuration. v0.15 removed it.

### Audit of security-code-patterns against kueue@0d9e89905

Audit of security-code-patterns against kueue@0d9e89905: 22 claims checked, 3 fixed.

- [security-code-patterns](security-code-patterns.md): `kueue.x-k8s.io/is-group-workload` is not a marker that only Kueue stamps. The Pod integration checks the controller owner reference (`PodIntegrationValidateGroupOwner`, Beta).
- [security-code-patterns](security-code-patterns.md): the `kueuectl` passthrough uses `syscall.Exec`, not `exec.Command`. Production code has no `exec.Command` call.
- [security-code-patterns](security-code-patterns.md): the `accessControlMode: None` startup warning is logged at verbosity `V(1)`.

### Audit of webhooks against kueue@0d9e89905

Audit of webhooks against kueue@0d9e89905: 38 claims checked, 4 fixed.

- [webhooks](webhooks.md): the job mutating webhook suspends a job also with `manageJobsWithoutQueueName`, and only in namespaces that match `managedJobsNamespaceSelector`. The serving types do not suspend the object.
- [webhooks](webhooks.md): not all job webhooks call the shared helpers in one order. TrainJob calls `ApplyDefaultForManagedBy` first, the Pod webhook has its own defaulting, and the serving types call only the queue-name and priority helpers.
- [webhooks](webhooks.md): the `wait-for-pods-ready` annotation is checked again on update also when the object becomes managed by Kueue.
- [webhooks](webhooks.md): added the stage of the `WorkloadValidateResourcesAreNonNegative` gate (Beta, on by default).

### Audit of integration-trainjob against kueue@0d9e89905

Audit of integration-trainjob against kueue@0d9e89905: 34 claims checked, 5 fixed.

- [integration-trainjob](integration-trainjob.md): the runtime patch helper is in `pkg/controller/jobs/trainjob/runtimepatch` since PR #20838, not in `pkg/util/trainjob`.
- [integration-trainjob](integration-trainjob.md): the integration reads the runtime to build the JobSet. The webhook does not label the TrainJob; it applies defaults and adds the Kueue `RuntimePatch`.
- [integration-trainjob](integration-trainjob.md): removed the cherry-pick state of PR #17871 and PR #17872; they shipped in v0.20.4 and v0.19.11. Added the `TopologyAwareScheduling` gate condition.
- [integration-trainjob](integration-trainjob.md): PR #20586 and PR #20588 are cherry-picks of PR #20515, not the reverse.
- [integration-trainjob](integration-trainjob.md): the upstream project is Kubeflow Trainer (`github.com/kubeflow/trainer/v2`), not the Kubernetes Training Operator.
- [integration-trainjob](integration-trainjob.md): code links moved to commit `0d9e8990` (same line numbers).

### Audit of integration-kubeflow against kueue@0d9e89905

Audit of integration-kubeflow against kueue@0d9e89905: 38 claims checked, 3 fixed.

- [integration-kubeflow](integration-kubeflow.md): The replica map field is not `spec.replicaSpecs`. Each kind has its own field, for example `pytorchReplicaSpecs` and `mpiReplicaSpecs`.
- [integration-kubeflow](integration-kubeflow.md): Removed the "pending the next patch" state of #17730 and #17731. The fix shipped in v0.21.0, v0.20.4 and v0.19.11.
- [integration-kubeflow](integration-kubeflow.md): Removed the "pending the next patch" state of #17666 and #17672. The fix shipped in v0.21.0, v0.20.4 and v0.19.11.

### Audit of resource-transformer against kueue@0d9e89905

Audit of resource-transformer against kueue@0d9e89905: 34 claims checked, 4 fixed.

- [resource-transformer](resource-transformer.md): `ResourceTransformation` is at `configuration_types.go:706`, not 705.
- [resource-transformer](resource-transformer.md): `validateResourceTransformations` is at `validation.go:553`, not 554. The `Retain` default is at `defaults.go:168`, not 166.
- [resource-transformer](resource-transformer.md): `totalRequestsFromPodSets` is at `workload.go:828`, not 827. Code citations now use commit `0d9e899`.
- [resource-transformer](resource-transformer.md): Removed the "open" state of issue #15979.

### Audit of configuration-api against kueue@0d9e89905

Audit of configuration-api against kueue@0d9e89905: 96 claims checked, 5 fixed.

- [configuration-api](configuration-api.md): stale: `LoadAndValidateFeatureGates` is now in `pkg/features`, not `pkg/config` (PR #20963).
- [configuration-api](configuration-api.md): stale: `config.Validate` starts at `pkg/config/validation.go:102`, not line 103. All code links now use the audit commit.
- [configuration-api](configuration-api.md): wrong: the manager logs the encoded Configuration right after `config.Load`, before it loads the gates, not after validation.
- [configuration-api](configuration-api.md): wrong: the Workload controller reads `objectRetentionPolicies` through `pkg/controller/core/core.go`; `server.go:576` passes it to the job reconcilers.
- [configuration-api](configuration-api.md): imprecise: `ReservedResourceNameValidation` refuses `pods` as a DRA mapping name only when `KueueDRAIntegration` is also on.

### Audit of importer against kueue@0d9e89905

Audit of importer against kueue@0d9e89905: 41 claims checked, 3 fixed.

- [importer](importer.md): wrong: the page said that the importer calls the scheduler helper `checkFlavorForPodSets`. The importer does the same checks in its own function `flavorFitsPodSpec`, which calls `flavorassigner.FlavorSelector`.
- [importer](importer.md): stale: the caller of `Rules.QueueFor` is `cache.ImportCache.LocalQueueForPod`, not `LocalQueue`.
- [importer](importer.md): wrong: the import flow adds the labels to a Pod only when `podNeedsLabels` finds a missing or different label.

### Audit of testing-performance against kueue@0d9e89905

Audit of testing-performance against kueue@0d9e89905: 42 claims checked, 5 fixed.

- [testing-performance](testing-performance.md): wrong: the page said that `compare-performance.sh` compares the output directories of two runs. The script checks out two Git revisions and runs `make run-performance-scheduler` for each revision.
- [testing-performance](testing-performance.md): wrong: the page said that the AFS flag sets the AFS configuration in minimalkueue and in the runner. The runner only gives the flag to minimalkueue, and minimalkueue sets the configuration.
- [testing-performance](testing-performance.md): stale: the TAS rangespec values (`maxWallMs: 436_000`, 288 s, `cq: 49.7`%) are from PR #16652. Main now has 482_000, 297 s and 57.0%. The page now keeps the old values as history.
- [testing-performance](testing-performance.md): wrong: QPS/burst, Workload concurrency and scheduled CPU profiles from PR #16463 are runner flags, not generator config fields.
- [testing-performance](testing-performance.md): added that the runner ignores `SCALABILITY_SCRAPE_URL` when it starts minimalkueue.

### Audit of kep-index against kueue@0d9e89905

Audit of kep-index against kueue@0d9e89905: 89 claims checked, 4 fixed.

- [kep-index](kep-index.md): stale: KEP-973 had the stage `alpha` and the latest milestone `v0.5`. `kep.yaml` now has `stable` and `v0.7` (PR #20942).
- [kep-index](kep-index.md): stale: the stage counts said alpha 31 and stable 16. The correct counts are alpha 30 and stable 17.
- [kep-index](kep-index.md): wrong: the stage milestones of KEP-168 did not include `deprecated v0.9` from the `milestone` map.
- [kep-index](kep-index.md): wrong: the stage milestones of KEP-3122 did not include `deprecated v0.15` from the `milestone` map.
- [kep-index](kep-index.md): all links now use commit `0d9e89905`. The other 74 rows, the status counts and the caution examples are correct.

### Audit of workload-garbage-collection against kueue@0d9e89905

Audit of workload-garbage-collection against kueue@0d9e89905: 32 claims checked, 3 fixed.

- [workload-garbage-collection](workload-garbage-collection.md): stale: the code link of `handleWorkloadAfterDeactivatedPolicy` pointed to line 1083. That line is now `shouldHandleDeletionOfDeactivatedWorkload`. The function is at line 1087.
- [workload-garbage-collection](workload-garbage-collection.md): stale: the code link of `workload.Delete` pointed to line 1654. The function is at line 1655.
- [workload-garbage-collection](workload-garbage-collection.md): wrong: Kueue makes a `DeactivatedDueTo<cause>` reason for four causes, not three. MultiKueue also sets `EvictedOnManagerCluster` on the remote Workload.

### Audit of controller-manager against kueue@0d9e89905

Audit of controller-manager against kueue@0d9e89905: 62 claims checked, 4 fixed.

- [controller-manager](controller-manager.md): stale: `config.LoadAndValidateFeatureGates` in `pkg/config/validation.go`. PR #20963 moved it to `features.LoadAndValidateFeatureGates` in `pkg/features/kube_features.go`. The behaviour is the same. The `config.Validate` line moved from 103 to 102.
- [controller-manager](controller-manager.md): wrong: the queue manager does not get PodsReady tracking (`blockAdmission`). Only the scheduler cache gets it. Both get the resource formatter.
- [controller-manager](controller-manager.md): incomplete: the DQO local capacity provider needs `DQOLocalCapacityProvider` (Alpha) in addition to `DynamicQuotaOrchestration` (Alpha).
- [controller-manager](controller-manager.md): the `setupProbeEndpoints` link pointed at its comment line (618). It now points at line 619. All code links now use commit `0d9e8990`.

### Audit of resource-flavor against kueue@0d9e89905

Audit of resource-flavor against kueue@0d9e89905: 34 claims checked, 3 fixed.

- [resource-flavor](resource-flavor.md): stale: "The fix adds a `tolerationsEqual` helper". On main, `tolerations.Equal` in `pkg/util/tolerations` does the dedup and ignores `tolerationSeconds`. The page now says so and keeps PR #11147 as history.
- [resource-flavor](resource-flavor.md): incomplete: the webhook checks toleration values only for `Equal` (or empty) operators, and on update only when `tolerations` change.
- [resource-flavor](resource-flavor.md): removed the cherry-pick state from the heading of the toleration value section. The section now cites PR #18874 and the code on main.

### Audit of local-queue-defaulting against kueue@0d9e89905

Audit of local-queue-defaulting against kueue@0d9e89905: 22 claims checked, 2 fixed.

- [local-queue-defaulting](local-queue-defaulting.md): wrong: "Each job webhook calls `ApplyDefaultLocalQueue`". The Pod webhook has its own defaulting code in `pod_webhook.go`. The page now says so.
- [local-queue-defaulting](local-queue-defaulting.md): incomplete release: the PR #17865 fix also shipped in v0.19.12 and v0.20.5 (PR #18159), not only in v0.21.0.

### Audit of job-framework-interface against kueue@0d9e89905

Audit of job-framework-interface.md against kueue@0d9e89905: 58 claims checked, 4 fixed.

- Stale: the issue-17907 limitation. PR #20914 merged. An `Invalid` start error of a job that is not a `ComposableJob` now finishes the Workload with `FailedToStart`. The section is now current behaviour plus history.
- Stale: step 20 of `ReconcileGenericJob` named only permanent start errors. It now names the `Invalid` case too.
- Stale: "The refusal emits no event". PR #17552 added the Warning events `PrebuiltWorkloadFinished` and `PrebuiltWorkloadHasAnotherController`.
- Stale: a refused finished prebuilt Workload always stopped the job. The job is not stopped when an admitted slice replaced the finished slice.

### Audit of integration-spark against kueue@0d9e89905

Audit of integration-spark.md against kueue@0d9e89905: 62 claims checked, 5 fixed.

- Wrong: `RestorePodSetsInfo` logs a wrong PodSetInfo count at V(1), not V(2).
- Stale: the quoted webhook message for dynamic allocation changed. It now names both elastic gates and the `kueue.x-k8s.io/elastic-job` annotation.
- Stale: `ValidateRayAndSparkJobUpdates` is GA since v0.21 and locked to `true`, not Beta.
- Stale: the executor Pod watch in `NewReconciler` has no gate on main. The PR #18449 text is now marked as history.
- Stale: the executor `minCount` is the `numExecutors` count since PR #19250, not `minExecutors`. The PR #18064 text is now marked as history.

### Audit of integration-statefulset against kueue@0d9e89905

Audit of integration-statefulset.md against kueue@0d9e89905: 52 claims checked, 11 fixed.

- Stale: the code map links now point to commit `0d9e8990`. `ImplicitlyEnabledFrameworkNames` is at `statefulset_controller.go:51`, not `:44`.
- Wrong: the "Elastic" row said that a replica change updates the Workload. The webhook rejects replica changes except a scale to zero and a scale up from zero.
- Wrong: `ImplicitlyEnabledFrameworkNames: ["pod"]` is set in the integration code. It is not a configuration requirement.
- Wrong: the MultiKueue adapter does not copy status from the worker cluster. When the remote StatefulSet exists, `SyncJob` does nothing.
- Wrong: `managedJobsNamespaceSelector` applies only to StatefulSets without a queue name. A StatefulSet with a queue name is managed in all namespaces.
- Stale: the `reconcileWorkload` signature is now `(ctx, sts, wl)`. The reconciler adopts a legacy Workload that has no owner reference, so the "not exploitable" claim is not confirmed in the code.
- Stale: the legacy-name TODO is `TODO(#17936)`, and `DisableStatefulSetWorkloadNameFallback` controls the fallback.
- Wrong: the TAS builder is `jobframeworktas.NewPodSetTopologyRequest`, not `jobframework.NewPodSetTopologyRequest`.
- Wrong: the Pod-owner index key is `.metadata.ownerReferences[apps.StatefulSet]`, not `metadata.ownerReferences.name`.
- Stale: PR #15412 shipped in v0.21.0. It is not "main only".
- Stale: `statefulset_pod_reconciler.go` no longer exists. `setDefault` in the main reconciler does the Pod defaulting. The queue-change check looks up the legacy name only while the fallback gate is off.

### Audit of manage-jobs-selectively against kueue@0d9e89905

Audit of manage-jobs-selectively.md against kueue@0d9e89905: 34 claims checked, 3 fixed.

- Wrong: the inadmissible-Workload requeue worker matches the Namespace against the ClusterQueue `spec.namespaceSelector`, not against `managedJobsNamespaceSelector`. The section now says so.
- Stale: the 1s batch period of the requeue worker is only the default. The `ConfigurableInadmissibleWorkloadRequeuer` gate (Beta, on since v0.21) makes it configurable.
- Missing gate: the priority class default in the webhook needs the `WorkloadPriorityClassDefaulting` gate (Beta, on since v0.20). The table row now names it.

### Audit of workload-resource-adjustment against kueue@0d9e89905

Audit of workload-resource-adjustment.md against kueue@0d9e89905: 46 claims checked, 5 fixed.

- Stale: `ResolveAdjustmentInputs` reads the RuntimeClass of each PodSet with `runtimeClassName`, also with an explicit `overhead`. The effective overhead is the per-resource maximum of the class and the PodSet values.
- Stale: issue #14965 is closed by the merged PR #14967. The text that said both were open is removed.
- Stale: the pr-17803 backports are not pending. pr-17864 shipped in v0.20.4 and pr-17867 in v0.19.11.
- Wrong: pr-16479 shipped in v0.21.0, not in v0.20.1 / v0.19.8.
- Wrong: the pr-18931 backports were swapped. pr-19256 is release-0.20 (v0.20.8) and pr-19257 is release-0.19 (v0.19.15).

### Audit of queueing-strategy against kueue@0d9e89905

Audit of queueing-strategy.md against kueue@0d9e89905: 32 claims checked, 4 fixed.

- Stale: the line links moved. `baseCompareFunc` is at L870, `queueOrderingFunc` at L906, `RequeueIfNotPresent` at L851, `requeueIfNotPresent` at L552, `GetQueueOrderTimestamp` at L1312. All code links now use commit 0d9e89905.
- Wrong: no function `QueueInadmissibleWorkloads` exists. The page now names `NotifyRetryInadmissible`, which runs `queueInadmissibleWorkloads`.
- Incomplete: the timed retry also applies to the generic requeue reason (`mayNeedDelayedInadmissibleNotify`). The page now names `NotifyRetryInadmissibleAfter`.
- Missing gate: the PreemptionConfig retry and the timed retry need the `ConfigurablePreemptions` gate (Alpha, off by default).

### Audit of admission against kueue@0d9e89905

Audit of admission.md against kueue@0d9e89905: 41 claims checked, 4 fixed.

- Wrong: pr-17041 is not in v0.19.10. Only pr-16630 is. Both are in v0.20.3 (#17455, #17474) and v0.21.0.
- KEP-only: removed the PR state "designed but not merged" for `.integrations.frameworkConfigs[].quotaReleaseStrategy`. It is now marked as a KEP-10076 design that the code does not implement.
- Stale: the heading "Fixes on main (v0.21 dev)" is now "Fixes in v0.21.0". All five fixes are in the v0.21.0 release notes.
- Wrong: a NotFound on the admission write gives a V(3) log line, not a V(3) event.

### Audit of admission-gated-by-annotation against kueue@0d9e89905

Audit of admission-gated-by-annotation.md against kueue@0d9e89905: 32 claims checked, 1 fixed.

- Stale: the reason `PendingEvaluation` after the gate clears needs the `UnadmittedWorkloadsObservability` gate (Beta, on since v0.20). Without it, the reason is `Pending`.
- Moved all code links to commit `0d9e89905`. Updated the line anchors of `PropagateAdmissionGatedByAnnotation` and `UpdateAdmissionGatedBy`.

### Audit of deployment against kueue@0d9e89905

Audit of deployment.md against kueue@0d9e89905: 58 claims checked, 0 fixed.

- All claims are correct at kueue@0d9e89905. No wrong, stale or KEP-only claims.
- Moved all code links from commit `272f3f31d` to commit `0d9e89905`.
- Updated the line ranges that moved: `Makefile` (L416-L430), `cmd/kueue/app/server.go` (L178-L213) and `pkg/util/cert/cert.go` (L63-L132).

### Audit of dynamic-quota-orchestration against kueue@0d9e89905

Audit of dynamic-quota-orchestration.md against kueue@0d9e89905: 92 claims checked, 9 fixed.

- PR #16767: removed "no backport". The cherry-pick PR #18293 is in v0.20.5. The main fix is in v0.21.0.
- PR #17698: removed "no backport". The fix is in v0.20.6 and v0.21.0.
- PR #17709: removed "pending the next patch release". It is in v0.20.4.
- The capacity-limit checks are no longer main-only. They came to release-0.20 in v0.20.5 and v0.20.6.
- Effective quota expiration: the DQO requeues when half the TTL remains before the earliest `expirationTime`, not at that time.
- Effective quota expiration: the DQO watch of ClusterQueues and Cohorts passes generation and `orchestratorRef` changes, not only generation changes.
- Issues #18548 and #18593: removed the "open" state. They are known limitations on main.
- PR #18594 is in v0.21.0. Its backport PR #19978 is in v0.20.10.
- PR #19936 is in v0.20.10. Its cherry-pick PR #20270 is in v0.21.1.
- Updated the code links to commit 0d9e899. The cited lines did not change.

### Audit of borrowing-and-lending against kueue@0d9e89905

Audit of borrowing-and-lending.md against kueue@0d9e89905: 34 claims checked, 6 fixed.

- Reclaim: preemption of borrowers happens only when `reclaimWithinCohort` is not `Never`. The default is `Never`.
- Blocking: issue #1036 is fixed by PR #1039 (2023). The section now reads as history.
- Validation: the webhook `validateLimit` checks both `borrowingLimit` and `lendingLimit`, not only `lendingLimit`.
- pr-13307 backports: "pending the next patch" changed to "shipped in v0.20.4 and v0.19.11"; main released in v0.21.0.
- `LendingLimit` gate: added its stage history from `removed_feature_list.yaml`.
- `PreemptionConfig`: named the feature gate `ConfigurablePreemptions` (Alpha, v0.20).
- Code links moved to the audit commit; all cited lines match.

### Audit of preemption-cost against kueue@0d9e89905

Audit of preemption-cost.md against kueue@0d9e89905: 42 claims checked, 5 fixed.

- Re-evaluation: `podPriorityBoostChanged` detects a boost change only for Workloads with a Pod PriorityClass. For other Workloads, `workload.PriorityChanged` compares the effective priorities.
- Re-evaluation: the delay applies only to the requeue of inadmissible Workloads after a change on an admitted Workload. It is the requeuer batch period (default one second, `ConfigurableInadmissibleWorkloadRequeuer`). A pending Workload is updated in its queue at once.
- Derived Workloads: the copy of the boost to an elastic replacement slice is KEP design. The code builds the new slice from the Job and does not copy the boost.
- PR #19177: "main, milestone v0.21" changed to "released in v0.21.0" (CHANGELOG-0.21).
- `negativeBoost` validation: replaced the branch names with the releases v0.20.10 and v0.21.1.

### Audit of pod-group against kueue@0d9e89905

Audit of pod-group.md against kueue@0d9e89905: 84 claims checked, 4 fixed.

- Pod group users: the DisaggregatedSet integration (gate `DisaggregatedSetIntegration`, Alpha, off) also makes pod groups, one for each slice. Changed "Three users" to "Four users".
- Code map: the DisaggregatedSet integration also enables the Pod integration implicitly (`ImplicitlyEnabledFrameworkNames`).
- Group metadata: the DisaggregatedSet webhook also sets `kueue.x-k8s.io/pod-suspending-parent`.
- TAS: the webhook rejects a bad Pod index label only when `TopologyAwareScheduling` is also on (`validatePodGroupPodIndexLabel`).

### Audit of integration-plain-pod against kueue@0d9e89905

Audit of integration-plain-pod.md against kueue@0d9e89905: 52 claims checked, 7 fixed.

- Implicit enabling: the DisaggregatedSet integration (gate `DisaggregatedSetIntegration`, Alpha) also enables the Pod integration and sets `kueue.x-k8s.io/pod-suspending-parent`. Added to the code map and to webhook step 1.
- Known-owner Pods: the webhook skips a Pod only when an ancestor is a job that Kueue manages (`FindAncestorJobManagedByKueue`), not any object of an enabled integration.
- "When to disable": issue #2481 is a request, not a control. A Pod owned by a disabled integration is managed as a plain Pod.
- MultiKueue status reset: removed the cherry-pick state. PR #17420 shipped in v0.21.0, backport PR #17738 in v0.20.4.
- `PodIntegrationCountSucceededPodsAsReady`: marked that the v0.19 and v0.18 backports are Alpha, off by default.
- `DeploymentJobUIDLabel`: marked that the v0.19 and v0.18 backports are Alpha, off by default. Fixed "previously registered a noop reconciler": the Deployment integration still uses `NewNoopReconcilerFactory`.
- `FailureRecoveryPolicy`: added the stage (Alpha, off by default).

### Audit of admission-fair-sharing against kueue@0d9e89905

Audit of admission-fair-sharing.md against kueue@0d9e89905: 46 claims checked, 3 fixed.

- Sub-milli usage: `MulByFloat` text is now history. PR #19950 removed `MulByFloat`. On main, `afs.Usage.MulFloatRoundDown` rounds down and panics on a non-finite factor.
- Entry-penalty fixes (PR #12786): the `AfsEntryPenalties.Sub` clamp is history. On main, the per-Workload records of `AfsUsageLedger` replace it.
- Known problem (issue #20454): the Workload controller settles the penalty at the AFS anchor (quota reservation by default), not at admission.

### Audit of integrations against kueue@0d9e89905

Audit of integrations.md against kueue@0d9e89905: 48 claims checked, 7 fixed.

- Cross-integration gates: `ValidateRayAndSparkJobUpdates` is GA and locked on since v0.21, not Beta.
- Serving integrations: the PR #16474 fix shipped in v0.20.3, v0.19.10 and v0.21.0. Removed the cherry-pick state.
- Pod-level `WorkloadAnnotation`: PR #15412 is not `main` only. It shipped in v0.21.0.
- Fixes 2026-10-21 to 2026-10-27: the Namespace-cache fix (pr-16982) shipped in v0.20.4 / v0.19.11 / v0.21.0.
- Fixes 2026-10-21 to 2026-10-27: the MultiKueue LeaderWorkerSet fix (pr-16612) shipped in v0.20.4 / v0.19.11 / v0.21.0.
- Fixes 2026-10-21 to 2026-10-27: the single-Pod MultiKueue status fix (pr-17420) shipped in v0.20.4 / v0.21.0.
- Fixes 2026-10-21 to 2026-10-27: the MultiKueue reconnect resync (pr-16175 / pr-17845) shipped in v0.20.4 / v0.19.11 / v0.21.0, also on release-0.19. Replaced the "not in the notes" line.

### Audit of visibility-api against kueue@0d9e89905

Audit of visibility-api.md against kueue@0d9e89905: 41 claims checked, 6 fixed.

- Evolution: `QueueVisibility` was a different feature (`.status.pendingWorkloadsStatus` in the ClusterQueue), not the start of the Visibility API. The Visibility API is `VisibilityOnDemand`.
- Evolution: issue #2256 replaced the ClusterQueue status field, not an "aggregated approach". Added the v0.9, v0.14 and v0.15 steps from the CHANGELOG.
- Evolution: issue #10575 was a flaky test. PR #10672 added the namespace filter to the LocalQueue endpoint.
- Staleness: issue #1555 was a Workload controller bug (fixed by PR #1679), not a periodic snapshot design.
- Removed the cherry-pick state of PR #14411.
- PR #11309 now reads as history (v0.18). Moved three queue-manager code links to the audit commit, because the line numbers changed.

### Audit of unadmitted-workloads-observability against kueue@0d9e89905

Audit of unadmitted-workloads-observability.md against kueue@0d9e89905: 32 claims checked, 3 fixed.

- Deprecated reasons: the API marks `Pending` and `Waiting` as deprecated, not `Inadmissible`. The code still uses `Inadmissible` when the gate is off.
- Log keys: pr-17782 renamed `prevLocalQueue` to `previousLocalQueue`. On main the keys are `localQueue` and `previousLocalQueue`.
- Reason tiers: added a note that the tier list is from the KEP. The workload controller checks the reasons in a different order and does not set `NoMatchingFlavor`.

### Audit of workload-priority against kueue@0d9e89905

Audit of workload-priority.md against kueue@0d9e89905: 42 claims checked, 7 fixed.

- WorkloadPriorityClass sweep: the worker limit is 32 with `HighMaxParallelismWithinReconcile` (Beta, on), not 8. The sweep returns one joined error for each failed `Update`, not a single error.
- Default class missing: `DefaultWorkloadPriorityClassExist` returns `false` and the webhook sets no label. The V(2) log line is not in the code.
- Missing-class recovery: jobs are reconciled again when the class is created (`JobsWatchWorkloadPriorityClasses`, Beta, on; PR #20215 fixed issue #13779).
- LeaderWorkerSet events: removed "until #13820 lands". The create path resolves the class for each component, and the update path one time for all.
- `ManagedJobsNamespaceSelectorAlwaysRespected`: noted that v0.21 removed the gate.
- Issue #14698: removed the "still open" state. PR #14699 proposes a fix.
- `JobsWatchWorkloadPriorityClasses` section: removed the cherry-pick state from the heading and the text. Named PR #20215 as the main change and #20561/#20564 as backports.

### Audit of gang-scheduling against kueue@0d9e89905

Audit of gang-scheduling.md against kueue@0d9e89905: 34 claims checked, 8 fixed.

- Per-Workload annotation override: added the Alpha gate `WorkloadLevelWaitForPodsReady` (0.20, off) to the description and to `maxTimeoutOnWorkload`.
- Replacement Pod case: the quote from issue #2732 now says that `recoveryTimeout` (PR #4301) handles it.
- Integrations: issue #2594 is closed. Each integration implements `GenericJob.PodsReady`.
- AdmissionChecks: the timer does not run while a check is pending. It starts at the `Admitted` transition. Issue #3231 is closed as not planned.
- TAS and `UnhealthyNodes`: issue #10660 is history, fixed by PR #10666.
- WAS gate: no longer "main only". v0.21.0 ships `SchedulerLibraryDeepIntegration`.
- WAS single virtual PodGroup: now reads as history. `NoFit` with `SchedulingSimulationFailed` happens only after the planner tries preemption.
- Virtual PodGroup hierarchy: added the shared leaf PodGroup for a PodSet group with one shared required topology.

### Audit of workload-lifecycle against kueue@0d9e89905

Audit of workload-lifecycle.md against kueue@0d9e89905: 58 claims checked, 4 fixed.

- `Reconcile` order: not each write ends the pass. `pruneOrphanedPreemptionGateStates` and `syncAdmittedCondition` continue after a write. `reconcileRequeueAtUpdate` ends the pass also without a change.
- `Requeued` writers: added `Requeued=False` for single-Pod-owned Workloads (`SkipReassignmentForPodOwnedWorkloads`, Beta, on since 0.19), for owner-less Workloads, and for rejected DRA Workloads.
- Eviction section: added the `SkipReassignmentForPodOwnedWorkloads` exception to `IsRequeuedOnEviction`.
- Line links: `clearAdmissionAfterEviction` is at line 976, `backoffWaitingTimeExpired` at line 475. Moved all code links to commit 0d9e89905.
- Set `x-code-commit` to 0d9e89905562e440c7d9bd2e6c784a57ea82238d.

### Audit of cluster-queue against kueue@0d9e89905

Audit of cluster-queue.md against kueue@0d9e89905: 62 claims checked, 7 fixed.

- Finalizer: the mutating webhook adds `kueue.x-k8s.io/resource-in-use` only on create (`verbs=create`), not on update. The CQ reconciler adds it as a fallback.
- Status `conditions`: the ClusterQueue reconciler sets `EffectiveQuotaActive`, not the DQO.
- Status `effectiveQuotas`: the scheduler does not use it when `EffectiveQuotaActive` is `False`.
- Effective-quota expiration: the condition is set whenever `status.effectiveQuotas` is set, not only with `effectiveQuotasTTLSeconds`.
- `preemption-config-name` annotation: the change to a real field in Beta is a plan, not code.
- `quotaReleaseStrategy`: removed the PR state ("not merged in this batch"). Main has no such field.
- `HoldAndDrain` fix: replaced the backport merge state with the releases (v0.21.0, v0.20.3, v0.19.10). Updated the `QuotaCheckStrategy` gate link to line 1426.
- Set `x-code-commit` to 0d9e89905562e440c7d9bd2e6c784a57ea82238d.

### Audit of security-authn-authz against kueue@0d9e89905

Audit of security-authn-authz.md against kueue@0d9e89905: 44 claims checked, 0 fixed.

- No stale or wrong claims. The code confirms the webhook TLS options, the visibility server delegation, the RBAC manifests, the queue-name update rules, the MultiKueue kubeconfig checks, the KueueViz authorization, the metrics access control and the NetworkPolicies.
- Set `x-code-commit` to 0d9e89905562e440c7d9bd2e6c784a57ea82238d.

### Audit of wait-for-pods-ready against kueue@0d9e89905

Audit of wait-for-pods-ready.md against kueue@0d9e89905: 58 claims checked, 9 fixed.

- `DisableWaitForPodsReady`: the stage is Alpha in 0.19 and 0.20, and Deprecated since 0.21. It is not Alpha on main.
- `blockAdmission`: the `WaitingForPodsReady` reason needs `UnadmittedWorkloadsObservability` (Beta, on). Without the gate, the reason is `Waiting`.
- Annotation migration: the generic job reconciler (`syncMatchingWorkload`) and the LeaderWorkerSet, StatefulSet and DisaggregatedSet reconcilers migrate Workloads. Not only Job, LeaderWorkerSet and StatefulSet.
- Webhook validation: at least one of the two fields must be set. `timeoutSeconds` is optional. Update validation also runs when the object gets a queue-name label.
- `reconcilePodsReadyCondition`: the "No update for PodsReady condition" log is V(5), not V(3).
- `Job.PodsReady`: with `PartialPreemption` the target is also capped at the retained count. SparkApplication also reads the `WithWorkload` option, not only Job.
- Elastic PodsReady fixes: released in v0.20.4 and v0.19.11. They are no longer "pending the next patch releases".
- `PodIntegrationCountSucceededPodsAsReady`: does not apply to serving Pod groups. The release-0.19 and 0.18 picks have the gate as Alpha, off.
- Queue-name re-validation: removed the cherry-pick states. The text now gives the releases (v0.21.1, v0.20.10).

### Audit of kueuectl against kueue@0d9e89905

Audit of kueuectl.md against kueue@0d9e89905: 62 claims checked, 6 fixed.

- Pass-through: the error text is `pass-through commands are not available`, not `pass-through command are not available`.
- `create clusterqueue`: the `\/?[\w\.-]+=` regex is history (PR #16981). On main, `flavorQuotaSpecRegexp` checks only the separators.
- `list pods --for`: the mixed label/annotation fix (PR #17909) is on main. The page now gives the mechanism and removes the "diff was not read" and "no pick to release-0.20" text.
- `list pods --for pod/NAME`: the `PodLabelSelector()` selector is history. On main, the command clears it for Pods.
- Annotation-group scan warning: label-based groups now also print the warning. Only standalone Pods stay silent.
- `delete workload --all`: it pages through all Workloads since PR #16186 (v0.21.0). The "open: first page only" text was stale.

### Audit of fair-sharing against kueue@0d9e89905

Audit of fair-sharing.md against kueue@0d9e89905: 74 claims checked, 6 fixed.

- AlmostLCA: the child of the LCA is a ClusterQueue on each side whose parent is the LCA, not only when both ClusterQueues have the same parent.
- Strategies and AlmostLCA: `AlmostLCA(x, y)` "can be" a Cohort in a deep tree. It is not always a Cohort.
- `+Inf` skip: the preemptor share is the DRS of the preemptor-side AlmostLCA with weight 0, not of "its cohort".
- Nominal claim: `requestedFlavorResources` reads `preemptionCtx.requestedQuota` since PR #18598, not `workloadUsage.Quota.Assigned`.
- pr-13307 backports: removed "pending the next patch release". The fix shipped in v0.20.4 and v0.19.11.
- issue-16529: replaced the issue state "open as of this snapshot" with "known limitation on main".

### Audit of configurable-preemptions against kueue@0d9e89905

Audit of configurable-preemptions.md against kueue@0d9e89905: 62 claims checked, 8 fixed.

- Numeric labels: removed the cherry-pick state "backports pending the next patch".
- Bad rules: `PreemptionEvaluator.Candidates` does not exist. On main, `candidatesFor` collects the build errors and `orderedCandidates` logs them. An invalid label selector can pass CRD validation.
- Follow-ups: issue #16203 is closed. The section no longer says that it is open.
- Timed requeue: the `Generic` requeue reason also arms the delayed retry (`mayNeedDelayedInadmissibleNotify`).
- Timed requeue: the retry time ignores a candidate that another selector of the same rule matched, not of the same trigger.
- PreemptionConfig controller: with `ConfigurablePreemptionLimits`, a label-only update also retries the inadmissible Workloads.
- PreemptionLimit scheduler: `setDeferredFitMessage`, not `processEntry`, sets the deferred message. It has a separate case for limits.
- PreemptionLimit: removed the issue states. Kueue has no metric for limit recomputations (issue #19855).

### Audit of integration-batchjob against kueue@0d9e89905

Audit of integration-batchjob.md against kueue@0d9e89905: 34 claims checked, 3 fixed.

- Elastic parallelism: issue #6161 is closed. The page no longer says that it tracks the flaky tests.
- `max-exec-time-seconds`: the update path does not check only immutability. `validateUpdateForMaxExecTime` validates a changed value on a suspended Job with the creation checks.
- MultiKueue TTL: the worker Job drops `spec.ttlSecondsAfterFinished` only when `MultiKueueBatchJobClearingTTLSecondsAfterFinishedOnWorkerCluster` is on. Added a code citation.

### Audit of multikueue-orchestrated-preemption against kueue@0d9e89905

Audit of multikueue-orchestrated-preemption.md against kueue@0d9e89905: 28 claims checked, 6 fixed.

- Stage banner: removed the wrong claim that issue #9852 plans a timeout Configuration API, and its merge state. Issue #9852 is about an opt-in API for single-cluster preemptions.
- Orchestration step 1: the copy without a gate is for a job with several Workloads that already has a worker cluster (`syncToSingleCluster`), not for an elastic Workload.
- Orchestration step 3: `openNextPreemptionGate` runs only when no reachable remote copy is admitted, not "after it handles an admitted remote".
- Timeout section: the constant is `singleClusterPreemptionTimeout`, not `SingleClusterPreemptionTimeout`.
- Release history of PR #17157: the fix is in v0.20.3, v0.19.10 and v0.21.0 (CHANGELOG).
- Updated the stale code links from commit 272f3f31d to 0d9e89905 (`cloneForCreate` L2020, `openNextPreemptionGate` L1084, `workloadToOpenPreemptionGate` L1961).

### Audit of integration-argo-workflow against kueue@0d9e89905

Audit of integration-argo-workflow.md against kueue@0d9e89905: 16 claims checked, 1 fixed.

- Code map, MultiKueue row: "There is no Workflow-level support" was incomplete. Added the generic MultiKueue external-framework adapter (`MultiKueueAdaptersForCustomJobs`, Beta), which accepts the Argo `Workflow` GVK with `.spec.managedBy` and a prebuilt Workload.

### Audit of performance-and-scale against kueue@0d9e89905

Audit of performance-and-scale.md against kueue@0d9e89905: 42 claims checked, 2 fixed.

- Heading "Known hot spots (open or not merged in this batch)": removed the PR state text.
- Classical preemption candidate pool: replaced the issue state "still open. Not fixed." with "a known limitation on main", cited with issue #14608.

### Audit of debugging-guide against kueue@0d9e89905

Audit of debugging-guide.md against kueue@0d9e89905: 78 claims checked, 14 fixed.

- Root cause 3: the field is `status.admissionChecks`, not `status.admissionCheckStates`.
- Root cause 3: Kueue creates the ProvisioningRequest in the Workload namespace, not in `kueue-system`. The commands use `-n <namespace>`.
- Root cause 5: the TAS example message now uses the real text (`topology "<name>" doesn't allow to fit any of <n> pod(s)`).
- Step 4: main and v0.21 log the scheduler cycle messages at V(3). The old text said "v0.21 dev".
- Step 4: the scheduler has no `Workload is inadmissible` message. The bullet now names `Workload re-queued` with `requeueReason` and `status`.
- Step 4: `Loaded feature gates` is logged at V(1), not V(2).
- Step 4: pr-17782 backports (pr-17828 / pr-17826) are merged. Removed the "pending the next patch" state.
- Step 4: pr-17746 backports shipped in v0.20.4 / v0.19.11. There, per-Workload scheduler messages stay at V(2) unless `LogLevelForSchedulerMainLoop` is on.
- Common pitfalls: a `RunWithPodSetsInfo` error shows as `Reconciler error` of the job controller. `Failed to admit workload` is a scheduler message.
- Metrics table: issue-17356 is fixed by pr-19026 (v0.21.0). It is no longer open.
- Metrics table: pr-17856 is in v0.21.0 and pr-17868 in v0.20.4. Removed the "pending the next patch" state.
- 2026-10 batch: pr-17195 is in v0.21.0, with backports in v0.20.4 / v0.19.11.
- 2026-10 batch: `Discarding preemption targets: strategy verification failed` is logged at V(5), not V(6).
- 2026-10 batch: since pr-17680, the scheduler-library planner (`SchedulerLibraryDeepIntegration`, Alpha since v0.21) handles preemption. `AssignmentError` means an unexpected error.

### Audit of workload against kueue@0d9e89905

Audit of workload.md against kueue@0d9e89905: 74 claims checked, 5 fixed.

- `kueue.x-k8s.io/wait-for-pods-ready`: Kueue does not copy the annotation onto the Workload. It parses it into `spec.waitForPodsReady`, and the job reconciler removes a legacy copy.
- LimitRange section: `maxLimitRequestRatio` is now checked (PR #18931, v0.21.0). The old text read as if main did not check it.
- `minCount`: added the exception that elastic Workloads with `ElasticJobsViaWorkloadSlicesWithPartialReplicaScaleUp` (Alpha) can set it on more than one PodSet.
- PodSet counts: `podSetsCountsAfterReclaim` is now the exported `PodSetsCountsAfterReclaim`.
- Webhook code links: `Default`, `ValidateWorkloadUpdate` and `validateImmutablePodSet` now point to the correct lines at kueue@0d9e89905.

### Audit of dra against kueue@0d9e89905

Audit of dra.md against kueue@0d9e89905: 78 claims checked, 13 fixed.

- Old gate names `DynamicResourceAllocation` and `DRAExtendedResources`: removed on main, not "deprecated and locked". No migration helper exists in the code.
- Code map: the `ResourceSliceCache` and `ExtendedResourceCache` links now point to the correct lines at kueue@0d9e89905.
- `flavorassigner` snippet: `Set` takes `resources.NewAmount(...)`.
- Issue #14563: closed by PR #14822, which keeps the reserved-Workload behaviour as intended. It is a known limitation, not an open issue.
- PodSets that see each other's devices: removed the "all delegated resources" gap. pr-19729 decides each resource separately.
- Preprocessing trigger (issue #14393): marked as history. `NeedsDRAReconcile` reads the effective PodSpecs on main.
- LimitRange DeviceClass events: the backports shipped in v0.20.4 and v0.19.11. Removed "pending the next patch releases".
- CEL pool check: the backports shipped in v0.20.4 and v0.19.11. The log is now `Skipping ResourceSlice pool` at V(5), and `poolInfo.validate` replaced `isComplete`.
- Pool eligibility: invalid pools are logged at V(1), not V(4).
- Requeue at the same generation: Kueue takes the newer `TotalRequests` from the LocalQueue copy.
- Issue #15953: the dedicated reason `DRAResourcesUnresolved` exists on main. Removed "Open".
- pr-16857 Warning event: it shipped in v0.21.0. Removed "Main only" and "next minor release".
- Missing DeviceClass (pr-18809): DeviceClass create and delete requeue all pending Workloads with claim templates, not only Workloads that DRA holds back.

### Audit of integration-jobset against kueue@0d9e89905

Audit of integration-jobset.md against kueue@0d9e89905: 31 claims checked, 1 fixed.

- Restore guard: the pod set count mismatch log is at V(1), not V(2). PR #19138 changed the level. The PR #13114 level stays as history.

### Audit of testing-integration against kueue@0d9e89905

Audit of testing-integration.md against kueue@0d9e89905: 58 claims checked, 3 fixed.

- Suite skeleton: `resume_test.go` no longer uses `ginkgo.Ordered`, `ginkgo.ContinueOnFailure` or `ginkgo.DescribeTable`. The skeleton now shows one `ginkgo.It` with `ginkgo.By` steps and a namespace for each spec.
- `Ordered` conventions: the kueuectl suites do not use `Ordered`. The two single-cluster `Ordered` containers on main are "Job partial preemption" and the SparkApplication partial scale-up suite.
- Cluster-scoped fixtures: the kueuectl pass-through suite is not a table. It has one `ginkgo.It` for each kind, with a `DeferCleanup` that calls `behavioral.ExpectObjectToBeDeleted`.

### Audit of labels-and-annotations against kueue@0d9e89905

Audit of labels-and-annotations.md against kueue@0d9e89905: 125 claims checked, 9 fixed.

- `capacity-buffer-admission-check` and `capacity-buffer-podset`: the constants moved to lines 65 and 67 of `capacitybuffer/controller.go`.
- `capacity-buffer-gated`: the CapacityBuffer controller sets it as a `PodSetUpdate`. The job reconciler reads it and adds the gate. The page had these roles reversed.
- `pod-suspending-parent`: the Deployment, StatefulSet, LWS and DisaggregatedSet webhooks set it. The LWS reconciler does not. The Pod webhook also reads it.
- `podset-group-name`: only the user sets it. The LWS, MPIJob and DisaggregatedSet webhooks validate it; they do not set it.
- `elastic-job` scheduling gate: the elastic job ungater removes it, not the job reconciler. The Job, RayCluster, RayService and SparkApplication webhooks add it.
- `managed` label: the LWS and DisaggregatedSet reconcilers also set it on Pods.
- `getPodSetsInfoFromStatus` is now at `reconciler.go:2573`.
- Added the stages of eight feature gates that had no stage.
- Moved all code links to kueue@0d9e8990 after a check of each line.

### Audit of security-supply-chain against kueue@0d9e89905

Audit of security-supply-chain.md against kueue@0d9e89905: 27 claims checked, 4 fixed.

- CWE-295: MultiKueue already rejects kubeconfigs with `insecure-skip-tls-verify: true` (`validateKubeconfig`, reason `InsecureKubeConfig`). The page said that it "should".
- SBOM and OpenVEX: the `create-draft-release` job runs the `generate-sbom` and `generate-openvex` actions. `sbom.yaml` and `openvex.yaml` are manual `workflow_dispatch` workflows. The OpenVEX file is `kueue.vex.json`.
- File modes: `pkg/` and `cmd/` have `os.WriteFile` calls only in `_test.go` files.
- `sync-dependabot.yaml`: since PR #17981, a read-only `generate` job runs the PR code, and a git-only `push` job with `contents: write` checks a file allowlist and pushes. Also added the title condition, and noted that the concurrency group is on the `generate` job.

### Audit of admission-check against kueue@0d9e89905

Audit of admission-check.md against kueue@0d9e89905: 48 claims checked, 2 fixed.

- Check-applied updates: MultiKueue does not use `podSetUpdates`. The job reconciler adds the worker Pod label. ProvisioningRequest adds annotations and node selectors from `ProvisioningClassDetails`, not node affinity.
- Lifecycle, Admit step: `SyncAdmittedCondition` also waits until no TAS topology assignment is pending.

### Audit of integration-leaderworkerset against kueue@0d9e89905

Audit of integration-leaderworkerset.md against kueue@0d9e89905: 46 claims checked, 13 fixed.

- Code map: the implicit `pod` integration link pointed to line 55. The correct line is 62. Code links now use commit `0d9e8990`.
- Code map and queue-name backfill: `setDefault` sets the queue name only on gated Pods.
- Strict PodSpec equality: the tolerations part is history. With `AllowAddingPodTemplateTolerations` (Beta, on since v0.21), the webhook accepts new tolerations.
- `WorkloadAnnotation`: `wasSimulator.TrackPod` does not exist. The text now names `Cache.TrackPod` in `pkg/cache/scheduler/cache.go`.
- Empty PodGroups: issue #15570 is closed. It is no longer in the list of open limits.
- maxSurge: the Kueue LWS webhook does not validate `maxSurge`. The claim about the LWS project webhook is marked as not confirmed in the Kueue code.
- LWS v1.0.0: "main vendors v1.0.0" is now history. Main has v1.1.0.
- Missing WorkloadPriorityClass: the update path resolves the class once for all group Workloads since PR #13904. Only the create path resolves it per new group Workload.
- MultiKueue: the adapter also implements `MultiKueueLocalJobWatcher`.
- Container changes: added the `AllowMutatingContainersWhenEffectiveRequestsDontChange` (Beta, v0.21) and `MultiKueueRemoteSpecSync` (Beta, v0.20) gates.
- groupIdentity Hash: the restored `default` label is the queue-name label, not a priority label.
- `AlreadyExists`: the shared `workload.Create` helper handles it on main. "Open" changed to a known limitation with its issue.
- Workload creation errors: removed the PR states ("Still open (not shipped)"). The limitations now cite their issues, and the PRs only "propose a fix".

### Audit of integration-appwrapper against kueue@0d9e89905

Audit of integration-appwrapper.md against kueue@0d9e89905: 24 claims checked, 4 fixed.

- Version pin: "Kueue v0.18.0 ships against AppWrapper v1.2.1" had no release proof. The text now says as history that PR #10898 (milestone v0.18) updated main to v1.2.1. The dependency list is marked as the PR description.
- Lifecycle: the PodSetInfos list now includes scheduling gates. `RunWithPodSetsInfo` copies them too.
- MultiKueue: `CanDefaultManagedBy` also needs an empty `spec.managedBy` or the AppWrapper controller name. The gate stage (Beta) is added.
- PodSets: the TAS annotations apply only with the `TopologyAwareScheduling` gate (Beta). Code links now use commit `0d9e8990`; the line numbers did not change.

### Audit of review-practices against kueue@0d9e89905

Audit of review-practices.md against kueue@0d9e89905: 28 claims checked, 2 fixed.

- `cmd/experimental/skills/OWNERS`: the text implied extra reviewers only. The file gives approval to `agent-approvers` and review to `agent-reviewers`.
- `hack/make/verify.mk` footnote: the line anchors were stale. They now point to `_ci_lint_recipe`, `_lint_api_recipe` and the `ci-lint` and `lint-api` targets at the audited commit.

### Audit of integration-rayjob against kueue@0d9e89905

Audit of integration-rayjob.md against kueue@0d9e89905: 48 claims checked, 5 fixed.

- `ValidateRayAndSparkJobUpdates`: changed "Beta and enabled by default" to GA and locked to `true` since 0.21. The Beta stage is now history.
- Partial scale-up: `MinCount` is `effectiveWorkerCount` of each group, and `minReplicas` is not necessary. The old `minReplicas` text is now history of PR #14909.
- `RestorePodSetsInfo`: the skip log is at V(1), not V(2).
- Elastic topology check: the shared helper is `raycluster.ValidateElasticJobTopologyRequest`, which calls `jobframeworktas.ValidateElasticJobTopologyRequest`. There is no `jobframework.ValidateElasticJobTopologyRequest`.
- MultiKueue section: RayService also registers a MultiKueue adapter from the shared `ray.NewMKAdapter`, not only RayJob and RayCluster.

### Audit of experimental-tools against kueue@0d9e89905

Audit of experimental-tools against kueue@0d9e89905: 48 claims checked, 3 fixed.

- [experimental-tools](experimental-tools.md): the priority booster config field is `timeSharing.interval`, not `timeSharingWindow`. The negative boost is `-timeSharing.negativeBoost`.
- [experimental-tools](experimental-tools.md): added a note that `kueue-populator` and `kueue-priority-booster` have no own `go.mod`. They build from the root module, which differs from the README rule.
- [experimental-tools](experimental-tools.md): moved all code links to kueue@0d9e89905 and corrected the line numbers in `Makefile`, `test.mk`, `verify.mk`, `kube_features.go` and the populator controller.

### Audit of cache-architecture against kueue@a3b839e52

Audit of cache-architecture against kueue@a3b839e52: 70 claims checked, 7 fixed.

- [cache-architecture](cache-architecture.md): the Workload `Reconcile` also fills the queue manager, after a backoff ends and for DRA-preprocessed Workloads. The page said that it does not.
- [cache-architecture](cache-architecture.md): the Cohort event handler logs "Skipped the queue manager update" at V(3), not V(2).
- [cache-architecture](cache-architecture.md): the Cohort `Update` handler also updates the cache when the effective quota state changes under `DynamicQuotaOrchestration`.
- [cache-architecture](cache-architecture.md): heap order: with Admission Fair Sharing, the LocalQueue usage check comes before the sticky preemptor check.
- [cache-architecture](cache-architecture.md): heap order: the queue-order timestamp also uses the eviction time after an AdmissionCheck eviction, and the preemption time when `PrioritySortingWithinCohort` is off.
- [cache-architecture](cache-architecture.md): requeue: a Workload of the inadmissible column goes back to the active heap when an inadmissible requeue ran after the last pop, or when its flavor scan has pending flavors.
- [cache-architecture](cache-architecture.md): elastic slices: the slice tracker runs only with `ElasticJobsViaWorkloadSlices`, and TAS slices are not in a chain.

### Audit of architecture against kueue@a3b839e52

Audit of architecture against kueue@a3b839e52: 46 claims checked, 4 fixed.

- [architecture](architecture.md): the LocalQueue status has Workload counts and `flavorsReservation` and `flavorsUsage` of its own Workloads, not the flavors of its ClusterQueue. The LocalQueue controller also watches ClusterQueues and Workload updates.
- [architecture](architecture.md): PR #16312 (Helm structured overrides) shipped in v0.21.0. It is not "main only".
- [architecture](architecture.md): the chart notes also warn on an upgrade when the manager image tag is different from the chart version. The notes do not warn only for ignored configuration.
- [architecture](architecture.md): the Cohort and ClusterQueue status write fix (#18205) shipped in v0.19.13 (#18682), not v0.19.12.

### Audit of code-quality against kueue@a3b839e52

Audit of code-quality against kueue@a3b839e52: 38 claims checked, 1 fixed.

- [code-quality](code-quality.md): the golangci-lint pin in `hack/tools/go.mod` is v2.16.0 on main (PR #21111), not v2.15.0. The v2.14.0 and v2.15.0 text stays as history.

### Audit of testing-e2e against kueue@a3b839e52

Audit of testing-e2e against kueue@a3b839e52: 74 claims checked, 12 fixed.

- [testing-e2e](testing-e2e.md): the HA specs (`feature:ha`) are in `test/e2e/sequential/baseline/`, not in the singlecluster baseline suite. The baseline row lists the areas that the specs use.
- [testing-e2e](testing-e2e.md): `test-tas-e2e-deepintegration` runs all of `test/e2e/singlecluster/tasapi/` with the label filter `feature:was-deepintegration`. A `deepintegration` subfolder alone is not the target.
- [testing-e2e](testing-e2e.md): the list of targets that depend on `helm` now has `test-multikueue-e2e-extended` (and `-shard-0`) and `test-e2e-dra-tas`. `test-e2e-multikueue-dra-helm` gets `helm` through its parent target.
- [testing-e2e](testing-e2e.md): `test-e2e-was-deep-tas-extended` and its shards also enable `GenericWorkload=true`.
- [testing-e2e](testing-e2e.md): the singlecluster baseline taxonomy comment lists `certs` and `ha`, but no spec in that folder uses them. The page now names the labels that the specs use.
- [testing-e2e](testing-e2e.md): the sequential baseline taxonomy comment lists `certs` and `reconcile`, but no spec uses them. The page now names the labels that the specs use.
- [testing-e2e](testing-e2e.md): `e2e-test.sh` runs all compiled `*.test` binaries under the target folder. `e2e-multikueue-test.sh` is no longer unchanged: it compiles in the background to warm the cache, then runs `ginkgo run` from source.
- [testing-e2e](testing-e2e.md): the dev-mode operator install skips only when the installed version is the requested version. It installs again when the version is different.
- [testing-e2e](testing-e2e.md): the MultiKueue `ginkgo run --junit-report` command is history. The current command has no JUnit report.
- [testing-e2e](testing-e2e.md): only the `test-multikueue-e2e-extended*` targets export operator versions from `deps.mk`. The baseline target exports none.
- [testing-e2e](testing-e2e.md): `WaitForKueueAvailability` calls `WaitForWebhookDataPath`, then waits for leader election and the garbage collector. It does not end with it.
- [testing-e2e](testing-e2e.md): the `baseline` and `extended` e2e configs run 1 Kueue replica, not 2. The site guide says 2; the code differs. The `kueue@` commits in the "does not exist" notes now name a3b839e52.

### Audit of workload-aware-scheduling against kueue@a3b839e52

Audit of workload-aware-scheduling against kueue@a3b839e52: 62 claims checked, 9 fixed.

- [workload-aware-scheduling](workload-aware-scheduling.md): the shallow planner uses `Snapshot.ShallowSimulator` and the deep planner uses `Snapshot.DeepSimulator`. `Snapshot.SchedulerSimulator` does not exist.
- [workload-aware-scheduling](workload-aware-scheduling.md): `Cache.setupTAS` makes a simulator only for a planner that an active, TAS-using ClusterQueue selects. The gate alone does not make it. The DRA checker wraps each simulator that exists.
- [workload-aware-scheduling](workload-aware-scheduling.md): `SchedulerLibraryIntegration` builds the simulator factory, not the simulator of each cycle.
- [workload-aware-scheduling](workload-aware-scheduling.md): no test builds with `exclude_scheduler_library`. The WAS test files have `!exclude_scheduler_library`, so a build with the tag skips them.
- [workload-aware-scheduling](workload-aware-scheduling.md): with the shallow gate, the TAS snapshot still skips unschedulable and not-Ready nodes, unless the lowest topology level is the hostname.
- [workload-aware-scheduling](workload-aware-scheduling.md): committed victims: the simulator option `WithCommittedPreemptionVictims` is on main since PR #17677. Only tests use it. The planner does not use it.
- [workload-aware-scheduling](workload-aware-scheduling.md): the deep planner does not lower a Workload to `Preempt` and does not search for preemption when the Workload has unhealthy nodes.
- [workload-aware-scheduling](workload-aware-scheduling.md): removed the PR and issue states ("open"). Marked the release-0.21 guard of PR #20967 as release-only.
- [workload-aware-scheduling](workload-aware-scheduling.md): moved the code links to kueue@a3b839e52 and corrected the moved line numbers (feature gates, `setupTAS`, `SimulatePodRemoval`, `wasPlanner.Plan`, Pod usage reconciler).

### Audit of security against kueue@a3b839e52

Audit of security against kueue@a3b839e52: 32 claims checked, 7 fixed.

- [security](security.md): the controller ClusterRole gives full `update`, `patch` and `delete` on integrated job kinds and Pods, not only `.spec.suspend`.
- [security](security.md): Kueue does not limit the webhook port to the API server. The opt-in NetworkPolicy limits ports, not peers.
- [security](security.md): the manager HTTP endpoints also include the health probes and the optional pprof listener.
- [security](security.md): added the stage of `ValidateRayAndSparkJobUpdates` (GA, locked since 0.21).
- [security](security.md): MultiKueue allows an exec plugin for a `clusterProfileRef` source.
- [security](security.md): MultiKueue already validates the `server` host syntax (IP or DNS-1123 name). It does not block internal addresses.
- [security](security.md): replaced "needs verification" with the code fact: the MultiKueue kubeconfig Secret comes only from the Kueue configuration namespace.

### Audit of metrics against kueue@a3b839e52

Audit of metrics against kueue@a3b839e52: 112 claims checked, 9 fixed.

- [metrics](metrics.md): the Kueue controller manager sets the `Admitted` `LastTransitionTime` that `kueue_pod_scheduling_gate_removal_seconds` uses, not the API server.
- [metrics](metrics.md): `ClusterQueue.PendingBreakdown()` returns the pending trackers. `ClusterQueue.Pending()` returns two ints and is used without Workload-sourced labels.
- [metrics](metrics.md): `workload.TotalExecutionTime` is in `pkg/workload/finish.go`. The footnote now cites that file.
- [metrics](metrics.md): the LocalQueue execution-time histogram goes through `Cache.RecordLocalQueueMetricsForWorkload`. `ShouldExposeLocalQueueMetricsForWorkload` does not exist.
- [metrics](metrics.md): the LocalQueue label change plus `spec.stopPolicy` gap (issue #17356) is history. PR #19026 fixed it.
- [metrics](metrics.md): issue #17432 (client-certificate authentication) was closed as not planned. It is not an open proposal.
- [metrics](metrics.md): removed the state of PR #18565 ("still open"). The text now says that the PR proposes to restore `multikueue_cluster_status`.
- [metrics](metrics.md): removed the "Open:" state of PR #20728.
- [metrics](metrics.md): the admission-check wait-time fix on the TAS second pass shipped in v0.21.1 (#20760) and v0.20.10 (#20761). Removed the cherry-pick state.

### Audit of dashboard against kueue@a3b839e52

Audit of dashboard against kueue@a3b839e52: 64 claims checked, 4 fixed.

- [dashboard](dashboard.md): the dashboard Pod index also matches Pods by the `kueue.x-k8s.io/prebuilt-workload-name` annotation or label, before the pod-group name (`podWorkloadName`).
- [dashboard](dashboard.md): the `kueueviz-reviewers` alias on main lists danylott and mykysha. The alias no longer has akram.
- [dashboard](dashboard.md): `cmd/kueueviz/OWNERS` and `test/e2e/kueueviz/OWNERS` list the `kueueviz-reviewers` alias, not the names `akram` and `danylott`.
- [dashboard](dashboard.md): removed the stale "Still open" text. PR #17538 fixed Pod Sets Count on main. Issue #17531 stays as a known limitation, and PR #17535 proposes a fix.

### Audit of scheduler-internals against kueue@a3b839e52

Audit of scheduler-internals against kueue@a3b839e52: 112 claims checked, 13 fixed.

- [scheduler-internals](scheduler-internals.md): the code walk-through links now use commit `a3b839e5`. Six line numbers changed (`Snapshot`, `Manager.heads`, `RequeueIfNotPresent`, `FlavorAssignmentMode`, `FlavorAssigner`, `Preemptor`).
- [scheduler-internals](scheduler-internals.md): `ClusterQueue.Pop` records the inflight Workload. `takePopped` only removes the LocalQueue copy.
- [scheduler-internals](scheduler-internals.md): after a snapshot error, a second-pass head goes back to the second-pass queue. Only the other heads get `SnapshotFailed`.
- [scheduler-internals](scheduler-internals.md): only `SchedulerLibraryDeepIntegration` reads the planner annotation. With only `SchedulerLibraryIntegration`, each ClusterQueue uses `KubeSchedulerShallowIntegration`.
- [scheduler-internals](scheduler-internals.md): the timed retry also needs a successful requeue. The function is the package function `qcache.NotifyRetryInadmissibleAfter`, and it also applies to the generic reason.
- [scheduler-internals](scheduler-internals.md): the second-pass seed is the scheduler's second pass (TAS on, `newPodSetAssignment`), not two passes of `assignFlavors`.
- [scheduler-internals](scheduler-internals.md): pr-17665 / pr-17685 shipped in v0.20.4 / v0.19.11.
- [scheduler-internals](scheduler-internals.md): pr-17682 / pr-17688 shipped in v0.20.4 / v0.19.11.
- [scheduler-internals](scheduler-internals.md): pr-17835 / pr-17839 shipped in v0.20.4 / v0.19.11.
- [scheduler-internals](scheduler-internals.md): issue #14681 is closed by PR #14815 (one `newHead` for second-pass and ClusterQueue heads).
- [scheduler-internals](scheduler-internals.md): issue #14604 is closed by PR #14958 (`Info.Update` reuses the hash).
- [scheduler-internals](scheduler-internals.md): issue #16266 is closed by PR #17052.
- [scheduler-internals](scheduler-internals.md): the inflight map now serves the `FairSharingRefill` mid-cycle pop (`Manager.PopFrom`). Removed the issue state.

### Audit of testing against kueue@a3b839e52

Audit of testing against kueue@a3b839e52: 64 claims checked, 7 fixed.

- [testing](testing.md): `setup-e2e-env` does not install a `kustomize` tool. The make targets use `kubectl kustomize`.
- [testing](testing.md): only the `junit`, `cover` and `race` files of a unit shard have the `-shard-<n>` suffix. `filtered.cov` and `filtered.html` have no suffix.
- [testing](testing.md): `test-e2e-kueueviz` uses `hack/testing/e2e-kueueviz-backend.sh`, not `e2e-test.sh` or `e2e-multikueue-test.sh`.
- [testing](testing.md): the DRA targets are `test-e2e-dra-counter`, `test-e2e-dra-capacity` and `test-e2e-dra-tas`, not suffixes of `test-e2e-dra-baseline`.
- [testing](testing.md): the e2e extended taxonomy comment in `test.mk` leaves out `capacitybuffer` and `disaggregatedset`. The text said that it lists "the first eight".
- [testing](testing.md): the `test-reviewers` alias now also has ekam-walia and henry3260 (PR #19455, PR #19556).
- [testing](testing.md): the golangci-lint pin in `hack/tools/go.mod` is now v2.16.0 (PR #21111).

### Audit of elastic-jobs against kueue@a3b839e52 (second pass)

Audit of elastic-jobs against kueue@a3b839e52: 62 claims checked, 3 fixed.

- [elastic-jobs](elastic-jobs.md): the call of `replaceWorkloadSlice` in `admit` now shows the arguments at the fixed commit. It runs after `patchWorkloadAdmission` succeeds.
- [elastic-jobs](elastic-jobs.md): the `mustGrow` check applies only when the replaced slice is admitted. The text said "while the replaced slice still holds quota", which was the PR #15776 behaviour.
- [elastic-jobs](elastic-jobs.md): `getPreviousTopologyAssignment` has no zero-count or gate check. It returns the stored assignment of the replaced PodSet.

### Audit of concurrent-admission against kueue@a3b839e52

Audit of concurrent-admission against kueue@a3b839e52: 96 claims checked, 6 fixed.

- [concurrent-admission](concurrent-admission.md): a Variant has no `AdmissionConstraints` field. The `workload-allowed-resource-flavors` annotation names its one flavor. The field is a KEP alternative only.
- [concurrent-admission](concurrent-admission.md): `syncVariantEvictionStatus` acts on an evicted Variant that still has a quota reservation, not only on an admitted Variant. It stops the reconcile after it evicts the Parent.
- [concurrent-admission](concurrent-admission.md): `firstCandidateVariant` skips Variants with an open gate, and picks no Variant when a more favorable Variant is not evaluated yet.
- [concurrent-admission](concurrent-admission.md): the pr-17144 backports are in v0.20.3 and v0.19.10 (from the CHANGELOGs). The page gave merge dates only.
- [concurrent-admission](concurrent-admission.md): the pr-17176 pick pr-20180 is in v0.20.10, and pr-17176 is in v0.21.0. The page gave a merge date.
- [concurrent-admission](concurrent-admission.md): the issue #19794 limitation no longer gives an issue state. It names PR #20727 as the proposed fix.

### Audit of topology-aware-scheduling against kueue@a3b839e52

Audit of topology-aware-scheduling against kueue@a3b839e52: 152 claims checked, 11 fixed.

- [topology-aware-scheduling](topology-aware-scheduling.md): with `SchedulerLibraryIntegration` off, the node cache deletes unschedulable or NotReady nodes. The page said that the cache always keeps them (errata 2026-12-12-topology-aware-scheduling-node-cache-gate-off-deletes).
- [topology-aware-scheduling](topology-aware-scheduling.md): `setupTAS` returns early when no active TAS ClusterQueue uses a scheduler-library planner (`needsSimulator`) and `KueueDRADeviceFeasibility` is off. The page named the `SchedulerLibraryIntegration` gate.
- [topology-aware-scheduling](topology-aware-scheduling.md): `sortedDomainsWithLeader` does not exist. `sortedDomains` calls `sortedDomainsWithAncestorTieBreak` for all obligations.
- [topology-aware-scheduling](topology-aware-scheduling.md): the 30 s NotReady heuristic with `TASReplaceNodeOnPodTermination` is KEP design only. The node controller checks the Pods on the node and has no timer.
- [topology-aware-scheduling](topology-aware-scheduling.md): the pr-20699 text now says that PR #20740 later moved the reservation index from `tasCache` to `nonTasUsageCache`.
- [topology-aware-scheduling](topology-aware-scheduling.md): six "pending the next patch releases" or merge-state notes now give the releases from the CHANGELOGs: v0.20.4 / v0.19.11 (pr-17460, Kubeflow/MPIJob/TrainJob offset default, pr-17640, pr-17579 and pr-17398), v0.20.8 / v0.19.15 (pr-18982), v0.20.10 (PR #20190).
- [topology-aware-scheduling](topology-aware-scheduling.md): set `x-code-commit` to a3b839e52.

### Audit of multikueue against kueue@a3b839e52

Audit of multikueue against kueue@a3b839e52: 64 claims checked, 2 fixed.

- [multikueue](multikueue.md): the reconnect "State" paragraph called `connState` an enum that stays `connecting`. It is a `connectionState` struct with `connected` and `disconnectedSince`, and it stays disconnected across failures (errata 2026-12-12-multikueue-connstate-is-struct).
- [multikueue](multikueue.md): the worker example is `site/static/examples/multikueue/worker-setup.yaml`, not `examples/multikueue/worker-setup.yaml`. The source and footnote now link the correct file.
- [multikueue](multikueue.md): checked, no change: PR #17743 (pod group reset, gated Pods inactive in `PodActivity`) and PR #17483 (`ClearMultiKueueClusterMetrics` in `stopAndRemoveCluster`) match main.

### Audit of kueue-overview against kueue@a3b839e52

Audit of kueue-overview against kueue@a3b839e52: 52 claims checked, 1 fixed.

- [kueue-overview](kueue-overview.md): the "not a cluster autoscaler" line cited PR #7673. That PR is about the `Requeued` condition and is not about ProvisioningRequest. The line now cites the ProvisioningRequest controller code.

### Audit of build-system against kueue@a3b839e52

Audit of build-system against kueue@a3b839e52: 74 claims checked, 8 fixed.

- [build-system](build-system.md): `RELEASE_VERSION` is `v0.21.1` on main, not `v0.21.0`.
- [build-system](build-system.md): the golangci-lint pin is v2.16.0, not v2.15.0. The source is now `hack/tools/go.mod`.
- [build-system](build-system.md): the ginkgo pin is v2.36.0, not v2.35.0.
- [build-system](build-system.md): the hugo pin is v0.172.0, not v0.171.1.
- [build-system](build-system.md): the helm pin is v4.3.3, not v4.3.2.
- [build-system](build-system.md): `install.py` checks the SHA256 against the upstream checksum file. `data.json` names that file. It does not hold the SHA256 values.
- [build-system](build-system.md): `helm-chart-push` pushes to `HELM_CHART_REPO`. Its default is the staging registry with `/charts`, and `IMAGE_REGISTRY` does not change it.
- [build-system](build-system.md): the `Makefile` and `verify.mk` line ranges had moved. All code links now point to `a3b839e52`.

### Audit of provisioning-request against kueue@a3b839e52

Audit of provisioning-request against kueue@a3b839e52: 62 claims checked, 3 fixed.

- [provisioning-request](provisioning-request.md): `createProvisioningRequest` returns the new request, not the PodTemplates. `ensurePodTemplates` returns the PodTemplates for the ownership transfer.
- [provisioning-request](provisioning-request.md): the code map and the inline code links had stale line numbers. They now point to `a3b839e52`. The `SetupWithManager` link points to the `Owns` line.
- [provisioning-request](provisioning-request.md): the `CapacityBufferName` link had a wrong line range (`L736-L744`, not `L736-L750`).
- [provisioning-request](provisioning-request.md): the lint finding for PR #14408 (now merged) needs no change. The page already gives the behaviour of main, and the code at `podSetUpdates` confirms it.

### Audit of release-process against kueue@a3b839e52

Audit of release-process against kueue@a3b839e52: 48 claims checked, 3 fixed.

- [release-process](release-process.md): `image-pushing-postsubmit` runs its five targets with `make -j2`, not all at the same time.
- [release-process](release-process.md): `verify-git-tag` also accepts `vX.Y.Z-devel`, `git describe` suffixes and `-dirty`. The page now gives the regex.
- [release-process](release-process.md): the v0.20.10 changelog lists the DQO handoff backport (#19978), which the v0.20.9 changelog does not list. Issue #20099 (v0.21.1) is closed, and the page already says so.

### Audit of feature-gates against kueue@a3b839e52

Audit of feature-gates against kueue@a3b839e52: 214 claims checked, 6 fixed.

- [feature-gates](feature-gates.md): Fair Sharing has no feature gate. The `fairSharing` Configuration field enables it (errata `2026-12-12-feature-gates-fairsharing-not-a-gate`).
- [feature-gates](feature-gates.md): `borrowWithinCohort` is a ClusterQueue field, not a gate. The PR state of PR #10211 is removed (errata `2026-12-12-feature-gates-borrowwithincohort-not-a-gate`).
- [feature-gates](feature-gates.md): AdmissionCheck retries have no Configuration switch, and `AdmissionCheckRetry` is not an API type. A controller sets `requeueAfterSeconds`.
- [feature-gates](feature-gates.md): removed the open and on-hold state of PR #18179 (`PrioritySortingWithinCohort` GA).
- [feature-gates](feature-gates.md): the `to` field of `removed_feature_list.yaml` is not always the last version. Five gates with `to: "0.20"` are not in `v0.20.0`.
- [feature-gates](feature-gates.md): the removed-gates table gives 0.19 as the last version of those five gates.

### Audit of preemption against kueue@a3b839e52

Audit of preemption against kueue@a3b839e52: 71 claims checked, 8 fixed.

- [preemption](preemption.md): the `PartialPreemption` shrink floor is `partialPreemption.minRetainedCount`, not `minCount` (errata `2026-12-11-preemption-partial-shrink-floor`).
- [preemption](preemption.md): issue #10131 is history. PR #19658 breaks a highest-DRS tie between ClusterQueues and Cohorts by the candidates ordering (errata `2026-12-12-preemption-fair-sharing-cohort-tie-fixed`).
- [preemption](preemption.md): `PrioritySortingWithinCohort` orders the classical scheduling heads by priority. It does not control a preemption path. Issue #2821 is history.
- [preemption](preemption.md): the flow diagram showed `NoCandidates` as mode `NoFit`. The code maps it to `noPreemptionCandidates` with assignment mode `Preempt`.
- [preemption](preemption.md): the WAS planner does not call `GetTargetsWithStrategy`. It gives each strategy to its Pod simulator.
- [preemption](preemption.md): the AFS merge of the uncached iterator takes the head that comes first in `CandidatesOrdering`. The ClusterQueue name only breaks ties.
- [preemption](preemption.md): the second fair-sharing strategy can select a ClusterQueue again in the `PartialPreemption` shrink pass.
- [preemption](preemption.md): removed PR and cherry-pick states. PR #10211 was closed without a merge. Backports pr-17798, pr-17851, pr-17835 and pr-17839 shipped in v0.20.4 / v0.19.11.

### Audit of concurrent-admission against kueue@a3b839e52

Audit of concurrent-admission against kueue@a3b839e52: 62 claims checked, 5 fixed.

- [concurrent-admission](concurrent-admission.md): with `lastAcceptableFlavorName` set, an unresolvable Variant flavor blocks the migration. It does not allow it (errata `2026-12-12-concurrent-admission-unresolvable-flavor-blocks-migration`).
- [concurrent-admission](concurrent-admission.md): `SchedulingEquivalenceHashing` is Beta since v0.17 with the default off. PR #11097 only turned the default on in v0.18 (errata `2026-12-12-concurrent-admission-equivalence-hashing-beta-0-17`).
- [concurrent-admission](concurrent-admission.md): `cleanupParentAndVariants` deletes the Variants and does not deactivate them. It moves the admission of an admitted Variant to a Parent that is not admitted (errata `2026-12-12-concurrent-admission-policy-removed-deletes-variants`).
- [concurrent-admission](concurrent-admission.md): the log message of the removed-flavor eviction (pr-17144) is V(3) "Evicted parent because its admitted flavor is no longer in the ClusterQueue".
- [concurrent-admission](concurrent-admission.md): the Variant lifecycle events are Kubernetes Events. They do not show in metrics.

### Audit of elastic-jobs against kueue@a3b839e52

Audit of elastic-jobs against kueue@a3b839e52: 58 claims checked, 11 fixed.

- [elastic-jobs](elastic-jobs.md): the elastic scheduling gate goes on the Pod templates of `batch/v1` Job, RayCluster, RayService and the SparkApplication executors. Plain Pods are not an elastic kind. A Job still uses `.spec.suspend` (errata `2026-12-12-elastic-jobs-scheduling-gate-kinds`).
- [elastic-jobs](elastic-jobs.md): in the residual window, the cache charges only the covering slice of a non-TAS chain (PR #18397). The sum stays only for TAS slices and slices that each charge more of some resource (errata `2026-12-12-elastic-jobs-residual-window-charged-once`).
- [elastic-jobs](elastic-jobs.md): `waitForPodsReady` is a cluster-wide Configuration setting, not a ClusterQueue setting. Added the per-job override with `WorkloadLevelWaitForPodsReady` (Alpha) (errata `2026-12-12-elastic-jobs-waitforpodsready-not-per-cq`).
- [elastic-jobs](elastic-jobs.md): `normalizeActiveSlices` counts only replacements that are not evicted, and deletes a pending replacement when the admitted slice has a pending partial-preemption request.
- [elastic-jobs](elastic-jobs.md): the PR #11327 history notes that an evicted slice now gets `WorkloadSliceReplaced` when a slice that is not evicted replaces it.
- [elastic-jobs](elastic-jobs.md): the TAS preemption backports #17792 / #17797 shipped in v0.20.4 / v0.19.11. The text "pending the next patch releases" is removed.
- [elastic-jobs](elastic-jobs.md): the PodsReady backports shipped in v0.20.4 / v0.19.11. The text "pending the next patch releases" is removed.
- [elastic-jobs](elastic-jobs.md): the scheduling-equivalence backports #17682 / #17688 shipped in v0.20.4 / v0.19.11.
- [elastic-jobs](elastic-jobs.md): removed the PR state "open" of PR #16778.
- [elastic-jobs](elastic-jobs.md): removed the PR state of PR #18530. The text now says that it proposes a fix.
- [elastic-jobs](elastic-jobs.md): removed a duplicate "Related pages" heading.

### Audit of cohort against kueue@a3b839e52

Audit of cohort against kueue@a3b839e52: 46 claims checked, 5 fixed.

- [cohort](cohort.md): on a cycle, Reconcile skips the Cohort metrics and also the Cohort status update, not only the metrics resync (`pkg/controller/core/cohort_controller.go`).
- [cohort](cohort.md): the Cohorts-on-every-replica fix is in v0.21.0, v0.20.3 and v0.19.10. The text "merged after v0.20.2 / v0.19.9" is removed.
- [cohort](cohort.md): the Cohort nominal-claim fix (pr-13307) is in v0.21.0, v0.20.4 and v0.19.11. The text "pending the next patch" is removed.
- [cohort](cohort.md): the requeue when a member leaves a Cohort shipped in v0.21.0, v0.20.9 and v0.19.16.
- [cohort](cohort.md): the requeue after a child Cohort deletion shipped in v0.21.1 and v0.20.10.

### Audit of glossary against kueue@a3b839e52

Audit of glossary against kueue@a3b839e52: 190 claims checked, 2 fixed.

- [glossary](glossary.md): the MultiKueue dispatcher modes now give the real configuration values `kueue.x-k8s.io/multikueue-dispatcher-all-at-once` and `kueue.x-k8s.io/multikueue-dispatcher-incremental`, not `AllAtOnce` and `Incremental`.
- [glossary](glossary.md): the `kueue.x-k8s.io/resource-in-use` finalizer is also on Topologies (`pkg/controller/tas/topology_controller.go`).

### Ingest of data-collection ff5a1f35d910..6ea7b2b2eb5a (part 6/6)

Data-collection commits ff5a1f35d910..6ea7b2b2eb5a, code checked at kueue@a3b839e52. Sources used: pr-20824, pr-20919, and the release-branch backports pr-20745, pr-20747, pr-20944, pr-20945, pr-20976, pr-20980, pr-20982, pr-21026, pr-21027, pr-21029, pr-21031, pr-21033, pr-21035, pr-21036, pr-21038, pr-21039, pr-21040, pr-21048, pr-21051, pr-21062, pr-21129, pr-21131, pr-21133. Already in the wiki: pr-20753, pr-20755, pr-20939, pr-21054, pr-20796, pr-20909, pr-20913. Read, no change: refactors and their picks (pr-20912, pr-20977), the KEP metadata change pr-20942 (WorkloadPriority KEP stage set to stable), the old cleanup pr-9985, the docs pr-5024 and the closed draft pr-6933. The open and closed-unmerged PRs of this part (for example pr-20701, pr-20704, pr-20737, pr-20762, pr-20763, pr-20765, pr-20768, pr-20770, pr-20803, pr-20829, pr-20953, pr-20962, pr-20966, pr-20969, pr-20975, pr-21023, pr-21044, pr-21067, pr-21068, pr-21080, pr-21084, pr-21085, pr-21087, pr-21102, pr-21122) were not used as behaviour. The other files are test, CI, OWNERS, website, dependency and release items.

- [workload](workload.md): new section on unchanged legacy PodSet template labels and annotations that pass on update under `WorkloadValidationForPodSetMetadata` (pr-20824; picks pr-21036, pr-21033).
- [feature-gates](feature-gates.md): `SchedulerLongRequeueInterval` is added again on the release-0.20 branch only (pr-20919).
- [preemption](preemption.md): backports of the inactive-ClusterQueue reclaim (pr-21026, pr-21048) and of the AFS candidate order (pr-20982, pr-21051).
- [topology-aware-scheduling](topology-aware-scheduling.md): backports of the residual TAS usage cache (pr-21027, pr-21029) and of the elastic slice trim (pr-20976).
- [configurable-preemptions](configurable-preemptions.md): backport of the retry time after a lowered limit (pr-21031).
- [preemption-cost](preemption-cost.md): backports of the priority booster patch fix (pr-21035, pr-21062).
- [provisioning-request](provisioning-request.md): backports of the merged-PodSet updates (pr-20980) and of the CapacityBuffer name fix (pr-21133).
- [pod-group](pod-group.md): backports of the MultiKueue Pod group status reset (pr-21038, pr-21039).
- [dashboard](dashboard.md): backport of the KueueViz preemption columns fix (pr-21040).
- [experimental-tools](experimental-tools.md): backports of the kueue-populator nil `namespaceSelector` fix (pr-21129, pr-21131).
- [kueuectl](kueuectl.md): backports of the toleration parser fix (pr-20745, pr-20747) and of the `JOB TYPE` API group (pr-20944, pr-20945).

### Ingest of data-collection ff5a1f35d910..6ea7b2b2eb5a (part 5/6)

Data-collection commits ff5a1f35d910..6ea7b2b2eb5a, code checked at kueue@a3b839e52. Sources used: pr-17781, pr-19416, pr-14997, pr-15235, pr-19687, pr-19689, pr-20411, pr-19903, pr-20692, pr-20346 (pick of pr-19838). Named as proposals only: pr-20666, pr-18828. The other merged PRs of this part are already in the wiki (pr-16521, pr-18021, pr-18592, pr-18627, pr-18803, pr-18874, pr-19009, pr-19068, pr-19182, pr-19267, pr-19694, pr-19762, pr-19828, pr-19936, pr-20013, pr-20138, pr-20406, pr-20582, pr-20204, pr-20333, pr-20510, pr-15517, pr-14605), or they are docs, tests, CI, lint and release items without a behaviour change (pr-14189, pr-15205, pr-16077, pr-18402, pr-18403, pr-20024, pr-20026, pr-20270, pr-20320, pr-20345, pr-20453, pr-20574). The open and closed-unmerged PRs of this part were not used as behaviour.

- [admission-check](admission-check.md): new section on the CapacityBuffer check controller: set-up and the ungater, `CapacityBufferConfig` fields, the reconcile order, `syncPendingCheck`, the scheduling gate and the per-PodSet buffer release (pr-17781); a deleted config keeps the `Ready` check of an admitted Workload (pr-19416). Notes that the PR text about the gate remover differs from the code.
- [multikueue](multikueue.md): details of the `OwnerNotFound` and `OutOfSync` sync-failure reset: elastic exclusion, reset only from `Ready` (pr-14997).
- [workload](workload.md): new section on unchanged legacy negative requests, limits and `pods` keys that pass on update (pr-15235, fixes issue-14373; picks pr-19687, pr-19689).
- [preemption-cost](preemption-cost.md): the priority booster patches with the observed `resourceVersion` and emits events only after a write (pr-20411).
- [kueuectl](kueuectl.md): `resume` and `stop` print the action for LocalQueue and ClusterQueue (pr-19903).
- [workload-aware-scheduling](workload-aware-scheduling.md): separate `ShallowSimulator` and `DeepSimulator`, `needsSimulator` and `Snapshot.SimulatorFor` (pr-20692).
- [integration-spark](integration-spark.md): template init containers count for quota for Spark 3.0.0 and later, and the equivalence option for old Workloads (pr-19838, pick pr-20346).

### Ingest of data-collection ff5a1f35d910..6ea7b2b2eb5a (part 4/6)

Data-collection commits ff5a1f35d910..6ea7b2b2eb5a, code checked at kueue@a3b839e52. Sources used: issue-19016, pr-19182, issue-19064, pr-19068, issue-20137, pr-20138, issue-21079, pr-14020, issue-20952, issue-21091, issue-20964, issue-21086, issue-19933, issue-18653, issue-19351, issue-20372, issue-19944, issue-21092, issue-21053, pr-21054, issue-20802, issue-20746, pr-20755, issue-20750, pr-20753, issue-20938, pr-20939, issue-19937, issue-21083, issue-17907, CVE-2026-124275, CVE-2026-126533, CVE-2026-147155, CVE-2026-137447, CVE-2026-133570, CVE-2026-127317, CVE-2026-77624, CVE-2026-71860, CVE-2026-133354, CVE-2026-4740, CVE-2026-150026, CVE-2026-147639, CVE-2026-149665. Named as proposed fixes only: pr-21080, pr-20953, pr-21098, pr-21102, pr-19934, pr-18654, pr-20426, pr-19945, pr-21097, pr-20803, pr-19938, pr-21084, pr-20914. The other files of this part are feature requests, umbrellas, KEP drafts and open PRs (issue-10, issue-6587, issue-14190, issue-20754, issue-20961, issue-21055, issue-20440, issue-20918, pr-10596, pr-12234, pr-12313, pr-13483, pr-13917, pr-14125, and others), test, CI and cleanup items (issue-14114, issue-18881, issue-20581, issue-20771, issue-20807, issue-20896, issue-20949, issue-20973, issue-20979, issue-21082, pr-10174), items that the wiki already has (issue-13968, issue-14543, issue-9345, issue-16276, issue-16337, issue-18371, issue-16929, issue-18873, issue-19007, pr-13797, issue-18192, issue-19721, issue-20868, issue-20897, issue-19763, issue-12100), and open bugs that this run did not confirm in the code or that the code on main already handles (issue-16526, issue-18588, issue-20341, issue-19105, issue-15277, issue-15334, issue-9030). The CVE files CVE-2026-18491, CVE-2026-97187 and CVE-2026-92574 changed only in metadata and are already in the wiki.

- [preemption](preemption.md): the uncached classical iterator orders AFS candidates per ClusterQueue (pr-19182, fixes issue-19016); new section on reclaim from an inactive ClusterQueue (pr-19068, fixes issue-19064).
- [admission-fair-sharing](admission-fair-sharing.md): the "classical preemption left unchanged" gotcha is now fixed by pr-19182.
- [cache-architecture](cache-architecture.md): order of `skipInactiveCQReason`, and `NotActive` ClusterQueues stay in the snapshot tree (pr-19068).
- [configurable-preemptions](configurable-preemptions.md): retry time after a lowered `spec.limit` (pr-20138, fixes issue-20137); known limitation of double limit consumption under `PartialPreemption` (issue-21079).
- [multikueue](multikueue.md): non-blocking `establishWatch` timeout and `errWatchEstablishInProgress` (pr-14020); known limitation that only batch/Job and Pod implement `ResetLocalStatus` (issue-20952).
- [dra](dra.md): known limitation of the device checks for counters and capacity on a MultiKueue manager (issue-21091).
- [topology-aware-scheduling](topology-aware-scheduling.md): known limitation that annotated Pods outside Kueue block TAS admission with `TASResidualPodAccounting` (issue-20964).
- [webhooks](webhooks.md): known limitation that `podSetUpdates` toleration values are not checked (issue-21086).
- [fair-sharing](fair-sharing.md): known limitation that a deferred refill drops the preemptor record (issue-19933).
- [scheduler-internals](scheduler-internals.md): known limitation that `AddFromLocalQueue` skips the requeue backoff (issue-18653).
- [elastic-jobs](elastic-jobs.md): known limitations for `minCount` on initial slices (issue-19351, issue-20372), the ProvisioningRequest baseline after an evicted slice (issue-19944), and the RayJob elastic gate (issue-21092).
- [integration-rayjob](integration-rayjob.md): short note on the elastic scheduling gate (issue-21092).
- [provisioning-request](provisioning-request.md): CapacityBuffer names drop a trailing dot (pr-21054, fixes issue-21053); known limitation that the check acts on admitted Workloads (issue-20802).
- [kueuectl](kueuectl.md): `JOB TYPE` with the API group (pr-20755) and `--output` completion (pr-20753).
- [experimental-tools](experimental-tools.md): kueue-populator matches no namespace for a nil `namespaceSelector` (pr-20939, fixes issue-20938).
- [wait-for-pods-ready](wait-for-pods-ready.md): known limitation for a well-formed but invalid per-Workload annotation (issue-19937).
- [concurrent-admission](concurrent-admission.md): known limitation that a re-created ClusterQueue does not reconcile old parents (issue-21083).
- [job-framework-interface](job-framework-interface.md): known limitation that only two start errors are permanent (issue-17907).
- [security](security.md): new 2026-12-14 wave section with the two client-go CVEs (client-go v0.37.4 on main, pr-21108) and eleven ecosystem CVEs.

### Ingest of data-collection ff5a1f35d910..6ea7b2b2eb5a (part 3/6)

Data-collection commits ff5a1f35d910..6ea7b2b2eb5a, code checked at kueue@a3b839e52. Sources used: pr-15575, issue-14304, pr-16339, pr-20740, issue-20705, issue-20299, pr-19237, pr-20967, issue-20265, issue-21121, pr-17481, pr-20311, pr-19099. Named as proposed fixes only: pr-20300, pr-20798. The other files of this part are open PRs, KEP drafts, test and CI cleanup, docs issues that wait for other changes (issue-20991, issue-20992, issue-20993, issue-20994), cherry-picks already in the wiki (pr-20580, pr-20589), refactors without a behaviour change (pr-20675, pr-20878, pr-20644, pr-15840), or items already in the wiki (pr-15871, pr-19686, issue-20886, issue-20887).

- [topology-aware-scheduling](topology-aware-scheduling.md): new section on `TASResidualPodAccounting` on main: what counts, the residual-release simulation and the `DeferredFit` wait (pr-16339); new subsection on the event-driven residual usage in `nonTasUsageCache` (pr-20740, fixes issue-20705), which replaces the stale "the scan stays, issue #20705 is open" text; known limitation that a residual wait blocks a BestEffortFIFO ClusterQueue without a time limit (issue-20299); new section on node-failure handling keyed by the `kubernetes.io/hostname` label (pr-15575, issue-14304); new section on the release of whole unused slices after an elastic shrink (pr-19237).
- [workload-aware-scheduling](workload-aware-scheduling.md): the node-outside-topology panic on main and its guard on release-0.21 (issue-20265, pr-20967); known limitation of the `virtualGroupName` panic for a long `podSetGroupName` (issue-21121); linear failure reporting with `ResolvePodSetFailures` (pr-17481).
- [multikueue](multikueue.md): new section on the advice to enable preemption in worker ClusterQueues (pr-20311).
- [integration-rayjob](integration-rayjob.md): new section on the recommended Ray autoscaler settings for elastic Ray workloads (pr-19099).
- [elastic-jobs](elastic-jobs.md): short note and link on the slice release after a TAS scale-down (pr-19237).
- [glossary](glossary.md): new term "Residual TAS Pod".

### Ingest of data-collection ff5a1f35d910..6ea7b2b2eb5a (part 2/6)

Data-collection commits ff5a1f35d910..6ea7b2b2eb5a, code checked at kueue@a3b839e52. Sources used: pr-12999, pr-13726, pr-17483, pr-19236, pr-19329, pr-17743, issue-17485, pr-13489, pr-12454, pr-12778, pr-13415, issue-20955, pr-20915, pr-20916, pr-20917, pr-20925, issue-20093, issue-20099. The other files of this part are open PRs, KEP drafts, owner nominations, cherry-picks, release bookkeeping, or facts that the wiki already has.

- [multikueue](multikueue.md): new subsection on the worker-lost grace from the first connection loss and the three cases of `reconcileAdmittingRemoteLost` (pr-12999); known limitation when the admitting `MultiKueueCluster` is deleted but stays in the config (issue-20955); reconnect progress in the `Active` message (pr-13726); metric cleanup on `MultiKueueCluster` deletion (pr-17483); `MaxItems=50` for clusters and nominations (pr-19236); code detail of the replaced prebuilt slice check (pr-19329); pod groups in `ResetLocalStatus` (pr-17743).
- [pod-group](pod-group.md): `PodActivity` treats gated Pods as inactive, and `ResetLocalStatus` now resets all Pods of a group. This corrects the old text "`ResetLocalStatus` does not change group Pods" (pr-17743, issue-17485).
- [integration-plain-pod](integration-plain-pod.md): removed the pod-group exclusion from `ResetLocalStatus`; note that terminated Pods are still skipped, unlike the PR description (pr-17743).
- [elastic-jobs](elastic-jobs.md): `normalizeActiveSlices` finishes a replaced slice as `WorkloadSliceReplaced`, not `OutOfSync`, and the race that this fixed (pr-13489).
- [integration-rayjob](integration-rayjob.md): new sections on the `SidecarMode` submitter in the head PodSet (pr-12454) and on `DeferRayServiceFinalizationForRedisCleanup` (Deprecated, off since 0.20) (pr-12778); history of `JobWithOnHold`, with a note that the PR description differs from the merged code (pr-13415).
- [metrics](metrics.md): MultiKueue counter series are cleared when a `MultiKueueCluster` is deleted (pr-17483).
- [release-process](release-process.md): rows for v0.21.1 and v0.20.10 (pr-20916, pr-20915).

### Ingest of data-collection ff5a1f35d910..6ea7b2b2eb5a (part 1/6)

Data-collection commits ff5a1f35d910..6ea7b2b2eb5a, code checked at kueue@a3b839e52. Sources used: pr-19114, pr-13729, pr-12405, pr-16094, pr-14408, pr-19219, pr-19250, pr-19388, pr-20921, issue-19524, issue-16276, issue-21042, issue-20997, issue-20989, issue-20995, issue-21120, issue-19931. The other files of this part are dependency bumps, CI and test changes, open PRs, KEP and proposal items, or items that the wiki already covers (pr-13989, pr-16169, pr-19702, pr-13307, pr-16067, pr-16259, pr-16315, pr-16780, pr-16870, pr-16884, pr-16897, pr-17464, pr-17591, pr-17643, pr-17690, pr-17719, pr-17774, pr-18064, issue-18606, issue-20866). pr-13605 removed only a dead write of `raycluster-podset-replica-sizes`; MultiKueue still uses the annotation, so no page changed.

- [concurrent-admission](concurrent-admission.md): new section on `kueue_cluster_queue_resource_pending`, which now counts the requests of each Parent once (pr-19114).
- [fair-sharing](fair-sharing.md): new section on the `FairSharingRefill` gate (Alpha): conditions, the budget of 8, and admission on `Fit` only (pr-13729).
- [integration-rayjob](integration-rayjob.md): new sections on the autoscaler sidecar in the head PodSet (pr-12405), the RayService upgrade-strategy check (`RayServiceValidateUpgradeStrategy`, pr-16094), and the known limitation of `RestorePodSetsInfo` by position (issue-20995).
- [provisioning-request](provisioning-request.md): new section on `podSetUpdates` for every PodSet of a merged group, with the trust rules (pr-14408).
- [elastic-jobs](elastic-jobs.md): new sections on a suspended job that starts on the admitted slice of a pending probe (pr-19219), and the known over-commit of `effectiveReducerPodSets` (issue-20997).
- [integration-spark](integration-spark.md): pr-19250 citation for the all-or-nothing first slice; known limitation of the partial-preemption annotation check (issue-20989).
- [dashboard](dashboard.md): details of the dashboard pages (pr-19388); the "Preempted" column fix replaces the stale "still open" note (pr-20921, issue-16276).
- [dra](dra.md): the cause of the device give-back limit for RayJob, JobSet and TrainJob (`owns()`, issue-21042).
- [topology-aware-scheduling](topology-aware-scheduling.md): known scheduler panic for a PodSet group with more than two PodSets (issue-21120).
- [workload-max-execution-time](workload-max-execution-time.md): known limitation: a suspended job can change the label to an invalid value (issue-19931).

## 2026-12-11

### Audit of api-versions

Audit of api-versions against kueue@d97b6344b: 52 claims checked, 1 fixed.

- [api-versions](api-versions.md): the LocalQueue row of the v1beta1 → v1beta2 table said that v1beta1 had no `status.fairSharing`. v1beta1 had it, with the shared type `FairSharingStatus`. pr-7793 gave v1beta2 its own type `LocalQueueFairSharingStatus`. Added the code citation at d97b6344.

### Audit of job-framework-interface

Audit of job-framework-interface against kueue@d97b6344b: 46 claims checked, 1 fixed.

- [job-framework-interface](job-framework-interface.md): `MultiKueueLocalStatusResetter` row now names the "every worker cluster reachable" condition for a Workload with quota (stale since pr-20298). The lint finding for pr-20298 is checked: the batch/Job adapter clears `status.active` and `status.ready`, and elastic Workloads are skipped, as the page says. Added code citations at d97b6344.

### Audit of multikueue

Audit of multikueue against kueue@d97b6344b: 52 claims checked, 5 fixed.

- [multikueue](multikueue.md): `reconcileGroup` step 6 resets the copied job status only when every worker cluster is reachable (stale since pr-20298).
- [multikueue](multikueue.md): `MultiKueueLocalStatusResetter` step 6c now names the "every worker reachable" condition (stale since pr-20298).
- [multikueue](multikueue.md): pr-20298 shipped in v0.21.1 (#20909) and v0.20.10 (#20913). The lint findings for pr-20298 and issue-20267 are checked: the page already describes the merged code.
- [multikueue](multikueue.md): pr-20451 shipped in v0.21.1 (#20877).
- [multikueue](multikueue.md): the ClusterProfile `Active` fix shipped in v0.21.1 (pr-20294) and v0.20.10 (#20842).

## 2026-12-10

### Ingest of data-collection d06bf41975c4fb7dd8372d2f9e48de27149a5980

Sources: pr-20298, issue-20267, pr-20355, pr-20656, pr-20878, issue-20778, issue-20886, issue-20887, pr-20890 (named as a proposed fix), issue-20897, issue-14206, pr-20860, issue-18504, pr-20895 (named as a proposal), pr-15682 (named as a proposal). Read, no change to facts: pr-18547, pr-20392, pr-20451, pr-20870, issue-20868, pr-20882 (already in the wiki); open PRs, KEPs and feature requests (pr-13846, 14180, 14770, 15247, 16093, 16824, 17711, 18565, 18595, 19176, 19182, 19237, 19708, 19741, 19926, 20153, 20211, 20391, 20398, 20411, 20675, 20756, 20798, 20861, 20873; issue-12692, 13640, 14190, 14201, 15369, 15404, 16368, 18825, 20440, 8249, 9402); release, test, CI and cleanup items and cherry-picks (the rest of the list). Code checked at kueue@68f405c26057.

- [multikueue](multikueue.md): new subsection on the batch/Job `ResetLocalStatus` (pr-20298): what it clears, when it does nothing, the elastic exclusion, and the step 6c wait for all workers with `workerLostTimeout`.
- [integration-batchjob](integration-batchjob.md): MultiKueue paragraph on the reset of the copied `active` count (pr-20298).
- [job-framework-interface](job-framework-interface.md): `MultiKueueLocalStatusResetter` now has two implementations (Pod, batch/Job).
- [topology-aware-scheduling](topology-aware-scheduling.md): new subsection on the single `nodesSnapshot` for each cycle (pr-20355). Corrected the list of node changes that invalidate the cached tree. Helper split of `findLevelWithFitDomains` (pr-20656, pr-20878). Known problem: spreading does not count same-cycle placements (issue-20886, issue-20887).
- [cache-architecture](cache-architecture.md): cached TAS trees section names the full invalidation set and the node snapshot (pr-20355).
- [admission-fair-sharing](admission-fair-sharing.md): known problem, a change of `spec.admissionScope` does not change the pending queue order (issue-20897, checked in the code).
- [dra](dra.md): the format of the unmapped DeviceClass error (issue-14206, checked in the code and tests).
- [integration-rayjob](integration-rayjob.md): the webhook requires `shutdownAfterJobFinishes`, so `deletionRules` cannot be used (issue-18504).

### Ingest of data-collection cd7e6632787d18efd737d36bbb958e931bc07215

Sources: pr-15263, pr-20870, pr-19267, issue-20868, issue-18521, issue-13974, issue-20454 (via pr-20462). Read, no change to facts: pr-19237, pr-20398, pr-20803, pr-20861 (open; proposals or KEP), pr-20857 (closed, not merged), pr-20858, pr-20862, pr-20864, pr-20865, pr-20867, pr-20869, pr-20871, pr-20872 (tests, docs or cleanup). Code checked at kueue@68f405c26057.

- [topology-aware-scheduling](topology-aware-scheduling.md): new bullet on the deferral of the fail-fast eviction of a failed-node replacement (`TASNodeReplacementDeferFailFastWhenUsefulInflightEvictions`, Beta). Gives the steps of `tryDeferFailedTASReplacement`, the `recoveryTimeout` requirement and why the usage is not booked.
- [scheduler-internals](scheduler-internals.md): the failed TAS replacement step names the deferral conditions. New paragraph on known problems of StrictFIFO heads: preserved scan progress that never becomes outdated (issue #20868), immediate re-evaluation of an unchanged `NoFit` head (issue #18521), and the closed scan-state refactor (issue #13974).
- [admission-fair-sharing](admission-fair-sharing.md): main-branch details of sampling for a stopped LocalQueue (reconcile order, missing ClusterQueue, metric suppression and report on resume, ledger-only update). New known problem: admissions that settle penalties move `LastUpdate` and delay the sample (issue #20454).

### Ingest of data-collection 4d63f8995eac6d44dec09d57c1689f6950c77a83

Sources: issue-20866, issue-17583 (new reference), pr-18547, pr-18895, pr-20443 (reference events only), pr-19938, pr-20398, pr-20740, pr-20755, pr-20803 (open, no change to facts), pr-20764, pr-20865, pr-20867 (tests only), pr-20864 (closed docs PR), CVE-2026-129109 and CVE-2026-16789 (metadata only).

- [dra](dra.md): new section on ResourceSlice events. A Workload that `markDRAInadmissible` removed from the queues is not requeued when ResourceSlices come back (issue #20866). ResourceSlice events of one driver requeue ClusterQueues of all drivers (issue #17583). Both checked in the code at kueue@68f405c26.

### Audit of kueue-overview against kueue@68f405c26: 41 claims checked, 1 fixed.

- [kueue-overview](kueue-overview.md): the adopters list was stale. PR #18209 expanded `site/data/adopters.yaml` to 31 organizations and removed the `integrations` field. The page now lists the organizations at kueue@68f405c26 and the current Etsy entry.

### Audit of review-practices against kueue@68f405c26: 32 claims checked, 1 fixed.

- review-practices: the Kubernetes API linter (`.golangci-kal.yaml`) runs with `make lint-api`, not `make ci-lint`.

### Audit of testing against kueue@68f405c26: 62 claims checked, 4 fixed.

- testing: `test-multikueue-e2e-extended` and its `-shard-0` also depend on `helm` directly.
- testing: the DRA e2e targets also include `test-e2e-dra-tas`.
- testing: the `test/e2e/` layout also has `dra/tas` and `networkpolicy`.
- testing: two single-cluster job suites still use `ginkgo.Ordered`, so "no longer use" became "most do not use".

## 2026-12-09

### Review of the audit changes of 2026-12-09 against kueue@631bb41e4: 14 fixes on 5 pages.

- multikueue: the child-job race is a known limitation on main (issue #19572, PR #20212 proposes a fix), not "unverified"; the preemption-gate paths name `cloneForCreate` exactly; no cherry-pick states.
- provisioning-request: `reconcileCheckBasedEviction` also skips Parent Workloads, and a `Rejected` check deactivates the Workload.
- security-authn-authz: `metrics.accessControlMode` shipped in v0.21.0 (release-0.19 and release-0.20 have `DisableMetricsAccessControl`); KueueViz has no authentication by default when installed; issue #17432 was closed as not planned; two footnote targets corrected.
- review-practices: the PR #10082 examples are marked as review comments.
- release-process: the v0.21.0 section lists upgrade-relevant changes, not only action-required ones; the log level flag is `--zap-log-level=3`; two wording fixes.
- deployment, metrics, security-denial-of-service: link anchors follow the renamed heading.

### Audit of release-process.md against kueue@631bb41e4: 72 claims checked, 9 fixed.

- Fixed (wrong): the `release-utils.yml` `authorize` job filters on the issue title (`Release v` / `📦 Release v`), not on the `area/release` label.
- Fixed (stale): the description lists v0.19, v0.20 and v0.21 as recent minors.
- Fixed (stale): the "On main (v0.21 dev)" section is now "v0.21.0: selected action-required changes", because v0.21.0 shipped these changes.
- Fixed (stale): the v0.20.9 row summarizes its changelog, which is now on main; the changelog does not list pr-19978.
- Fixed (stale): the v0.19.16 row no longer says that the v0.19.15 changelog is missing.
- Fixed (stale): the v0.21.0 row no longer guesses the release of later picks; it says the v0.21.0 changelog does not list them.
- Fixed (stale): the post-2026-10-22 picks (pr-17755, pr-17667 / pr-17669, pr-17603 / pr-17604) shipped in v0.20.4 / v0.19.11, not "pending the next patch".
- Fixed (wrong): the README says older Kubernetes versions are not tested; only the installation guide says "officially supported and tested".
- Fixed (release-only): `validateFeatureGateDependency` in `pkg/config/validation.go` applies to release-0.19 only; release-0.20 uses the `defaultFeatureGateDependencies` map.

### Audit of review-practices.md against kueue@631bb41e4: 24 claims checked, 0 fixed.

- No fixes. The code confirms the `OWNERS` filters and aliases, the `jobframework` `OWNERS` exclusions, the local `OWNERS` files, the `AGENTS.md` canary and Contribution Workflow, the reviewer and PR evidence skills, and the `requiredfields` linter rule.

### Audit of security-authn-authz.md against kueue@631bb41e4: 46 claims checked, 13 fixed.

- Webhook trust boundary: the webhook server uses server-side TLS only and checks no client certificate; removed "mutual TLS" (two places).
- Tenant isolation: added the ClusterQueue `namespaceSelector`; the page contradicted its own CREATE/UPDATE section.
- Visibility API: it uses delegated TokenReview and SubjectAccessReview, so it does not escape RBAC.
- Secrets RBAC: added the namespaced `manager-secrets-role` (all Secrets of the Kueue namespace, no `resourceNames`).
- MultiKueue kubeconfig Secret reference: a `MultiKueueCluster` field, not an annotation.
- MultiKueue kubeconfig sources: Secrets, `locationType: Path` files and ClusterProfiles.
- Metrics: authenticated by default, not an "unauthenticated data endpoint".
- `ValidateRayAndSparkJobUpdates`: GA and locked to on in 0.21.
- `MultiKueueClusterProfile`: added the stage (Beta, on by default in 0.21).
- `loadClientConfig` reasons: added `MultiKueueClusterProfileFeatureDisabled`.
- KueueViz secondary-informer backport pr-17755: released in v0.20.4.
- Metrics client-certificate authentication: removed the PR state.
- KueueViz session limits: the code reference is now kueue@631bb41e4.

### Audit of provisioning-request.md against kueue@631bb41e4: 62 claims checked, 10 fixed.

- PodTemplate skip check: it is `podTemplateMatches` (`CompareProvisioningPodTemplates` plus no foreign controller owner), not `ComparePodTemplate` alone (errata).
- Ownership as trust boundary: the owner is now a second condition of the match; the content comparison stays the trust boundary.
- `Retry` and admitted Workloads: issue #10660 is fixed by PR #10666; the text now describes `reconcileCheckBasedEviction` and keeps the bug as history.
- Elastic jobs: KEP-14615 (PR #14616) documents the annotation scope; removed "currently implicit, documentation request".
- PR #17359: shipped in v0.20.3, not "not in the v0.20.2 CHANGELOG".
- Removed the cherry-pick states from the heading of the PodTemplate ownership transfer section.
- Removed the merge date of the picks from the heading of the parameter sync section.
- Issue #19799, issue #20045, issue #20407: written as known limitations without an "open" state; PR #20425 named as a proposed fix.

### Audit of job-framework-interface.md against kueue@631bb41e4: 95 claims checked, 9 fixed.

- `labelKeysToCopy` startup log: at V(1) since PR #19034, not at Info level (errata).
- Finished prebuilt Workload: the log is `"Skipping finished prebuilt Workload"` at V(3) since PR #17747; the guard calls `workload.IsFinished` (errata).
- `RestorePodSetsInfo` count-mismatch log: at V(1) since PR #19138 (errata).
- Pod set count guard: removed TrainJob, which has no guard; named the Kubeflow v1 jobs (errata).
- PR #16754: replaced the pending-backport note with the releases v0.21.0 and v0.20.4.
- PR #16982: shipped in v0.20.4 and v0.19.11; removed the stale "not in v0.20.3 / v0.19.10" sentence.
- PR #16994: shipped in v0.20.3 and v0.19.10; removed the cherry-pick history and the V(2) log mention.
- PR #15412: shipped in v0.21.0; removed "`main` only".
- Removed the "open" state from issue #14837 and issue #17542.

### Audit of multikueue.md against kueue@631bb41e4: 70 claims checked, 15 fixed.

- Reconnect triggers: only a deletion or a generation change of a `MultiKueueCluster` enqueues a reconcile; the controller's own status write does not.
- Replaced the "second reconcile in the same second" sequence with the current backoff flow, and kept a correction note.
- `requeueWorkloadsForCluster` skips finished Workloads that are not being deleted (PR #18277).
- PR #16175 release info: shipped in v0.20.4 (#17845) and v0.19.11; removed the stale snapshot sentence.
- The reconnect-backoff guardrail skips the connection attempt and requeues; it does not suppress reconciles.
- The MutatingAdmissionPolicy is off by default in Helm and Kustomize.
- Preemption gates: `cloneForCreate` copies them except on the nomination path with `MultiKueueOrchestratedPreemption` on.
- LeaderWorkerSet cleanup: use the current names `removeUnsharedObjects`, `deleteRemoteWorkload` and `removeRemoteObjects`.
- PR #16612 shipped in v0.20.4 and v0.19.11.
- PR #17420 shipped in v0.20.4 (#17738) and v0.21.0.
- batch/Job: the manager keeps its `startTime` since PR #20451.
- Removed the cherry-pick state of PR #20857.
- The ClusterProfile CRD detection is in `cmd/kueue/app/server.go` since #19568.
- Rewrote the worker watch timeout text as a known limitation with issue #18115, without the proposal state.
- Issue #19572 is open, not closed.

### Audit of provisioning-request.md against kueue@631bb41e4: 45 claims checked, 2 fixed.

- Fixed the state of PR #20155: it was closed without a merge, not open. Fixed the merge date of PR #20213 (2026-12-02).
- Added the stage of `EnforceProvisioningPodTemplateContents` (Beta, default on) and the behaviour with the gate off.

### Audit of job-framework-interface.md against kueue@631bb41e4: 60 claims checked, 2 fixed.

- `job-framework-interface.md`: issue #16457 (graduate `SkipChildJobSuspension` to Beta) is closed. The gate stays Alpha, off. The text now says this.
- `job-framework-interface.md`: the `WaitForAPI` line in `setup.go` is `:97`, not `:93`.

### Audit of multikueue.md against kueue@631bb41e4: 45 claims checked, 3 fixed.

- `multikueue.md`: the section "Manager quota automation" now reads as history. The `MultiKueueManagerQuotaAutomation` gate and `clusterqueue.go` are removed on `main` (PR #18382).
- `multikueue.md`: the source link of `clusterqueue.go` pointed at a commit that does not have the file. It now points at the last commit that had it (`ba01cb6ba`).

### Cross-check against DeepWiki and the code

Helper agents compared each page with the matching DeepWiki page and checked each difference in the Kueue code at `272f3f31d96bb09592f285fb2b36d5b6f29e3fb5`. The code decided each case. No DeepWiki text was copied: DeepWiki served only as a checklist of topics and claims.

- **New pages** (topics that DeepWiki covers and the wiki did not): `configuration-api.md`, `labels-and-annotations.md`, `controller-manager.md`, `workload-lifecycle.md`, `pod-group.md`, `workload-aware-scheduling.md`, `experimental-tools.md`, `build-system.md`, `deployment.md`, `kep-index.md`.
- **Code maps**: most pages now have tables of the key types and functions, with `file#L` links at the fixed commit. 15 pages have a Mermaid diagram of a flow or a state machine.
- **Field tables**: `cluster-queue.md`, `local-queue.md`, `cohort.md`, `resource-flavor.md` and `workload.md` list the v1beta2 spec, status and validation rules. `metrics.md` lists all 75 metrics. `feature-gates.md` lists all 145 gates with their stage and dependencies.
- **Wrong or stale facts that were fixed** (examples):
  - The priority boost is the `spec.priorityBoost` field since PR #19177. Kueue ignores the annotation.
  - The `preemption.md` description had `borrowWithinCohort` reversed. A preempted Workload gets `Requeued=True` at once, not after a backoff.
  - The Dominant Resource Share formula in `fair-sharing.md` was wrong.
  - TrainJob is Beta, not Alpha. Kueue has no Argo Workflows integration code. The JobSet Pod count uses `min(parallelism, completions)`.
  - `KueueDRAIntegrationConsumableCapacity` is Beta in v0.21. `MultiKueueManagerQuotaAutomation`, `LocalQueueDefaulting` and `ManagedJobsNamespaceSelectorAlwaysRespected` are removed.
  - The cache dump is a log dump on `SIGUSR2`, not an HTTP endpoint. The job reconciler sets `Finished`, not the Workload controller.
  - The simulator section of `topology-aware-scheduling.md` is now a short summary that links to `workload-aware-scheduling.md`.
  - Many "main only" notes are now "shipped in v0.21.0".
- **Moved content**: the pod group logic moved from `integration-plain-pod.md` to `pod-group.md`. Stub headings keep the old anchors.
- **DeepWiki errors found**: about 70 claims, for example a v1beta1 API that is no longer served, wrong framework names, wrong function and file names, wrong defaults (Visibility port, client `qps`), and a heap order that uses DRS.
- `glossary.md`: about 35 new terms and 10 corrected entries.
- `index.md`: the new pages, and new descriptions for plain Pods, Argo, TrainJob, DRA and priority boost.
- **Possible Kueue issue (not a wiki fact)**: the failure-recovery Node trigger needs the `spec.nodeName` Pod index, but only the TAS setup registers it (`cmd/kueue/app/server.go`). See `failure-recovery.md`.

### Ingest of data-collection 183457496666e892aa8ecf14f3094299cb201a26

- **Sources used**: `raw/github/pr-20214.md`, `raw/github/issue-18107.md`, `raw/github/pr-20451.md`, `raw/github/issue-20446.md`, `raw/github/pr-18397.md` (already in the wiki, no change), `raw/github/pr-20857.md` (cherry-pick link).
- **Not used**: open PRs and issues, KEPs, test and CI cleanups, cherry-pick bookkeeping, and the nine CVEs in `raw/cve/`. The CVEs concern OpenShift, NGINX Gateway Fabric, Traefik, RabbitMQ operator and Kubernetes CRD or GC issues. They add no new Kueue pattern.
- `integration-spark.md`: replaced "MultiKueue: not supported" with the new adapter (defaulting of `managedBy`, status copy, `PodsReady` on the manager, elastic rejection, worker set-up).
- `multikueue.md`: added SparkApplication to the supported integrations. Added the section on the manager `status.startTime` (keep rules, nil case, `completionTime` clamp, Kubernetes versions without the resume exemption).
- `integration-batchjob.md`: added a short note and a link for the kept manager `startTime`.

### Review practices replace the reviewer profiles

The wiki is for the community, so it does not profile named people.

- `review-practices.md`: new Guide page. It collects the review process (OWNERS, Prow, approval) and the recurring review rules as project rules, with no person names.
- `reviewers.md`: deleted. The process content moved to `review-practices.md`.
- `reviewer-gabesaba.md`, `reviewer-mbobrovskyi.md`, `reviewer-mimowo.md`, `reviewer-pbundyra.md`, `reviewer-tenzen-y.md`: deleted. The general rules moved to `review-practices.md`.
- `code-quality.md`: removed the person attributions and the links to the profiles. Corrected the `omitempty` rule for required fields, from PR #10244 and `.golangci-kal.yaml`. Linked to `review-practices.md`.
- `api-versions.md`: the link to the profile page now points to `review-practices.md#api-design`.
- `security-supply-chain.md`, `security-best-practices.md`, `security-information-disclosure.md`: removed the references to named people.
- `dashboard.md`, `testing.md`, `security.md`, `glossary.md`: the links to `reviewers.md` now point to `review-practices.md`.

### Migration to OKF v0.3

- The wiki now uses the Open Knowledge Format (OKF) v0.3.
- Each page starts with YAML frontmatter: `type`, `title`, `description`, `tags`, `sources` and `generated`. The frontmatter replaces the old bold header block.
- Links are standard Markdown links. Links to issues and PRs go to GitHub.
- Each old `(source: ...)` citation is now a footnote. The footnote label is the `id` of a `sources` entry.
- This log groups entries by date, with the newest date first.
- `scripts/okf_migrate.py` does the conversion, and `scripts/lint_wiki.py` checks the result.

### Ingest of data-collection 84f99b16b9631097d2103063527b3c61ba245c1b: no wiki pages changed

- **Date**: 2026-12-09
- **Data-collection commit**: 84f99b16b9631097d2103063527b3c61ba245c1b
- **Method**: descriptions, release notes, labels and merge state read for every file; diffs are not in the raw files.
- **Source files analysed**: raw/cve/CVE-2026-127317, CVE-2026-133354, CVE-2026-136558; raw/github/kubernetes-sigs__kueue/issue-20856; pr-20848, 20849, 20850, 20851, 20852, 20853, 20854, 20855, 20857, 20858.

**Pages created or updated**: none. `index.md` is unchanged.

**Excluded**
- **Open or unmerged, not recorded as shipped**: pr-20857 (release-0.21 cherry-pick of #20451, MultiKueue: keep the manager Job `startTime` when the local Job is unsuspended; fixes a batch/Job staying active on the manager and holding quota after the worker preempted and quickly re-admitted it). It is open and not approved. Record it once merged, together with #20451 on main. pr-20849 (open draft; test-only cherry-pick).
- **Unrelated CVEs**: CVE-2026-127317 (Portworx Spec Generator input validation), CVE-2026-133354 (OpenShift OLMv0 aggregated ClusterRole privilege escalation), CVE-2026-136558 (Azure Kubernetes Service incorrect authorization). None affects Kueue code, and none adds a Kueue-specific pattern beyond what `security*.md` already covers.
- **Test, cleanup and rename only (`release-note-none`)**: pr-20848 / 20850 / 20851 (table-driven `TestDynamicQuotaOrchestratorReconcile`), pr-20852 (DRA `firstAvailable` claim-charge test cleanup and integration suite rename, #20428), pr-20853 (`TASFlavorSnapshot.FindTopologyAssignmentsForFlavor` split into smaller helpers, #20519; refactor, no behaviour change), pr-20854 / 20855 (TrainJob `runtimepatch` library renames, #20847), pr-20858 / issue-20856 (`cmp.Diff` in `TestCustomLogProcessor`).

### Ingest of data-collection 587866130dddea1e13198a7ae5b1e08c5fb50ac6: 3 pages updated

- **Date**: 2026-12-09
- **Data-collection commit**: 587866130dddea1e13198a7ae5b1e08c5fb50ac6
- **Method**: descriptions, release notes, labels and merge state read for every file; diffs are not in the raw files.
- **Source files analysed**: raw/github/kubernetes-sigs__kueue/issue-15337, 15364, 20736, 20746, 20750, 20751, 20754, 20771, 20776, 20778, 20780, 20791, 20800, 20801, 20802, 20807, 20808, 20817, 20822, 20826, 20827; pr-20734, 20735, 20737-20745, 20747-20749, 20752, 20753, 20755-20770, 20772-20775, 20777, 20779, 20781-20790, 20792-20799, 20803-20806, 20809-20821, 20823-20825, 20828-20847 (every file in the batch list).

**Pages updated (no new pages created)**
- `resource-flavor.md`: webhook rejects a toleration `value` that kube-apiserver rejects for Pods, on create and on toleration change (pr-18874; picks pr-20734, pr-20735).
- `provisioning-request.md`: parameter sync with what a new request would get; fixes the annotation-override delete/recreate loop; removed config parameters replace a Pending request and delete a Ready one (pr-14416; picks pr-20742, pr-20743).
- `preemption.md`: candidate merge with the candidate-order cache uses a heap (pr-18505; picks pr-20793, pr-20796).
- `index.md`: one-line descriptions refreshed for the three pages.

**Already in the wiki (backports only, no change)**: pr-20745 / 20747 (kueuectl empty-key tolerations, `kueuectl.md`), pr-20760 / 20761 (TAS admission-check wait time, `metrics.md`), pr-20804 / 20810 (TAS Pod index, `topology-aware-scheduling.md`), pr-20809 (Deployment priority-class label, `webhooks.md`, `integrations.md`), pr-20842 (MultiKueue ClusterProfile `Active`, `multikueue.md`), pr-20839 (KueueViz LocalQueue namespace, `dashboard.md`), pr-20748 / 20749 (kueuectl `list workload`, `kueuectl.md`).

**Excluded**
- **Open or unmerged, not recorded as shipped**: issue-15337 (TAS double booking with `unhealthyNodes` and preemption), issue-15364 / `TASGroupedPodSetSlicing` not enforced for directly created Workloads, issue-20746 / pr-20755 (kueuectl JOB TYPE API group), issue-20750 / pr-20753 (kueuectl `--output` completion), issue-20754 (protect hero workloads from reclaim), issue-20801 (LWS / DisaggregatedSet `afterDeactivatedByKueue` owner kept), issue-20802 / pr-20803 (ProvisioningRequest created or deleted for admitted Workloads), pr-20737 (requeue on `PreemptionConfig` reference change), pr-20739 (LWS unowned Workload), pr-20740, pr-20756 (TAS Pods created while TAS was disabled), pr-20763 / 20765 / 20768 / 20770 (CapacityBuffer with gate disabled, missing config, scale to zero), pr-20769 (WAS zero-count PodSets), pr-20798 (scheduler panic, KubeSchedulerDeepIntegration TAS Pod outside topology), pr-20824 (legacy PodSet template metadata updates), pr-20829 (DRA logical resources in `managedResources`), pr-20762 (KEP).
- **Merged but no release note and no behaviour description**: pr-20792 / 20795 (nil-pointer panic in `SetNodeCondition` when the condition is missing; the raw files give only the title), pr-20790 (LWS dependency bump to v1.1.0), pr-20744 (staging image build service account).
- Test, CI, lint, dependency and cleanup: issue-20736, 20751, 20771, 20776, 20778, 20780, 20791, 20800, 20807, 20808, 20817, 20822, 20826, 20827; pr-20706-20713, 20715, 20716 (already recorded), 20720-20721, 20732, 20741, 20764, 20766, 20767, 20772-20775, 20777, 20779, 20781-20789, 20794-20799, 20805-20806, 20811-20823, 20825, 20828, 20830-20838, 20840-20847 (TrainJob reconciler data race pr-20823 / 20831 / 20832 is test-only: Kubeflow Trainer globals raced in the MultiKueue integration suite).
- Ownership and website: pr-20729, 20757-20759, 20819, 20820, 20733, 20738.

### Ingest of data-collection 816e4e50d117e115dbf7f9e581c47afbc7eac2a3: 2 pages updated

- **Date**: 2026-12-09
- **Data-collection commit**: 816e4e50d117e115dbf7f9e581c47afbc7eac2a3
- **Method**: descriptions, release notes and metadata read for every file; diffs are not in the raw files.
- **Source files analysed**: raw/github/kubernetes-sigs__kueue/issue-20353, 20702, 20703, 20705, 20718, 20719, 20722, 20725, 20726, 20730; pr-20496, 20701, 20704, 20706, 20707, 20708, 20709, 20710, 20711, 20712, 20713, 20714, 20715, 20716, 20717, 20720, 20721, 20723, 20724, 20727, 20728, 20729, 20731, 20732, 20733.

**Pages updated (no new pages created)**
- `admission-fair-sharing.md`: new section on the removed sampling-interval bypass for a LocalQueue with a pending entry penalty (pr-20723, pr-20724 pick #19911); corrected the earlier "branches lack #19911" sentence.
- `topology-aware-scheduling.md`: reservation-index backports to 0.21 / 0.20 (pr-20708, pr-20717; pr-20707 closed unmerged); new section on indexing bound TAS Pods directly by Workload with benchmarks and the remaining open scan cost (pr-20716, issue-20705).
- `index.md`: one-line descriptions refreshed for the two pages.

**Excluded**
- Open or unmerged, not recorded as shipped: issue-20353 (SchedulingEquivalenceHashing ignores relative `timeConstraints`), issue-20703 / pr-20704 (Ray/Spark webhooks ignore `managedJobsNamespaceSelector`), issue-20719 (`managedResources` vs DRA logical resources), issue-20722, issue-20725, issue-20726 / pr-20728 (WAS observability), issue-20730 (no requeue on `preemption-config-name` change), pr-20727 (ConcurrentAdmission PodsReady timeout), pr-20701 (KEP), pr-20496 (closed unmerged cleanup).
- Test, CI, website and flake fixes: issue-20702, issue-20718, pr-20706, 20709, 20710, 20711, 20712, 20713, 20715, 20720, 20721, 20732, 20733.
- Ownership changes: pr-20714, pr-20729, pr-20731.

### Ingest of data-collection b8342ff8c04f76491c4322066b28f9a2b30d7d1c: 13 pages updated

- **Date**: 2026-12-09
- **Data-collection commit**: b8342ff8c04f76491c4322066b28f9a2b30d7d1c
- **Method**: descriptions, release notes and metadata read for every file; diffs are not in the raw files. Many items are release-branch cherry-picks, so each fix is recorded once, citing the picks.
- **Source files analysed**: raw/cve/CVE-2026-102644, 138810, 72635, 82297; raw/github/kubernetes-sigs__kueue/issue-15333, 20363, 20383, 20559, 20569, 20573, 20575, 20581, 20623, 20625, 20626, 20636, 20641, 20655, 20661, 20662, 20663, 20664, 20667; pr-20371 and pr-20560 through pr-20700 (all files in the batch list).

**Pages updated (no new pages created)**
- `workload-priority.md`: `JobsWatchWorkloadPriorityClasses` (Beta, on) reconciles jobs when the WorkloadPriorityClass they name is created (pr-20561, pr-20564).
- `metrics.md`: TAS delayed second pass now observes the real wait in the two admission-check wait-time histograms (pr-20576, issue-20575).
- `topology-aware-scheduling.md`: bound Pods on recovered nodes stay charged (pr-20580, pr-20589); `tasReservations` index kept across snapshots with benchmark (pr-20699); stuck elastic replacement Pods fix (pr-20591, pr-20592).
- `dashboard.md`: KueueViz `Upgrade: websocket` authn/authz bypass fix, restricted to `/ws/` routes (pr-20585, pr-20599, pr-20601).
- `preemption-cost.md`: `kueue-priority-booster` rejects a negative `timeSharing.negativeBoost` (ACTION REQUIRED; pr-20582, pr-20651, pr-20653).
- `integration-trainjob.md`: runtime lookup errors keep their cause; webhook returns that status (pr-20586, pr-20588).
- `kueuectl.md`: `list workload` slice capacity and `--for` type error; empty-key tolerations rejected (pr-20624, pr-20629).
- `importer.md`: `errPodReplaced` for the replaced-Pod conflict (pr-20614, pr-20639, pr-20640).
- `dra.md`: recreated ResourceClaimTemplate requeues pending Workloads (pr-20632, pr-20635).
- `cohort.md`: child-Cohort deletion requeues the former parent (pr-20686, pr-20687).
- `configurable-preemptions.md`: deterministic blocking `PreemptionLimit` selection (pr-20608).
- `provisioning-request.md`: CapacityBuffer shares the PodTemplate sanitising fixes (pr-20685).
- `admission-fair-sharing.md`: AFS sampling continues while a LocalQueue is `Hold` / `HoldAndDrain` (pr-20659, pr-20660).
- `index.md`: one-line descriptions refreshed for the pages above.

**Excluded**
- CVEs: CVE-2026-102644 (Portainer), CVE-2026-138810, 72635, 82297 (Elastic Cloud on Kubernetes). Not Kueue code or dependencies.
- Test, CI, lint and cleanup: issue-15333, 20363, 20559, 20569, 20661, 20662, 20581, 20641, 20655, 20664, 20636 (tracking or flake); pr-20560, 20562, 20563, 20565-20568, 20570-20572, 20574, 20577-20579, 20583, 20584, 20587, 20590, 20593-20598, 20600, 20603, 20606, 20610-20613, 20617-20620, 20637, 20638, 20642-20650, 20652, 20654, 20656-20658, 20672, 20674, 20684, 20688-20691, 20693-20696, 20698. Release note NONE or administrative.
- Ownership self-nominations and docs: pr-20602, 20604, 20605, 20607, 20609, 20615, 20616, 20621, 20622, 20630, 20631, 20633, 20676-20683 (`[website]` MultiKueue worker-side preemption docs, pr-20618, 20630/20631/20633, add no behaviour).
- **Open or unmerged, not recorded as shipped**: issue-20626 / pr-20627 (held default LocalQueue treated as missing), issue-20663 / pr-20670 (MultiKueue v0.21.0 upgrade deletes running remote workloads because `spec.waitForPodsReady` differs; a gotcha until merged), issue-20667 / pr-20668 (flavor assignment stops at a PodSet whose requests are all skipped), pr-20371, pr-20628, pr-20634, pr-20666, pr-20669, pr-20673, pr-20675, pr-20692, pr-20700 (open); pr-20665 (MultiKueue watcher leak, closed unmerged), pr-20671 and pr-20697 (closed unmerged).

### Ingest of data-collection 4fd1d263df09c63c919f4a0e63f083e329b688d2: 6 PRs, no wiki changes

- **Date**: 2026-12-09
- **Data-collection commit**: 4fd1d263df09c63c919f4a0e63f083e329b688d2
- **Method**: metadata and descriptions read for every file; diffs not read.
- **Source files analysed**: raw/github/kubernetes-sigs__kueue/pr-20553.md, pr-20554.md, pr-20555.md, pr-20556.md, pr-20557.md, pr-20558.md

**Pages created or updated**: none. No page needed changes.

**Excluded**
- Dependency and image bumps, all merged 2026-12-07, administrative only: pr-20554 (kueueviz frontend node image), pr-20555 (golang build image), pr-20556 (agnhost e2e image 2.67.0 to 2.68.0), pr-20557 (cypress base image).
- Closed unmerged: pr-20558 (shellcheck-alpine v0.12.0 bump).
- **Open, test-only, not recorded**: pr-20553 (use the `simulatortesting.WrapForTest` SchedulerSimulator contract harness in WAS and DRA tests, release note NONE). The wrapper itself came from pr-17330; no shipped behaviour changes.

## 2026-12-07

### Ingest of data-collection a21da2ff8055a901ab3abf121770e070e4405ea8: 8 CVEs, 43 issues, ~130 PRs

- **Date**: 2026-12-07
- **Data-collection commit**: a21da2ff8055a901ab3abf121770e070e4405ea8
- **Method**: metadata, labels, descriptions and release notes read for every file; diffs not read.
- **Source files analysed**: raw/cve/CVE-2026-119101, 129109, 145237, 145369, 145372, 16789, 61830, 62360; raw/github/kubernetes-sigs__kueue/issue-15255, 20340, 20354, 20362, 20372, 20385, 20401, 20403, 20407, 20415, 20417, 20420, 20423, 20431, 20440, 20446, 20448, 20452, 20454, 20475-20477, 20480, 20481, 20487, 20488, 20505, 20507, 20508, 20512, 20518, 20526, 20527, 20537, 20538, 20544; pr-20333 through pr-20552 (all files in the batch list; those with shipped behaviour: pr-20333, 20373, 20392, 20405, 20406, 20408, 20437, 20438, 20460, 20468, 20469, 20483, 20484, 20489, 20490, 20510, 20539, 20541, 20547, 20550, 20552).

**Pages updated (no new pages created)**
- `provisioning-request.md`: new section: `IdenticalWorkloadSchedulingRequirements` now also compares `spec.overhead` and init-container sidecar-ness (pr-20406, pr-19828 picks); unbacked `volumeDevices` dropped for block-mode volumeClaimTemplates (pr-17853 picks).
- `topology-aware-scheduling.md`: three sections: elastic from-zero leader panic fix (pr-20392, closes issue-20266); requeue when a replacement non-TAS Pod drops a resource request (pr-19155 picks); shallow copy of the PodSet template in `buildPodRequirements` (pr-20405).
- `elastic-jobs.md`: pointer to the from-zero leader panic fix.
- `integration-spark.md`: PodsReady counts running and ready executor Pods (pr-18547 pick pr-20460).
- `dashboard.md`: implicit Cohorts are shown in KueueViz (pr-17778 picks).
- `integration-leaderworkerset.md`: `FailedCreateWorkload` Warning events on the LWS (pr-19974 picks); open LWS bugs noted as not shipped.
- `index.md`: one-line descriptions of the five pages refreshed.

**Excluded**
- CVEs (runc checkpoint/restore, Calico x2, Istio x3, RabbitMQ operator x2) are not Kueue code or dependencies of Kueue behaviour.
- Alpha: pr-20373/pr-20408 (`ValidateEffectiveRequestsOnPodTemplateUpdate` gate, off by default), pr-20398 (`TASIndependentPodSetGroups`).
- Test/CI/cleanup/flake: issue-20304, 20314, 20322, 20354, 20362, 20385, 20403, 20417, 20420, 20431, 20475-20477, 20480, 20481, 20487, 20488, 20507, 20508, 20512, 20518, 20526, 20537, 20538; merged PRs with release note NONE (pr-20342, 20368-20370, 20453, 20455, 20463, 20464, 20504, 20516, 20523, 20525, etc.).
- **Open or unmerged, not recorded as shipped**: issue-20340 / 20372 / 20401 / 20407 / 20415 / 20423 / 20446 / 20448 / 20452 / 20454 / 20505 / 20544 (bugs) and issue-20440 / 20527 (feature requests); pr-20336, 20375, 20391, 20411, 20416, 20425, 20426, 20443, 20444, 20447, 20449, 20450, 20451, 20462, 20467, 20479, 20492, 20493, 20498, 20501, 20506 (open fixes: PreemptionLimit determinism, TAS TopologyPlacementFailed, elastic minCount, DRA claim-template requeue, StatefulSet scale validation, PodGroup deadline recheck, cohort reclaim, Cohort-deletion requeue, Variant delete ordering). Record each once merged. pr-20548 was closed unmerged.

### Ingest of data-collection 80826e8ec1eac2a62be986a45ff6607d60eeda82: 2 CVEs, 10 issues, 46 PRs

- **Date**: 2026-12-07
- **Data-collection commit**: 80826e8ec1eac2a62be986a45ff6607d60eeda82
- **Method**: metadata, labels, descriptions and release notes read for every file; diffs not read.
- **Source files analysed**: raw/cve/CVE-2026-13438, CVE-2026-88943; raw/github/kubernetes-sigs__kueue/issue-20277, 20278, 20279, 20280, 20296, 20299, 20304, 20314, 20317, 20322; pr-20276, 20281 through 20295, 20297, 20298, 20300 through 20303, 20305 through 20313, 20315, 20316, 20318 through 20331 (all files in the batch list).

**Pages updated (no new pages created)**
- `wait-for-pods-ready.md`: bullet on re-validating the `wait-for-pods-ready` annotation against `maxTimeoutOnWorkload` when a queue-name is added to an existing object (pr-19178, release-0.21 pick pr-20284; ACTION REQUIRED).
- `multikueue.md`: ClusterProfile section notes that `updateStatus` always updates status, so `Active` reflects a deleted ClusterProfile (pr-20246, pick pr-20294). This closes the item left open in the 2026-12-02 log entry.
- `importer.md`: `End pods list` is logged per namespace as listing finishes (pr-18183, picks pr-20293, pr-20295).
- `index.md`: one-line descriptions of the three pages refreshed.

**Excluded**
- CVE-2026-13438 and CVE-2026-88943 are Grafana (ShortURL and snapshot API authorization), not Kueue code or a dependency.
- CI, test, release and dependency bumps: issue-20296, 20322; pr-20276, 20285-20292 (release-0.20/0.21 picks of refactors and test-runtime work, release note NONE), 20297, 20301-20302, 20305-20310, 20316, 20318-20319, 20325-20326, 20328-20331. Cleanup issues: 20277, 20278, 20279, 20280, 20304, 20314; pr-20303, 20313, 20315.
- Docs or KEP: pr-20281 (DRA site docs, on hold), pr-20282 (KEP), pr-20311 (MultiKueue worker-side preemption docs, open).
- **Open or unmerged, not recorded as shipped**: issue-20299 and pr-20300 (TAS: waiting for residual Pods blocks the ClusterQueue); issue-20317 (ProvisioningRequest merges PodSets with differing RuntimeClass overhead); pr-20298 (MultiKueue: reset manager Job status copied from a lost remote Job); pr-20312 (MultiKueue: requeue pending workloads for reconnected worker clusters); pr-20320 (release-0.20 pick of the DQO requeue fix); pr-20321 (release-0.21 pick of PreemptionConfig label-change retry); pr-20323, 20324 (Helm default image tags with `--reuse-values`, ACTION REQUIRED); pr-20327 (release-0.20 WaitForPodsReady pick). Record each once merged. pr-20283 was closed unmerged.

## 2026-12-02

### Ingest of data-collection 7b8460a8a80a81b1070cc6bae7c9cf1a4dfd54eb: 1 CVE, 7 issues, 21 PRs

- **Date**: 2026-12-02
- **Data-collection commit**: 7b8460a8a80a81b1070cc6bae7c9cf1a4dfd54eb
- **Method**: metadata, labels, descriptions and release notes read for every file; diffs not read.
- **Source files analysed**: raw/cve/CVE-2026-142136; raw/github/kubernetes-sigs__kueue/issue-20253, 20255, 20261, 20263, 20265, 20266, 20267; pr-20248 through pr-20275 (all files in the batch list; only pr-20270 contributed).

**Pages updated (no new pages created)**
- `dynamic-quota-orchestration.md`: new short section on the fix that requeues orchestrators blocked with `EffectiveQuotasConflict` when an external controller releases the effective quota of a ClusterQueue or Cohort in their subtree (pr-19936, release-0.21 pick pr-20270). Mechanics limited to the release note.

**Excluded**
- CVE-2026-142136 (Keycloak Operator `KeycloakRealmImport`) is not Kueue code or a dependency.
- CI/test/docs/cleanup: issue-20253, 20261, 20267; pr-20248, 20250, 20251, 20252, 20254, 20259, 20260, 20262, 20264, 20269, 20271, 20272, 20273, 20274, 20275; pr-20257/20258 (release-0.21/0.20 picks of the AdmissionFairSharing internal resource-type refactor, release note NONE).
- **Open, not recorded as shipped**: pr-20268 (release-0.21 pick of pr-19909: AdmissionChecks match managed resources declared only at pod level; record once merged), pr-20256 and issue-20255 (CapacityBuffer reuse of ProvisioningRequest PodTemplate fixes), pr-20249 (KEP), issue-20263 (MultiKueue DisaggregatedSet request), issue-20265 and issue-20266 (scheduler panics in TAS: planner placing a pod on a Node outside the topology; elastic PodSet group scaling the leader from 0).

### Ingest of data-collection ace1a05f881cc854fddc3713ea17516114c4f584: 4 issues, 15 PRs

- **Date**: 2026-12-02
- **Data-collection commit**: ace1a05f881cc854fddc3713ea17516114c4f584
- **Method**: metadata, descriptions and release notes read for every file; diffs not read.
- **Source files analysed**: raw/github/kubernetes-sigs__kueue/issue-20229, 20230, 20238, 20247; pr-20231 through pr-20246 (all files in the batch list).

**Pages created or updated**: none. Nothing in the batch is merged, shipped, user-visible Kueue behaviour that the wiki lacks.

**Excluded**:
- CI and test infrastructure: issue-20229 and pr-20236, 20240, 20241 (skillsaw image pull retry), pr-20239, 20243, 20244 (shellcheck image pull retry), issue-20230 (flake umbrella), pr-20233, 20245 (`cmp.Diff` in waitforpodsready tests), issue-20247 (umbrella for test-guidance fixes).
- Dependency bumps: pr-20231, 20232, 20237 (kueueviz, site and e2e npm packages).
- Docs: pr-20242 (adopters contact).
- Behaviour-neutral refactor: pr-20234, 20235 (release-0.20 and release-0.21 picks of #20175, splitting `WorkloadReconciler.Reconcile` into helpers, release note NONE).
- Open, not recorded as shipped: pr-20246 (MultiKueue: always call `Status().Update` in `clustersReconciler.updateStatus`, so the `Active` condition of a MultiKueueCluster updates to "not found" after its ClusterProfile is deleted) and its issue-20238 (flake). Record these once pr-20246 merges.

### Ingest of data-collection 116cf1990ecfc4577fee508c1c4090f6eb26bfdf: 6 issues, 49 PRs, 2 CVEs

- **Date**: 2026-12-02
- **Data-collection commit**: 116cf1990ecfc4577fee508c1c4090f6eb26bfdf
- **Method**: state, branch, labels and release notes read from each file's metadata; backports' originals (pr-18797, pr-18555, pr-19405) were read for the mechanics because the picks carry only release notes. Diffs were not read. Most of the batch was excluded (release-branch cherry-picks of refactors, test and CI changes, open items).
- **Source files analysed**: raw/cve/CVE-2026-59434, CVE-2026-76630; raw/github/kubernetes-sigs__kueue/issue-14580, 15300, 20208, 20216, 20217, 20219; pr-20180 through pr-20228 (all files in the batch list; pr-20180, 20184, 20187, 20189, 20190, 20192, 20197, 20203, 20204, 20207, 20213 contributed).

**Pages updated (no new pages created)**
- `concurrent-admission.md`: new section on replacing stale reserved Variants when a queued Parent's request changes (pr-18797, pick pr-20189), incl. the ProvisioningRequest owner-UID selection and preemption-gate deferral; pr-17176 pick pr-20180 recorded.
- `multikueue.md`: new section on terminal RayJob status sync through a replaced slice (pr-18555, pick pr-20187); new bullet on deferring cleanup through another MultiKueueCluster while the workload's own cluster is disconnected (pr-19405, picks pr-20204/20207); pr-19173 now has a merged release-0.20 pick (pr-20192).
- `integration-rayjob.md`: elastic-topology rejection picks pr-20197/20203 recorded; link to the terminal-status section.
- `topology-aware-scheduling.md`: second-pass preemptor fix pick pr-20190 recorded.
- `provisioning-request.md`: v0.21 pick pr-20213 of the PodTemplate ownership fix recorded.
- `kueuectl.md`: release-0.20 pick pr-20184 recorded.
- `index.md`: `concurrent-admission` and `multikueue` blurbs extended.

**Excluded**: CVE-2026-59434 (Spring Cloud Kubernetes) and CVE-2026-76630 (STACKIT Workflows) are not Kueue code or dependencies; pr-20181, 20183, 20186, 20188, 20191, 20193–20196, 20198–20202, 20205, 20209, 20210, 20218, 20220–20228 (lint/test/helper refactors, unit-test additions, CI); pr-20182 (LWS `defaultLeaderWorkerSetSize` cleanup, no release note); pr-20185 (DRA `markDRAInadmissible` cleanup); issue-20208, 20216 (e2e flake on release-0.20 Ray autoscaling), 20217, 20219, 15300 (chores/tests).
**Left open, not recorded as shipped**: pr-20206 (closed unmerged), pr-20211 (KEP for Deployment), pr-20212 (MultiKueue child-job suspension with an unadopted admitted slice), pr-20214 (MultiKueue SparkApplication), pr-20215 (reconcile jobs on WorkloadPriorityClass creation), pr-20222 (cache index of covered slices), issue-14580 (indexing elastic jobs).

## 2026-12-01

### Ingest of data-collection ed540456ffee151d135ad7b22aabf3952a485ef2: 12 issues, 53 PRs

- **Date**: 2026-12-01
- **Data-collection commit**: ed540456ffee151d135ad7b22aabf3952a485ef2
- **Method**: state, branch, labels and release notes read from each file's metadata; pr-20119, pr-20148 and pr-20157 were read in full. Diffs were not read. About 95% of the batch was excluded: open items, cherry-pick bookkeeping for refactors, test and CI changes.
- **Source files analysed**: raw/github/kubernetes-sigs__kueue/issue-14205, 14998, 20123, 20124, 20129, 20137, 20144, 20147, 20150, 20151, 20158, 20174; pr-20119, 20120, 20121, 20122, 20125, 20126, 20127, 20128, 20130, 20131, 20132, 20133, 20134, 20135, 20136, 20138, 20139, 20140, 20141, 20142, 20143, 20145, 20146, 20148, 20149, 20152, 20153, 20154, 20155, 20156, 20157, 20159, 20160, 20161, 20162, 20163, 20164, 20165, 20166, 20167, 20168, 20169, 20170, 20171, 20172, 20173, 20175, 20176, 20177, 20178, 20179.

**Pages updated (no new pages created)**
- `integration-spark.md`: new section: `RestorePodSetsInfo` compares tolerations with `equality.Semantic.DeepEqual` instead of pointer-comparing `slices.Equal` (pr-20148, pick pr-20156; fixes issue-20080).
- `multikueue.md`: the held-LocalQueue `managedBy` defaulting section now records the merged v0.21 pick (pr-20119).
- `provisioning-request.md`: the PodTemplate ownership-transfer section now records the merged v0.20 pick (pr-20157) and the still-open v0.21 pick (pr-20155).

**Excluded**: pr-20120, 20127, 20128 (provisioning sync-helper refactor), pr-20121, 20131, 20135, 20145 (evict/finish moved to the workload package), pr-20126, 20130, 20134 (cache snapshot and `processEntry` refactors), pr-20149, 20152, 20176, 20177 (evaluator TODO and tests), pr-20139–20143, 20159–20166, 20172, 20173 (PodsReady integration-test restructuring), pr-20154, 20170 and issue-20144 (unused test field), pr-20122 (e2e NetworkPolicy flake), pr-20132, 20136 (dependency bumps), pr-20125 (community contact), pr-20169, 20178, 20179 (test/lint backports), pr-20171, issue-20151 and issue-20129 (CI/release tooling), issue-20147 and issue-20174 (chores).
**Left open, not recorded as shipped**: pr-20133 and pr-20153 (elastic partial scale-up floors), pr-20138 and issue-20137 (PreemptionLimit retry time after the limit is lowered), pr-20146 (release ChatOps ordering), pr-20167 (KEP-2937), pr-20168 (limiter unit tests), pr-20175 and issues 20123 and 20124 (`WorkloadReconciler` simplification), issue-14205 (in-cycle recompute metric), issue-14998 (same-cycle commitments ignored by reserve placement and victim selection), issue-20150 (MultiKueue pending Workload not dispatched to a reconnecting worker), issue-20158 (partial preemption docs request).

### Ingest of data-collection 1aec50fb4ab23a78530d48a9178f2bcbb3ee9619: 6 issues, 18 PRs

- **Date**: 2026-12-01
- **Data-collection commit**: 1aec50fb4ab23a78530d48a9178f2bcbb3ee9619
- **Method**: state, labels and release notes read from each file's metadata; pr-20113 and its pick pr-20118 were read in full. Diffs were not read. Over 90% of the batch was excluded (open items, refactors, dependency bumps, test/CI changes).
- **Source files analysed**: raw/github/kubernetes-sigs__kueue/issue-13702, 15009, 20099, 20100, 20105, 20106; pr-20097, 20098, 20101, 20102, 20103, 20104, 20107, 20108, 20109, 20110, 20111, 20112, 20113, 20114, 20115, 20116, 20117, 20118.

**Pages updated (no new pages created)**
- `multikueue.md`: new section: job webhooks default `spec.managedBy` for a job created in a held LocalQueue by resolving the ClusterQueue through the scheduler cache (pr-20113, pick pr-20118; fixes issue-19706).
- `job-framework-interface.md`: `ApplyDefaultForManagedBy` now resolves the ClusterQueue via the cache, not the queue manager.
- `local-queue.md`: note that held LocalQueues are absent from the queue manager but present in the cache.
- `cache-architecture.md`: new section on `Cache.ClusterQueueForLocalQueue`.
- `index.md`: `multikueue` blurb extended.

**Excluded**: pr-20098, 20107, 20110, 20112, 20114, 20115 (refactors: cache snapshot, flavor assigner, scheduler `processEntry`, moving evict/finish into the workload package, evaluator TODO), pr-20109 (evaluator test), pr-20101, 20102, 20103 (dependency bumps), pr-20108 (OWNERS), pr-20116 (docs for the Alpha CapacityBuffer admission check), pr-20117 and issue-20100 (e2e NetworkPolicy flake), pr-20104 (KueueViz test fixture, open), issue-20105 and 20106 (unit-test chores), issue-20099 (v0.21.1 release tracker).
**Left open, not recorded as shipped**: pr-20097 (batching elastic-job scale-ups), pr-20111 (KEP), issue-13702 (WAS preemption-simulation tracking), issue-15009 (strict TAS prebuilt Workload equivalence gate request).

### Ingest of data-collection f582e415d634e37af7eb73b9fb42e1d13de2795b: 1 CVE, 12 issues, 48 PRs

- **Date**: 2026-12-01
- **Data-collection commit**: f582e415d634e37af7eb73b9fb42e1d13de2795b
- **Method**: state and labels were read from each file's metadata; the release notes and descriptions of the merged bug-fix PRs and the CVE were read. Diffs were not read. About 90% of the batch was excluded: open items, cherry-pick bookkeeping, refactors, test/CI changes and docs for Alpha features.
- **Source files analysed**: raw/cve/CVE-2026-102735.md; raw/github/kubernetes-sigs__kueue/issue-20046, 20049, 20059, 20062, 20071, 20080, 20081, 20083, 20089, 20092, 20093, 20096; pr-20047, 20048, 20050, 20051, 20052, 20053, 20054, 20055, 20056, 20057, 20058, 20060, 20061, 20063, 20064, 20065, 20066, 20067, 20068, 20069, 20070, 20072, 20073, 20074, 20075, 20076, 20077, 20078, 20079, 20082, 20084, 20085, 20086, 20087, 20088, 20090, 20091, 20094, 20095. For pr-20068, 20070, 20076 and 20077 the originals pr-19266 and issue-15463 / issue-20045 were also read.

**Pages updated (no new pages created)**
- `provisioning-request.md`: new section: `podSetMergePolicy: IdenticalWorkloadSchedulingRequirements` now compares limits-derived requests before merging PodSets (picks pr-20068, pr-20070), plus the open gap that pending requests created before the fix are not repaired (issue-20045).
- `integration-plain-pod.md`: follow-up to the pod-group foreign-Workload guard: the `is-group-workload` annotation no longer exempts a controller-owned Workload from `ListChildWorkloads` (pr-19266; picks pr-20076, pr-20077). The older "lacks marker and has controller reference" description is marked as superseded.
- `scheduler-internals.md`: TAS spreading-in-hash fix cherry-picked to release-0.21 / 0.20 (pr-20053, pr-20054).
- `security.md`: CVE-2026-102735 (mcp-server-kubernetes SSE DNS rebinding, CWE-346, High 7.5); corpus 881 → 882, High 330 → 331; no Kueue impact.
- `index.md`: blurbs for the pages above and the new corpus count.

**Excluded**: DRA docs picks pr-20066, 20067, 20074, 20078 (already recorded in the previous ingest from pr-19988/19989); pr-20051 (release-0.21 refactor of an Alpha PreemptionLimit matcher); pr-20057, 20058, 20085, 20086, 20091, 20090, 20072 (refactors, typos); pr-20047, 20050, 20055, 20056, 20082, 20087, 20088 (cleanup, release automation, flake and CI fixes); pr-20060 (docs for the Alpha CapacityBuffer admission check, gate `CapacityBufferACC`); release tracker issue-20093 (v0.20.10).
**Left open, not recorded as shipped**: pr-20048 (`--cohort` flag for `list clusterqueue`), pr-20064 and issue-20062 (ConcurrentAdmission variants created after parent deletion), pr-20065 (kueuectl Forbidden on pendingworkloads), pr-20069 (configurable-preemption init errors in status), pr-20094, pr-20095 and issue-20096 (elastic-job slice and pod-template bugs), pr-20061 (PDB-aware preemption, WIP), pr-20052 (KEP), pr-20079 (DRA CEL docs), issue-20059 and issue-20092 (elastic batching request). The v0.20.10 / v0.21.1 release contents are not known, so no release-process row was added.

### Ingest of data-collection ee454e3e09a6ff7ea9166d7c1120ed3955cd03c0: 2 issues, 13 PRs

- **Date**: 2026-12-01
- **Data-collection commit**: ee454e3e09a6ff7ea9166d7c1120ed3955cd03c0
- **Method**: all files were opened and their metadata and descriptions read. Diffs were not read. Nearly everything was excluded as cherry-pick bookkeeping, refactors, OWNERS or docs-site changes.
- **Source files analysed**: raw/github/kubernetes-sigs__kueue/issue-20042, issue-20045; pr-20031, pr-20032, pr-20033, pr-20034, pr-20035, pr-20036, pr-20037, pr-20038, pr-20039, pr-20040, pr-20041, pr-20043, pr-20044.

**Pages updated (no new pages created)**
- `kueuectl.md`: the mixed label/annotation Pod-group fix for `list pods --for pod/NAME` (pr-17909) is now merged and picked to release-0.21 (pr-20041). The earlier "unmerged" note was corrected.

**Excluded**: pr-20031 (closed unmerged; duplicate of pr-20034), pr-20034 (release-0.20 `cmd/kueue/app` startup refactor, release-note-none), pr-20035/20037 (RayCluster `UpdatePodSets` refactor picks), pr-20036/20039 (`selectOptimalDomainSetToFit` refactor picks), pr-20040 (`findTopologyAssignment` refactor pick), pr-20038 (test feature-gate cleanup), pr-20032 (OWNERS alias for configurable-preemptions), pr-20033 (website pick of pr-19991, already recorded in the previous entry), pr-20044 (website docs on when best-effort-atomic sets `Provisioned=true`; the file holds no content beyond the title, so nothing was recorded).
**Left open, not recorded as shipped**: issue-20045 (open bug: stale merged ProvisioningRequests after the pr-18627 fix; the PodSet merge fix itself was not read), issue-20042 and pr-20043 (open docs PR; its description says `partial-preemption` and `scheduling-assignment-planner` are Alpha-gated, so excluded).

### Ingest of data-collection 21784fb8b4984b76185af80a627a646eba91ffac: 8 issues, 45 PRs

- **Date**: 2026-12-01
- **Data-collection commit**: 21784fb8b4984b76185af80a627a646eba91ffac
- **Method**: state (open / merged) and labels were read from each file's metadata. Read in full: pr-20013, issue-20010, pr-20023, pr-20015, pr-19978 (description), pr-19988 to pr-19992. Everything else was classified from title, state and labels. Diffs were not read. About 85% of the batch was excluded: release-prep and "Update main with the latest ..." PRs, dependency bumps (pr-19975/19976/19977), test refactors and feature-gate cleanup in tests (pr-19983, 19993, 19996, 19998, 20017, 20018, 20022, 20027 to 20030), release-automation and OWNERS changes (pr-19987, 20000, 20002, 20008, 20011, 20012; issue-19986, 19994, 19999, 20001, 20007), open or unmerged items (pr-19997, 20006 partial preemption with TAS, 20009 closed unmerged, 20005 closed unmerged; issue-20004 partial-preemption feature request, issue-20014 Spark cleanup), and website copies of docs fixes (pr-19985, 19995, 20019, 20020, 20021).
- **Source files analysed**: raw/github/kubernetes-sigs__kueue/issue-19986, issue-19994, issue-19999, issue-20001, issue-20004, issue-20007, issue-20010, issue-20014; pr-19975, pr-19976, pr-19977, pr-19978, pr-19979, pr-19980, pr-19981, pr-19982, pr-19983, pr-19984, pr-19985, pr-19987, pr-19988, pr-19989, pr-19990, pr-19991, pr-19992, pr-19993, pr-19995, pr-19996, pr-19997, pr-19998, pr-20000, pr-20002, pr-20003, pr-20005, pr-20006, pr-20008, pr-20009, pr-20011, pr-20012, pr-20013, pr-20015, pr-20016, pr-20017, pr-20018, pr-20019, pr-20020, pr-20021, pr-20022, pr-20023, pr-20024, pr-20025, pr-20026, pr-20027, pr-20028, pr-20029, pr-20030.

**Pages updated (no new pages created)**
- `admission-check.md`: `truncateMessage` now cuts at a rune boundary, so truncated condition (32768 B) and event (1024 B) messages stay valid UTF-8; cherry-pick map for the `DeactivationTarget` and UTF-8 fixes (pr-20013, issue-20010, pr-20023..20026).
- `metrics.md`: `kueue_cohort_subtree_quota` / `kueue_cohort_subtree_resource_reservations` written under the cache read lock; picks to 0.21 and 0.20 (pr-20015, pr-20016). Mechanism inferred from the release note.
- `dynamic-quota-orchestration.md`: handoff-after-subtree-changes fix backported to release-0.20 (pr-19978).
- `dra.md`: docs corrections: `constraints`/`config`/`adminAccess` are accepted; both-paths DeviceClass use is intentional; counter/capacity mappings reject extended-resource requests (pr-19988, pr-19989).
- `multikueue.md`: `incrementalDispatcherConfig` requires `dispatcherName: kueue.x-k8s.io/multikueue-dispatcher-incremental`, otherwise Kueue fails startup validation; `MultiKueueAdaptersForCustomJobs` is Beta/on (pr-19991, pr-19990).
- `admission-fair-sharing.md`: example field is `resourceGroups`, not `resources` (pr-19991).
- `wait-for-pods-ready.md`: docs now state default-enabled behaviour and the `DisableWaitForPodsReady` escape hatch (pr-19992).
- `feature-gates.md`: docs-stage corrections for `WorkloadPriorityClassDefaulting`, `MultiKueueAdaptersForCustomJobs`, `TASMultiLayerTopology` (pr-19990).
- `release-process.md`: v0.20.9 and v0.21.0 rows (prepare PRs merged 2026-11-30).
- `index.md`: blurbs for the pages above.

**Left open / unverified**: the v0.20.9 and v0.21.0 changelogs are not in the wiki, so those rows list no contents; whether pr-19978 is in v0.20.9 and which release carries the release-0.21 picks is not confirmed; the original pr-18771 (Cohort gauges) and pr-18594 were not read here; open items (partial preemption with TAS, release chatops bugs) were not recorded as shipped behaviour.

### Ingest of data-collection 1e4322c2a0ec84496be7281368c0b4ac9fe54c5c: 39 issues, 76 PRs

- **Date**: 2026-12-01
- **Data-collection commit**: 1e4322c2a0ec84496be7281368c0b4ac9fe54c5c
- **Method**: state (open / merged) was read from each file's metadata. Only merged PRs with a user-facing release note, plus closed issues they fix, were used as shipped behaviour. About 85% of the batch was excluded: open PRs and issues (including open bug reports such as issue-19953/19954 partial preemption, 19971, 19933/19934, 19935/19936, 19937/19938, 19944/19945, 19946/19947, 19931/19932, 19907/19909, 19884/19885, 19970, 19972), test, flake, lint, Helm and CI PRs, refactors ("Simplify ...", "Split ... into helpers"), KEP/docs PRs, reviewer nominations, release-checklist mechanics, release-branch cherry-picks of fixes already recorded, and Alpha-only work (pr-19877 `scheduling-assignment-planner` annotation under `SchedulerLibraryDeepIntegration`; pr-19867/19870/19929/19927 `PreemptionLimit`).
- **Source files analysed**: raw/github/kubernetes-sigs__kueue/issue-15525, 19862, 19863, 19873, 19875, 19876, 19883, 19884, 19886, 19893, 19895, 19900, 19902, 19905, 19907, 19914, 19917, 19918, 19920, 19923, 19924, 19925, 19931, 19933, 19935, 19937, 19939, 19942, 19944, 19946, 19948, 19953, 19955, 19962, 19970, 19971, 19972, 19973; pr-19864 through pr-19969 and pr-19974 as listed in the task (all 76 PRs). Read in full: pr-19940, 19943, 19963, 19965, 19957, 19890; issue-19962, issue-19873 (changelog). pr-19877 read for its description. The rest were classified from title, state and labels only. Diffs were not read.

**Pages updated (no new pages created)**
- `scheduler-internals.md`: the scheduling hash now includes the resolved TAS spreading selector, namespace and PodSet group; failure scenario and the rule that any placement-relevant input must be hashed (pr-19963, issue-19962).
- `topology-aware-scheduling.md`: cross-reference bullet for the spreading / `SchedulingEquivalenceHashing` interaction.
- `admission-check.md`: `SetDeactivationTarget` truncates its message to the 32768-byte CRD limit; an over-long rejected-check message used to leave the Workload active and holding quota (pr-19940, issue-19939).
- `kueuectl.md`: new `--for` format validation section (empty type or name rejected; one shared error for `list workload` and `list pods`; picks to 0.20 / 0.19) (pr-19943, issue-19942).
- `wait-for-pods-ready.md`, `feature-gates.md`: `DisableWaitForPodsReady` deprecation announced in 0.21, removal moved from 0.21 to 0.23 (pr-19965, ACTION REQUIRED).
- `release-process.md`: v0.19.16 (2026-11-30) row (issue-19873).
- `index.md`: blurbs for the pages above.

**Left open / unverified**: the v0.19.15 and v0.20.8 changelogs are not in the wiki, so those release rows are missing; the release carrying pr-19940 and pr-19963 on main is assumed to be v0.21 and not confirmed (pr-19943 is confirmed in v0.19.16); the `DeactivationTarget` UTF-8 truncation follow-up (#20013) was not in this batch; open bugs listed under Method were not recorded as shipped behaviour.

### Ingest of data-collection 43d48c06fb653173fd42a8a43bec58cb03cdadd4: 5 CVEs, 35 issues, 140 PRs

- **Date**: 2026-12-01
- **Data-collection commit**: 43d48c06fb653173fd42a8a43bec58cb03cdadd4
- **Method**: PR and issue states were read from each file's metadata. About 90 of the PRs are `Use maps for test cases` refactors, release-branch cherry-picks of them, test-gate cleanups, reviewer-skill and CI/Prow/CodeRabbit PRs, dependency bumps, release-prep PRs (`Prepare release v0.20.8`/`v0.19.15`, issue-19796), KEP/docs-only PRs, logging cleanup (pr-19778) and flakes. They were skimmed by title and excluded. Open PRs (19708, 19709, 19741, 19758, 19788, 19805, 19828, 19831, 19834, 19838, 19856, 19857, 19687, 19689) and open issues were not used as shipped behaviour, except that selected open bugs are recorded as labelled **known gaps** (issue-19773/19770, 19721, 19763, 19800, 19855 read in part; issue-19794 and 19799 from title and first lines only). The five CVEs are ecosystem advisories, none for Kueue.
- **Source files analysed**: the 5 CVE files (CVE-2026-135150, 137480, 137566, 137573, 64845); issue-19693 … 19858 and pr-19687 … 19861 as listed in the task, all under `raw/github/kubernetes-sigs__kueue/`. Read for their description and release notes: pr-19694, 19695, 19702, 19703, 19710, 19711, 19712, 19729, 19738, 19756, 19762, 19777, 19787, 19801, 19803, 19806, 19816-19820, 19824, 19829, 19842, 19846, 19848, 19860, 19697, 19699; issue-19706, 19721, 19728, 19737, 19757, 19763, 19770, 19773, 19774, 19800, 19839. Diffs were not read.

**Pages updated (no new pages created)**
- `dra.md`: new section on `KueueDRADeviceFeasibility` follow-ups (preemption gives devices back, moved-PodSet devices, out-of-order Pod/claim counting, UID matching, per-snapshot count cache, per-resource extended-resource decisions); two older bullets marked superseded.
- `configurable-preemptions.md`: `PreemptionLimit` controller, evaluator/`Preemptor` and scheduler wiring (Alpha `ConfigurablePreemptionLimits`), fail-closed behaviour, leader-only gap.
- `preemption.md`: a target deleted while being evicted counts as preempted (pr-19268, picks pr-19801/19802).
- `topology-aware-scheduling.md`: `TASReplaceNodeDueToNotReadyOverFixedTime` removed; NotReady node is failed immediately without `TASReplaceNodeOnPodTermination` (supersedes the 30 s statement from pr-18746); 30 s heuristic clarification.
- `feature-gates.md`: removal of `TASReplaceNodeDueToNotReadyOverFixedTime` (table row and section).
- `provisioning-request.md`: default-aware `CompareProvisioningPodTemplates`; PodTemplate ownership transfer made cache-safe and PodTemplates watched (pr-19803).
- `importer.md`: `pods/finalizers` RBAC under `OwnerReferencesPermissionEnforcement`; UID/queue revalidation after update conflicts.
- `multikueue.md`: no nomination while a Workload is `Evicted=True` (pr-19738); two open known gaps (rejected-check churn, shared remote Job on slice deletion).
- `concurrent-admission.md`: queue-move fix (pr-19070) and `RetainFirstAdmission` migration fix (pr-19860); open PodsReady gap.
- `cohort.md`: requeue when a borrowing member leaves (pr-18834, picks pr-19824/19826).
- `metrics.md`: gauge resync for relabeled terminating ClusterQueues (pr-18770, picks pr-19820/19854); related refactors.
- `admission-fair-sharing.md`: usage sampling continues while the ClusterQueue is inactive (pr-19307, picks pr-19697/19698).
- `kueuectl.md`: `delete workload` confirmation keeps input order, no blank lines (pr-19848).
- `security.md`: five ecosystem CVEs, corpus 876 → 881 (High 327 → 330, Medium 322 → 323, Unknown 68 → 69).
- `index.md`: CVE count and updated blurbs for the pages above.

**Left open / unverified**: the originals pr-19070, 18834, 18770, 19268, 19307 and 19302 were described from their release-branch cherry-picks, not read; issue-19706 (MultiKueue `managedBy` not set for a Job created while its LocalQueue is held) was closed on 2026-12-01 but its fix PR is not in this batch, so it is not recorded as shipped; the release carrying pr-19806/19818 is assumed to be v0.21 (main) and not confirmed; the `PreemptionLimit` API field names were not recorded because only controller and scheduler PRs were read.

### Ingest of data-collection 6e8525385dc304a93671637e82119611ee4d23d4: 4 issues, 21 PRs

- **Date**: 2026-12-01
- **Data-collection commit**: 6e8525385dc304a93671637e82119611ee4d23d4
- **Method**: Of 25 files, most are cherry-picks of test refactors (`Use maps for test cases`, `Reduce scheduler unit test overhead`), CI-skill PRs (pr-19662, 19674, 19675), a closed WIP scheduler-library bump (pr-19676), KEP-only edits (pr-19672, 19677), a logging cleanup issue (issue-19666), a flake (issue-19681, pr-19663) and a website docs cherry-pick (pr-19678, diff not in the file). These were skimmed by title and excluded. pr-19664 repeats the MultiKueue leak check already recorded in [multikueue](multikueue.md) (pr-19569). Open issues 19669 (elastic SparkApplication resource edit over-commits the ClusterQueue) and 19670 (`maximumExecutionTimeSeconds` restarts at each slice replacement) and open pr-19685 (stop elastic jobs on pod-template change) were not used as shipped behaviour.
- **Source files analysed**: issue-19666, 19669, 19670, 19681; pr-19662 … 19665, 19667, 19668, 19671 … 19680, 19682 … 19686 (all `raw/github/kubernetes-sigs__kueue/`). Read in detail: pr-19665, 19667, 19668, 19673, 19686, and the originals pr-18838 and pr-18982 they backport or cite; the rest by metadata/title.

**Pages updated (no new pages created)**
- `admission-fair-sharing.md`: new section on sorting fair-preemption candidates by ClusterQueue before `CandidatesOrdering` (non-strict-weak ordering across ClusterQueues; pr-18838, backport pr-19665); classical preemption deliberately unchanged.
- `topology-aware-scheduling.md`: `pod-index-offset` is now resolved in shared `ReadRanksForLabels`, fixing negative ranks and silent name-order fallback in `ElasticJobUngater` (pr-18982, backports pr-19667/0.19, pr-19668/0.20).
- `configurable-preemptions.md`: new `timeConstraints` section (Alpha, v0.21 development): `execution` vs `sinceCreation` semantics, AND rules, cumulative-execution gotcha, cross-queue protection gotcha (pr-19673, docs pr-19686).
- `index.md`: blurbs for the three pages above.

**Left open / unverified**: pr-19686's `PreemptionLimit` text was not ingested (runtime wiring unmerged when it was written); the `timeConstraints` field names come from the docs PR and the filter PR description, not from the Go types; the release in which pr-19667/19668 ship is not confirmed.

### Ingest of data-collection 357f08c85a56f3e8be2c02abca03973c23393047 (kueue@b75cd1fef): 1 CVE, 30 issues, 110 PRs

- **Date**: 2026-12-01
- **Data-collection commit**: 357f08c85a56f3e8be2c02abca03973c23393047 (`[data-collection] 141 new,144 updated items from kubernetes-sigs/kueue, kueue@b75cd1fef`)
- **Method**: PR states were read from each file's metadata. Of the merged PRs, about 80 are `Use maps for test cases` refactors and their release-branch cherry-picks, dependency bumps, flake fixes, reviewer self-nominations, CI/doc tooling (kueuectl-docs `--cache-dir`, pr-19619) or test-only changes (pr-19569 aside from its note in [multikueue](multikueue.md)); they were skimmed by title. Unreleased work was left out: the CapacityBuffer admission check (pr-19550, 19557, 19570; in v0.21.0-rc.2 only), the PreemptionLimit family (pr-19548, 19635, 19644, 19660; issues 19530, 19531, 19541), the elastic TrainJob request (issue-19554) and the MultiKueue cordon proposal (issue-19573/19574). Open issues were not used as shipped behaviour (issue-19537 Pod loss on MultiKueue, issue-19636/19638 kueuectl validation, issue-19639 TAS priority-aware domain selection).
- **Source files analysed**: all files in the list of the task, i.e. `raw/cve/CVE-2026-136451.md`, issue-15420, 15452, 19530-19532, 19535, 19537, 19541, 19544-19547, 19549, 19552, 19554, 19563, 19564, 19571-19574, 19593, 19606, 19608, 19616, 19636-19639, and pr-19187, pr-19525 … pr-19661 (the exact list given in the task). Read in full or by description: CVE-2026-136451; pr-19187, 19526, 19533, 19539, 19550, 19551, 19557, 19562, 19567, 19569, 19570, 19619, 19620, 19633, 19634, 19658, 19661; issue-19532, 19537, 19552, 19571, 19573, 19636, 19638.

**Pages updated (no new pages created)**
- `metrics.md`: `kueue_admitted_active_workloads` rebuild now clears and refills under the cache lock with a per-ClusterQueue mutex (pr-19533).
- `debugging-guide.md`: four new symptom rows (gauge drift, TAS node-failure eviction panic, 403 on `/finalizers`, ownerless evicted Workload).
- `multikueue.md`: kubeconfig load failure after restart now leaves the worker tracked as disconnected (pr-19539); elastic-job prebuilt-slice race and backports, leak check for unadopted slices (pr-19551/19555/19569, issue-19571).
- `integration-spark.md`, `provisioning-request.md`: manager RBAC for `sparkapplications/finalizers` and `provisioningrequests/finalizers` under `OwnerReferencesPermissionEnforcement` (pr-19562, pr-19633).
- `fair-sharing.md`: equal-share sibling Cohort tie-break by candidate ordering (pr-19658); flagged Alpha `FairSharingPreemptWithinClusterQueueFallback` on release-0.20 (pr-19567).
- `dra.md`: per-node Pod counting and unbound-Pod device holds under `KueueDRADeviceFeasibility` (pr-19620, pr-19634).
- `topology-aware-scheduling.md`: node-failure eviction with custom metric labels (pr-19187).
- `workload.md`: ownerless evicted unadmitted Workloads release quota (pr-19661).
- `security.md`: CVE-2026-136451 (Keycloak Operator secret-derived hashes), corpus 875 → 876, Medium 321 → 322.
- `index.md`: snapshot header, CVE count, fair-sharing blurb.

**Left open / unverified**: main-branch stage of `FairSharingPreemptWithinClusterQueueFallback` (only the release-0.20 Alpha pick was read); pr-19661 was read from its description and AI summary, not the diff; the `SkipChildJobSuspension` child-job race (issue-19571/19572) is closed but no fix PR is in this batch.

## 2026-11-24

### Ingest of data-collection 864538906803cee5ad05183d8917c495b4afafd8 (kueue@243782aff): 20 CVEs, ~670 issues/PRs

- **Date**: 2026-11-24
- **Data-collection commit**: 864538906803cee5ad05183d8917c495b4afafd8 (`[data-collection] 692 new,628 updated items from kubernetes-sigs/kueue, kueue@243782aff`)
- **Method**: of the 692 new files, 20 are CVEs, 446 are merged PRs and 39 are closed-completed issues; 74 open issues, 96 open PRs and 17 closed-unmerged PRs were excluded. About 300 of the merged PRs are release-branch cherry-picks, test-table refactors (`Use maps for test cases`, `Remove redundant ... gate enabling`), logging-policy alignment, dependency bumps, release prep or CI/flake fixes; they were skimmed by title and not used. Many substantive fixes (kueuectl flags, importer, status guard, MultiKueue removal cleanup, LimitRange `max`) were already in the wiki from the previous ingest, so only the genuinely new details were added. Alpha/unreleased work (PreemptionLimit CRD and gate, time-based preemption filters API, `spec.priorityBoost`, WAS planner routing, CapacityBufferConfig backoff validation, PartialPreemption internals) was left out except for a short flagged note on partial preemption in [integration-spark](integration-spark.md).
- **Source files analysed**: the 692 new files of that commit (`git show --name-only --diff-filter=A 86453890 -- raw`). Files read in full or by description: CVE files (all 20); pr-15237, 15484, 15490, 15565, 15299, 15336, 15433, 15514, 15248, 15348, 18895, 18921, 18931, 18949, 18959, 18977, 18984, 18997, 19001, 19011, 19014, 19026, 19048-19055, 19063, 19078, 19088, 19158, 19167, 19169, 19172, 19173, 19177, 19208, 19224, 19249, 19250, 19251, 19254, 19259, 19270, 19275, 19296, 19306, 19321, 19338, 19370, 19393, 19394, 19412; issue-14611, 14991, 15171, 18938, 18996, 19161, 19324, 19516. Full list: 692 files, `raw/cve/CVE-2026-100975` … `CVE-2026-97187`, issue-13416 … issue-19524, pr-15237 … pr-19523.

**Pages updated (no new pages created)**
- `dra.md`: new section on the CEL device check (backtracking search with 1,000,000-visit limit, `allowMultipleAllocations` input, `allocationMode: All` needs a match, `KueueDRAIntegrationPrioritizedList` Beta with its `KueueDRAIntegration` dependency), duplicate counter/capacity sources, DeviceClass create/delete requeue.
- `feature-gates.md`: `KueueDRAIntegrationPrioritizedList` Beta/on in v0.21; new `AnnotationKeysToCopy` row (Beta/on).
- `job-framework-interface.md`: `integrations.annotationKeysToCopy` semantics; `ApplyDefaultForSuspend` / `ApplyDefaultForManagedBy` respect `managedJobsNamespaceSelector`.
- `elastic-jobs.md`, `integration-spark.md`: pending scale-up slice follows scale-down below `minCount`; Spark first slice all-or-nothing; flagged Alpha partial-preemption note (Spark, Ray).
- `workload-resource-adjustment.md`: `maxLimitRequestRatio` now validated (replaces the "gap" note).
- `scheduler-internals.md`: earliest `retryAt` preserved across assignment recomputation.
- `metrics.md`: LocalQueue pending metrics with a missing ClusterQueue; LocalQueue gauge resync on combined label and `stopPolicy` update.
- `importer.md`: flavor chosen by fit (nodeLabels, affinity, taints).
- `multikueue.md`: JAXJob prebuilt-Workload allowlist.
- `cluster-queue.md`: status-update guard fix (no writes when unchanged).
- `architecture.md`: Helm `NOTES.txt` and `kueue.managerConfigSource`.
- `dashboard.md`: LocalQueues without reservation data stay visible.
- `release-process.md`: v0.20.7 and v0.19.14 rows.
- `security.md`: second 2026-11-24 CVE wave (20 entries), corpus 855 → 875, severity recount.
- `index.md`: CVE count, DRA blurb.

**Left open / unverified**: the multikueue-Secret namespace rule in the new security section is not checked against code; `PartialPreemption` and PreemptionLimit remain Alpha/unreleased; the v0.19.14 row's "as far as release-0.19 has the code" is inferred from the cherry-pick PRs, not from CHANGELOG-0.19 line by line; DRA issue-19258 (search ignores other requests' device needs) is open.

### Ingest of data-collection 188137fab (kueue@5cccc136e): 32 CVEs, ~1,000 issues/PRs

- **Date**: 2026-11-24
- **Data-collection commit**: 188137fab57e7db9ce838502f952d77f4ec4fed0 (`[data-collection] 1068 new,519 updated items from kubernetes-sigs/kueue, kueue@5cccc136e`)
- **Method**: only PRs whose raw file shows `State: closed (merged)` were treated as shipped behaviour. Open, draft and closed-unmerged PRs and open issues were excluded (about 139 of the new PR files). The candidate list used at the start wrongly included such PRs, and a cleanup pass removed their claims from the TAS/scheduler/DRA pages. Some claims remain explicitly marked as unmerged or unverified (e.g. `PrioritySortingWithinCohort` GA, pr-18179; elastic replacement-Pod fix, pr-18099/pr-18530).
- **Source files analysed**: the 32 CVE files (CVE-2026-102339, -102340, -103002, -103506, -109797, -116472, -118760, -119115, -119572, -119573, -120091, -120306, -120307, -121374, -122310, -122986, -123047, -123059, -123810, -126643, -126802, -127073, -127077, -127080, -59185, -62284, -63121, -88982, -88984, -91163, -91168, -97373); issues and PRs under `raw/github/kubernetes-sigs__kueue/` as added in that commit: issue-12701 … issue-18873 (about 261 files) and pr-15406, pr-17896 … pr-18878 (about 775 files). The full file list is the task's file list for this commit (`git show --name-only 188137fa -- raw`).

**Pages updated (no new pages created)**
- `security.md`: 2026-11-24 wave section (32 CVEs by theme, none a Kueue advisory); corpus 803 → 855.
- `security-authn-authz.md`, `security-code-patterns.md`, `security-injection-and-input-validation.md`, `security-information-disclosure.md`, `security-denial-of-service.md`, `security-supply-chain.md`, `security-best-practices.md`: new patterns, Kueue-specific checks and review checklist items from the CVEs.
- `multikueue.md`: quota automation removed in v0.21; ClusterProfile Beta and late CRD install; reconnect resync (skipped reads, low-priority requeue); retry with no cluster connected; worker removal; pending messages; DRA CEL skip on manager; `--cascade=orphan`; Ray slice repointing.
- `dynamic-quota-orchestration.md`: opt-in effective quota expiration; `DistributionIncomplete`; subtree handoff; local-capacity and MultiKueue capacity providers.
- `concurrent-admission.md`: Policy removal cleanup; no Variants for finished/deleting Parents; labels not shared; no re-eviction of evicted Variants; Parent-once pending counts.
- `topology-aware-scheduling.md`: ancestor-capacity tie-break, preferred-affinity score fixes, node-label match, cordoned-node replacement, unhealthy-node cleanup, second-pass quota, elastic topology rejections, AppWrapper equivalence, StatefulSet refresh, GA gates.
- `dra.md`: `excludeDeviceClassNames`, CEL check skips (MultiKueue), pool eligibility, missing-DeviceClass rejection.
- `scheduler-internals.md`, `borrowing-and-lending.md`: FlavorFungibility preemption+borrowing merge across resources (pr-18823); toleration non-mutation; usage on flavors without quota counted as borrowed.
- `cache-architecture.md`, `queueing-strategy.md`, `cohort.md`, `cluster-queue.md`, `local-queue.md`, `metrics.md`: elastic slice charged once, assumed-Workload deletion, Namespace-lookup retry, cohort notification rules, terminating-ClusterQueue and LocalQueue metric lifecycle, creation-latency histogram.
- `preemption.md`, `fair-sharing.md`, `admission-fair-sharing.md`, `configurable-preemptions.md`: boost re-evaluation, second-pass quota, per-ClusterQueue entry iteration, timed requeue and requeue on PreemptionConfig change (pr-19011).
- `resource-flavor.md`, `workload-priority.md`, `workload-resource-adjustment.md`, `admission.md`: flavor `nodeLabels` match rule, atomic queue+priority update, `WorkloadPriorityClassWatchesWorkloads`, LimitRange pod-max check, evict-before-backoff, deleted-Workload handling.
- `integration-batchjob.md`, `integration-plain-pod.md`, `integration-leaderworkerset.md`, `integration-statefulset.md`, `integration-spark.md`, `integration-rayjob.md`, `integration-appwrapper.md`, `integration-argo-workflow.md`, `integration-trainjob.md`, `integrations.md`, `job-framework-interface.md`: AlreadyExists race, int32 label bound, stale Pod requests, LWS container mutation and `groupIdentity: Hash` rejection, StatefulSet name fallback gate, elastic Spark/Ray fixes, `ReconcileGenericJob` split, v0.21 roll-up.
- `elastic-jobs.md`, `wait-for-pods-ready.md`, `provisioning-request.md`, `failure-recovery.md`, `workload-max-execution-time.md`, `admission-check.md`, `webhooks.md`, `workload.md`, `manage-jobs-selectively.md`: slice charging, optional `timeoutSeconds`, ProvisioningRequest container handling, grace-period unit fix, unique `podSetUpdates`, `Evict` nil-admission fix, removal of `ManagedJobsNamespaceSelectorAlwaysRespected`.
- `feature-gates.md`: 2026-11 batch of GA/removed/Beta/new gates and release-branch-only gates.
- `release-process.md`, `architecture.md`, `api-versions.md`: v0.19.11–13 and v0.20.4–6 rows, fix-to-patch-release table, release automation, `/convert` fix.
- `kueuectl.md`, `dashboard.md`, `testing.md`, `testing-integration.md`, `reviewers.md`, `reviewer-mbobrovskyi.md`: annotation-scan warning, KueueViz disclosure fix, `ginkgo.Ordered` removal and `StartManagerForSpec`, reviewer self-nominations, PR-evidence skills.
- `index.md`: snapshot header (2026-11-24, 855 CVEs), feature-gates blurb.

**Left open / unverified**: gate stages for `PartialPreemption` and `KueueDRAExcludeDeviceClasses` come from release notes only; `/convert` fix on release-0.19 not checked; LimitRange `maxLimitRequestRatio` (issue-18800) has no fix; the `PreemptionConfig` preemptor-hash-field set (pr-18492) is not merged.

## 2026-10-28

### v0.20.3/v0.19.10 batch: fair-preemption nominal claim at AlmostLCA, UnrecordableResourceUsage, elastic-slice PodsReady/quota pre-credit, TAS rank-offset defaults, DRA/DQO hardening, MultiKueue LWS/Pod/reconnect fixes, kueuectl pass-through, opt-in NetworkPolicies

**Date**: 2026-10-28

**Data-collection commit**: `01b5cb371e33623c5b749c93af6404330b33af6b` (`[data-collection] 377 new,337 updated items from kubernetes-sigs/kueue, kueue@966f00d21`)

**Operator**: Claude Code standing wiki ingest, run as five parallel slices with page ownership:
- core scheduling
- TAS/WAS
- elastic/PodsReady/DRA/DQO/Ray
- integrations/MultiKueue
- tooling/security/release/testing

Cross-slice facts were relayed between slices or applied by the coordinator (`job-framework-interface.md` PodsReady signature, `multikueue-orchestrated-preemption.md` rename, Kubeflow/TrainJob offset details).

**Provenance notes**:
- **Backports**: most merged PR files in this batch are release-branch backports. Their substance came from main-branch originals that merged in this window but are modified files, not new ones: pr-13307, 14142, 14577, 16522, 16578, 16612, 16662, 16684, 16754, 16857, 16982, 17019, 17059, 17101, 17117, 17153, 17161, 17195, 17200, 17207, 17343, 17361, 17382, 17398, 17419, 17420, 17451, 17460, 17523, 17536, 17537, 17543, 17550.
- **Code checks**: code facts and gate stages were checked at kueue@966f00d21 (`raw/kueue`).
- **Release attribution**: comes from `CHANGELOG-0.20.md` (v0.20.3) and `CHANGELOG-0.19.md` (v0.19.10), prepared in pr-17614 / pr-17613. Fixes merged to release branches after those cuts are marked "pending next patch".
- **pr-16175**: `pr-16175.md` still says *open*, but the commit `bd6e48078` (#16175) is on main in kueue@966f00d21. The wiki records it as merged on main plus release-0.20 (pr-17845).
- **Triage**: open issues/PRs, closed-unmerged PRs, KEP/WIP, CI/flake, dependency bumps and release bookkeeping were triaged by title, labels and description. They were not written as shipped behaviour, except where they change a documented developer workflow.

**Source files analysed** (377 new files):
- 8 CVE files in `raw/cve/`: CVE-2025-30050, CVE-2026-102649, CVE-2026-113788, CVE-2026-114636, CVE-2026-114638, CVE-2026-114640, CVE-2026-115356, CVE-2026-83938.
- 86 issues in `raw/github/kubernetes-sigs__kueue/` (`issue-N`): 12633, 12722, 12750, 12757, 12841, 12910, 12913, 12997, 13035, 13036, 13090, 13125, 13129, 13159, 13228, 13238, 13242, 13306, 13424, 13432, 13541, 13589, 13608, 14573, 15211, 17553, 17556, 17557, 17562, 17583, 17586, 17587, 17597, 17601, 17612, 17622, 17628, 17630, 17633, 17635, 17637, 17684, 17697, 17701, 17702, 17705, 17707, 17717, 17726, 17728, 17732, 17735, 17748, 17749, 17750, 17753, 17761, 17762, 17763, 17764, 17767, 17768, 17769, 17773, 17775, 17776, 17777, 17783, 17795, 17796, 17806, 17808, 17813, 17814, 17819, 17837, 17840, 17861, 17863, 17873, 17877, 17878, 17890, 17891, 17892, 17894.
- 283 PRs (`pr-N`): 17497, 17554, 17555, 17558, 17559, 17560, 17561, 17563, 17564, 17565, 17566, 17567, 17568, 17569, 17570, 17571, 17572, 17573, 17574, 17575, 17576, 17577, 17578, 17579, 17580, 17581, 17582, 17584, 17585, 17588, 17589, 17590, 17591, 17592, 17593, 17594, 17595, 17596, 17598, 17599, 17600, 17602, 17603, 17604, 17605, 17606, 17607, 17608, 17609, 17610, 17611, 17613, 17614, 17615, 17616, 17617, 17618, 17619, 17620, 17621, 17623, 17624, 17625, 17626, 17627, 17629, 17631, 17632, 17634, 17636, 17638, 17639, 17640, 17641, 17642, 17643, 17644, 17645, 17646, 17647, 17648, 17649, 17650, 17651, 17652, 17653, 17654, 17655, 17656, 17657, 17658, 17659, 17660, 17661, 17662, 17663, 17664, 17665, 17666, 17667, 17668, 17669, 17670, 17671, 17672, 17673, 17674, 17675, 17676, 17677, 17678, 17679, 17680, 17681, 17682, 17683, 17685, 17686, 17687, 17688, 17689, 17690, 17691, 17692, 17693, 17694, 17695, 17696, 17698, 17699, 17700, 17703, 17704, 17706, 17708, 17709, 17710, 17711, 17712, 17713, 17714, 17715, 17716, 17718, 17719, 17720, 17721, 17722, 17723, 17724, 17725, 17727, 17729, 17730, 17731, 17733, 17734, 17736, 17737, 17738, 17739, 17740, 17741, 17742, 17743, 17744, 17745, 17746, 17747, 17751, 17752, 17754, 17755, 17756, 17757, 17758, 17759, 17760, 17765, 17766, 17770, 17771, 17772, 17774, 17778, 17779, 17780, 17781, 17782, 17784, 17785, 17786, 17787, 17788, 17789, 17790, 17791, 17792, 17793, 17794, 17797, 17798, 17799, 17800, 17801, 17802, 17803, 17804, 17805, 17807, 17809, 17810, 17811, 17812, 17815, 17816, 17817, 17818, 17820, 17821, 17822, 17823, 17824, 17825, 17826, 17827, 17828, 17829, 17830, 17831, 17832, 17833, 17834, 17835, 17836, 17838, 17839, 17841, 17842, 17843, 17844, 17845, 17846, 17847, 17848, 17849, 17850, 17851, 17852, 17853, 17854, 17855, 17856, 17857, 17858, 17859, 17860, 17862, 17864, 17865, 17866, 17867, 17868, 17869, 17870, 17871, 17872, 17874, 17875, 17876, 17879, 17880, 17881, 17882, 17883, 17884, 17885, 17886, 17887, 17888, 17889, 17893, 17895.

**Created**: none (depth added to existing pages).

**Updated: core scheduling**
- `fair-sharing.md`: new section on pr-13307. The preemptor's within-nominal claim is now evaluated at the AlmostLCA with each target, so a Cohort's own nominal quota counts. The pr-17034 text is marked superseded and shipped in v0.20.3/v0.19.10.
- `preemption.md`: pr-13307 bullet; pr-17746 preemption log-level and message changes; release attribution.
- `borrowing-and-lending.md`, `cohort.md`: what pr-13307 means for a Cohort's nominal quota as a preemption claim.
- `scheduler-internals.md`: the issue-16486 gap is replaced by the pr-17195 `UnrecordableResourceUsage` mechanism. Also:
  - pr-17161 `replacementFor` hash key; pr-16662 cross-reference.
  - pr-17746 logging summary.
  - TAS cross-references.
  - `LogLevelForSchedulerMainLoop` exists on release branches only.
- `debugging-guide.md`: full list of pr-17746 level, message and key changes; pr-17782 `prev*`→`previous*` key renames; a "fixed in v0.20.3 / v0.19.10" table; a refreshed pending table.
- `metrics.md`: pr-14577 Workload custom labels on `kueue_admitted_workloads_total` / `kueue_admission_wait_time_seconds` (main). pr-17856 late-admission-report bug and the invariant that only the cache writes the custom-label store.
- `configurable-preemptions.md`: new `PreemptionConfigPriorityClassSelector` section (pr-16684/pr-17019): API fields, `In`/`NotIn` semantics, filter code, YAML. The KEP text and the API disagree on field placement; the page notes this.
- `unadmitted-workloads-observability.md`, `admission.md`: `UnrecordableResourceUsage` reason and severity order; `DRAResourcesUnresolved` Warning event (pr-16857).
- `workload.md`: `resourceUsage` semantics after pr-17195; DRA event; `PodSetsCounts` invariants (pr-17573/17727/17810).
- `cache-architecture.md`: the cache owns Workload entries in the custom-label store (pr-17856); release attribution.
- `cluster-queue.md`, `workload-priority.md`: release attribution. `cluster-queue.md` also gets the CapacityProvider `observedGeneration` note.

**Updated: TAS / WAS**
- `topology-aware-scheduling.md`:
  - Default `pod-index-offset` for grouped Kubeflow v1/MPIJob/TrainJob (pr-17689, pr-17862).
  - `runLauncherAsWorker` MPIJob regression fix and new webhook rule (pr-17640).
  - New section "Which PodSet failure is reported" (pr-17579, pr-17398).
  - Elastic predecessor usage removed once, with the `released` set moved to `ClusterQueueSnapshot` (pr-17460).
  - Shipped v0.20 topology-spreading semantics (pr-16578), correcting the earlier "rejected" claim.
  - Brief WAS additions marked Alpha `SchedulerLibraryDeepIntegration`.
  - Release attribution.
- `gang-scheduling.md`: WAS virtual PodGroup/CompositePodGroup tree replaces the single Workload-wide virtual gang (Alpha).

**Updated: elastic / PodsReady / DRA / DQO / Ray**
- `elastic-jobs.md`:
  - Shrinking-PodSet quota is credited first during slice replacement (pr-16662, shipped).
  - PodsReady stays on the admitted slice during a pending scale-up (pr-17643, pr-16754).
  - Replacement slices get their own equivalence-hash class (pr-17161); issue-14230 gap closed.
  - Shared slice lookup (pr-17690).
- `wait-for-pods-ready.md`: where `reconcilePodsReadyCondition` writes the condition (pr-17610); elastic-slice PodsReady rules; behaviour with `WorkloadLevelWaitForPodsReady` off (pr-17451).
- `integration-rayjob.md`: `RayClusterHeadPodReady` (Beta/on on main for 0.21, Alpha/off on 0.20/0.19; needs KubeRay ≥ 1.3.0) with a per-branch table (pr-17591).
- `dra.md`: CEL availability uses only complete, latest-generation pools (pr-17649, issue-14573); DeviceClass events reach LimitRange-defaulted requests (pr-17803); `DRAResourcesUnresolved` Warning event (pr-16857).
- `dynamic-quota-orchestration.md`: per-flavor aggregated-resource limit fails discovery (pr-17698); stale CapacityProvider generations rejected via the `ObservedGeneration` contract (pr-17523).
- `workload-resource-adjustment.md`: DeviceClass changes with LimitRange defaults (pr-17803); release attribution.

**Updated: integrations / MultiKueue**
- `multikueue.md`: four additions:
  - Resync after a worker watch reconnects (pr-16175 on main, pr-17845 on 0.20), replacing the old "reconnect does not relist" note.
  - Shared remote LWS cleanup (pr-16612).
  - `MultiKueueLocalStatusResetter` manager Pod status reset after requeue (pr-17420).
  - batch/Job `status.failed` clamp (pr-17059).
- `integration-batchjob.md`: `mergeJobStatus` clamps `failed` to max(local, remote) (pr-17059; v0.20.3/v0.19.10).
- `integration-leaderworkerset.md`: new MultiKueue section: adapter interfaces, shared remote LWS kept until its last group leaves, scale-down only shrinks remote replicas.
- `integration-plain-pod.md`: MultiKueue `SyncJob` status copy, `ResetLocalStatus` / `hasRemoteStatus` rules, why pod groups are excluded.
- `job-framework-interface.md`:
  - Table of optional MultiKueue adapter interfaces.
  - The job is requeued when its Namespace is missing from the cache (pr-16982 root cause of the PaddleJob timeout).
  - Action-required signature change `PodsReady(ctx, c, ...PodsReadyOption)` with `WithWorkload`/`PodsReadyWorkload` (pr-16754, coordinator).
- `manage-jobs-selectively.md`: `ManagedJobsNamespaceSelectorAlwaysRespected` is GA and locked on since v0.19.0; Namespace cache-miss retry.
- `integration-trainjob.md`: dry-run Workload uses `generateName` (pr-17563). Grouped-template `pod-index-offset: "0"` default in `ReplicatedJobPatch` (pr-17862).
- `integration-kubeflow.md`: the PaddleJob flake's root cause is in the shared framework. Offset defaults for grouped Kubeflow v1/MPIJob and the `runLauncherAsWorker` webhook rule (pr-17689, pr-17640).
- `integration-spark.md`: fixed PodSet order and length check (pr-17382, refactor only).
- `integration-statefulset.md`, `integrations.md`: release attribution for v0.20.3/v0.19.10; list of fixes merged 2026-10-21 to 2026-10-27.
- `multikueue-orchestrated-preemption.md`: `syncPreemptionGateStates` renamed `removeOrphanedPreemptionGateStates` (pr-17343; coordinator).

**Updated: tooling / security / release / testing**
- `kueuectl.md`: new section on pass-through commands: `kubectl` re-exec and the alias table with `cohort`/`co` and `topology`/`topo` (pr-17708, main only). Aliases need CRD `shortNames`.
- `dashboard.md`: secondary informers gated on `watch` (pr-17207); `--listen`/`--log-level` flags (pr-16522); NetworkPolicy port coupling; owner-reference and flavor fixes; reviewer scope.
- `security.md`: corpus is now 803 files; counts recomputed; 2026-10-28 wave section; NetworkPolicy wording corrected.
- `security-authn-authz.md`: opt-in NetworkPolicies (pr-14142: ports, Helm derivation, ingress-only rationale); long-lived WebSocket session re-checks.
- `security-code-patterns.md`, `security-best-practices.md`, `security-information-disclosure.md`, `security-injection-and-input-validation.md`: new patterns and checklist items from the 8 CVEs.
- `security-supply-chain.md`: Dependabot `pull_request_target`→`pull_request` and its remaining guards; SLSA still open; `network-policies.yaml` release artifact.
- `release-process.md`:
  - v0.20.3/v0.19.10 rows; the pending list reconciled with the CHANGELOGs.
  - Cherry-pick script behaviour (pr-17200/17577/17607). The script uses `git commit-tree` and `cherry-pick --no-commit`, not `merge --squash` as the PR text says.
  - `/set-release-note` parsing; dry runs don't touch the release issue; release-branch README links.
  - Kubernetes 1.34 dropped (pr-17807).
- `feature-gates.md`: `RayClusterHeadPodReady` added; `FairSharingPreemptWithinNominal` semantics updated (pr-13307); `LogLevelForSchedulerMainLoop` corrected to release branches only; `PreemptionConfigPriorityClassSelector` is an API type under `ConfigurablePreemptions`, not a gate; stage table checked at kueue@966f00d21.
- `testing.md`, `testing-e2e.md`, `testing-integration.md`:
  - Helm built only for the e2e targets that use it (pr-17882); background e2e compile (pr-17822).
  - `e2e-timing` per-step logs and the `errexit` gotcha (pr-17704); NetworkPolicy e2e suite; upstream secretreader image (pr-17686).
  - Webhook wait / teardown order; four flake-avoidance rules; verify-workflow changes.
- `kueue-overview.md`: supported Kubernetes 1.35+; new landing README; uninstall order (delete Kueue objects before uninstalling, pr-17766).
- `reviewers.md`, `reviewer-mbobrovskyi.md`: kannon92 added as dependency-approver; scoped KueueViz reviewers; `AGENTS.md` contribution workflow (pr-17361); pr-17708 `shortNames` review.
- `architecture.md`, `performance-and-scale.md`: v0.20.3/v0.19.10 shipping status; log-level gate on release branches.
- `index.md`: header snapshot now kueue@966f00d21 / 803 CVEs; refreshed blurbs for configurable-preemptions, dynamic-quota-orchestration, multikueue, integration-rayjob, integration-leaderworkerset, kueuectl, security-authn-authz.

**Left open (could not verify)**:
- `FinalizeTerminatingPodGroups` stage on release-0.19: the v0.19.10 changelog says Beta/on, but the earlier page said Alpha/off. Local release-0.19 refs are too old to check; this is flagged on `feature-gates.md`.
- pr-17688 (0.19 backport of pr-17161): its description still mentions `SchedulingHashUnknown`, which main reverted before merge. Its code was not checked.
- Manual backports pr-17835/17839 (pr-17746), pr-17851 (pr-13307 on 0.19) and pr-17647 (pr-16612 on 0.19) were not diffed against main.
- pr-17621's "scheduler-library#63 enables quota preemption" comes from the description only; the WAS planner still rejects `Preempt`.
- pr-17649's "too few eligible devices → inadmissible, retried with backoff" comes from the PR description, not the code.
- The v0.19.10 changelog cites main PRs #16630/#17346 instead of their backports (pr-17582/pr-17407).

### Lint pass: cross-page consistency against kueue@3bbb8cce4

**Based on**: data-collection commit f1a75637 (kueue@3bbb8cce4). No new sources ingested.

**Method**: mechanical checks (links, orphans, index coverage, page format), then eight topic slices reviewed for contradictions between pages and against `raw/kueue` code, CHANGELOGs and raw PR/issue state. Only findings verified against the code or CHANGELOG were applied.

**Mechanical**:
- Dangling links to never-scraped issues (#14216, #13968, #10746, #14457, #13700, #15373, #5333) turned into plain `#N` references in `dra`, `integration-leaderworkerset`, `metrics`, `topology-aware-scheduling`.
- Removed the stray leading blank line before the H1 on `code-quality`, `reviewers` and four `reviewer-*` pages.

**Feature gates** (`feature-gates`, `index` tags and topic pages, checked against `kube_features.go`):
- `KubeRayAccountForRedisCleanup` and `MaxExecTime` never existed as gates. Max execution time is GA (v0.19) with no gate, and its tag is now [Stable].
- `AdmissionCheckRetry` is an API type, not a gate.
- `LocalQueueDefaulting` is removed (GA v0.17), so defaulting is unconditional and the "enable the gate" steps are gone.
- Gate names fixed: `FailureRecovery` → `FailureRecoveryPolicy`, `WorkloadPriorityBoost` → `PriorityBoost`.
- Stage fixes:
  - `KueueDRAIntegration` is Beta/on since v0.18, and DRA is tagged [Beta].
  - `MultiKueueOrchestratedPreemption` is tagged [Beta].
  - `AdmissionGatedBy` is Beta since v0.19.
  - `FairSharingReevaluatePreemptionCandidates` is Beta/on at 0.21 on main.
  - `TASHandleOverlappingFlavors` was registered Beta/on from the start.
  - `MultiKueueBatchJobClearingTTLSecondsAfterFinishedOnWorkerCluster` is Alpha/off in v0.20 too (#15126).
- `LowerPriorityBorrowersOnly` was never merged (PR #10211).

**API / behaviour**:
- v1beta2 names replace v1beta1 ones:
  - `cohortName`
  - `admissionChecksStrategy`
  - `priorityClassRef`, frozen only while quota is reserved
  - `topologyName`
  - `apiVersion: v1beta2` in the YAML examples
- Conditions and reasons:
  - There is no `Deactivated` condition. The workload is `Evicted` with reason `DeactivatedDueTo<Cause>`.
  - `Requeued` is the condition type; `WorkloadRequeued` is only the Go constant.
  - `PodsReady=False` uses the reasons `WaitForStart`/`WaitForScheduling`/`WaitForRecovery`.
  - A Rejected admission check deactivates the workload.
- Preemption:
  - `withinClusterQueue` accepts `LowerOrNewerEqualPriority`, not `Any`.
  - The pr-16695 candidate filter is `UsesTASNodesOf` for every trigger. The PR-description design (`UsesOverlappingTASCapacity`) never merged.
  - The configurable-preemption constructors are renamed.
- Scheduler and cache:
  - `Fit` may borrow, and `DeferredFit` was added.
  - "Additional heads" are second-pass Workloads.
  - `admit()` assumes the Workload into the live cache.
  - The requeue reasons are corrected.
  - `weightedShare` now saturates.
  - The Cohort-on-every-replica change is attributed to pr-17346.
- ConcurrentAdmission: `concurrentAdmissionPolicy`, one Variant per flavor, and the `workload-allowed-resource-flavors` annotation. The AFS config is the top-level `admissionFairSharing` block with `usageHalfLifeTime`, and `admissionScope` is ClusterQueue only.
- TAS:
  - Snapshot-time usage aggregation.
  - The ungater sets `nodeSelector`.
  - The `topologyAssignment` slice shape.
  - The `domainState` field names.
  - The log text and the `VirtualPodsForWorkload` name.
- MultiKueue: dispatchers nominate clusters and there is no capacity query. The current names appear next to the historical reconnect identifiers.
- Other fixes:
  - The PodSet cap is 18 (#12819).
  - MXJob was removed (v0.11).
  - The Visibility API has no Cohort endpoint and no wait estimate. KueueViz doesn't use it.
  - There is no `priority_class_source` metric label.
  - `kueue_admitted_until_ready_wait_time_seconds` gained its `_seconds` suffix.
  - The `kueue_pending_workloads` status values are listed.
  - The batch Job count is `min(parallelism, completions)`.
  - LWS size includes the leader.
  - JobSet has one PodSet per replicatedJob.
  - Argo goes through the pod integration.
  - StatefulSet is Stable.
  - The importer is pod-only and relabels Pods.
  - The job-framework registration API, `JobReconciler` and the webhook validation are corrected.
  - The webhook inventory, the scheduling-gate name and the ClusterQueue finalizer name are fixed.
  - `queueingStrategy` is mutable since v0.7.
  - The namespace selector always applies.
  - WaitForPodsReady is global and on by default, with `backoffLimitCount`.
  - GC deletes the owning job.
  - Failure recovery uses a fixed 1-minute threshold.
  - Elastic scale-down happens in place.
  - DRA quantities are not written into the spec.
  - The `kueuectl list workload` command is fixed.

**Releases / roster**:
- `FinishOrphanedWorkloads` downgrade and Helm/KueueViz fixes shipped in v0.16.8 / v0.17.3. The Cohort CPU-unit metric fix was never in 0.16. The v0.18.6/v0.19.2 headline list is scoped.
- Approvers are mimowo, sohankunkerkar and tenzen-y; gabesaba is emeritus (`reviewer-tenzen-y`, `reviewer-mimowo`).

**Developer workflow / security**:
- E2E make targets, folders, labels and NPROCS are rebuilt from `hack/make/test.mk`, and the k8s/envtest versions are bumped.
- Real CI job names were added.
- Test builders now point at `pkg/util/testing/v1beta2`, using `behavioral.*` timeouts.
- `E2E_RUN_ONLY_ENV` is marked historical.
- Logging levels: scheduler-cycle logs are V(3).
- Security pages:
  - CVE category and severity counts are recomputed over the 795-file corpus.
  - RBAC aggregation labels exist.
  - SLSA attestations and artifact signing are still open.
  - SBOM and OpenVEX already ship.
  - Repo paths are corrected (`config/components/...`, `go.mod`, `hack/tools/go.mod`).
  - Kueue reads files only from admin-controlled paths.

**Left open (could not verify)**:
- `job-framework-interface` items 4–5: condition propagation to the job, and deactivation on job backoff.
- `workload-priority`: the "priority-sorting within cohort" claim in the index blurb.
- `topology-aware-scheduling`: whether flavor overlap across *different* Topologies is unsupported. The aggregation code does not check the Topology name.
- `unadmitted-workloads-observability`: tier-1 precedence of `NoMatchingFlavor`/`WaitingForPodsReady`.
- `security-supply-chain`: whether registry.k8s.io images are signed.
- `visibility-api`: the wording of issue-1657 (positions exist; the per-Workload endpoint does not).
- `debugging-guide`: the log strings `Workload is inadmissible` and `Failed to admit workload`.
- `fair-sharing`: the cited `fair_sharing_iterator.go` line range.
- `concurrent-admission`: the KEP's Story 3 timeout.
- `failure-recovery`: whether the controller acts only on Kueue-managed Pods.

## 2026-10-21

### v0.20.2/v0.19.9 batch: partial-borrowing fair-sharing loop, initial-sync barrier, HoldAndDrain, reclaimablePods eviction, TAS fit/ungating/node-replacement fixes, KueueViz authz hardening

**Data-collection commit**: `f1a756376ee3bdf364d482900eef7183fb991a9e` (`[data-collection] 487 new,466 updated items from kubernetes-sigs/kueue, kueue@3bbb8cce4`)

**Operator**: Claude Code standing wiki ingest, run as four parallel slices with page ownership: core scheduling; TAS/DRA/elastic/WAS; integrations/MultiKueue; observability/API/tooling/security/CVEs. Fixes that crossed slices were relayed between slices or applied by the coordinator.

**Provenance notes**: most new PR files are release-branch backports. Their content came from the main-branch PRs that changed state to merged in this window; those are modified files, not new ones. About 48 such PRs were read, including:
- pr-14443, 14562, 15412, 16022, 16035, 16044, 16259, 16312, 16340, 16463
- pr-16474, 16482, 16483, 16535, 16630, 16647, 16653, 16728, 16767, 16771
- pr-16849, 16884, 16994, 17034, 17041, 17046, 17048, 17053, 17081, 17088
- pr-17090, 17093, 17104, 17105, 17108, 17119, 17121

Code facts and gate stages were checked at kueue@3bbb8cce4 (`raw/kueue` working tree). Release attribution comes from `CHANGELOG/CHANGELOG-0.20.md` (v0.20.2) and `CHANGELOG-0.19.md` (v0.19.9), both prepared 2026-10-15. Many fixes merged to the release branches after those tags; pages mark them "merged, not yet in a CHANGELOG / pending next patch".

**Source files analysed** (487 new files):
- 20 CVE files in `raw/cve/`: CVE-2026-103314, CVE-2026-105311, CVE-2026-105312, CVE-2026-110248, CVE-2026-112778, CVE-2026-113672, CVE-2026-113708, CVE-2026-113709, CVE-2026-113727, CVE-2026-47218, CVE-2026-53999, CVE-2026-65162, CVE-2026-65172, CVE-2026-77459, CVE-2026-77524, CVE-2026-77564, CVE-2026-77934, CVE-2026-87354, CVE-2026-92982, CVE-2026-94197.
- 95 issues in `raw/github/kubernetes-sigs__kueue/` (`issue-N`): 10767, 10768, 13078, 13518, 13641, 13842, 13919, 14266, 14372, 14374, 14401, 14413, 14437, 14535, 15323, 15400, 16640, 17133, 17134, 17138, 17139, 17142, 17149, 17156, 17164, 17177, 17178, 17193, 17203, 17213, 17221, 17232, 17233, 17248, 17251, 17253, 17254, 17256, 17270, 17271, 17279, 17280, 17281, 17287, 17290, 17297, 17301, 17302, 17303, 17305, 17306, 17334, 17344, 17345, 17347, 17350, 17356, 17363, 17372, 17378, 17379, 17384, 17385, 17396, 17401, 17409, 17411, 17412, 17415, 17418, 17422, 17427, 17430, 17432, 17438, 17462, 17465, 17470, 17482, 17485, 17492, 17494, 17498, 17518, 17519, 17521, 17522, 17524, 17525, 17531, 17532, 17533, 17534, 17542, 17544.
- 372 PRs (`pr-N`): 12653, 12676, 12791, 12834, 12996, 12998, 13341, 13483, 13498, 13544, 13545, 13556, 13609, 13743, 13744, 13801, 13846, 14008, 14125, 14215, 14238, 14328, 14469, 15010, 15175, 15208, 15239, 17129, 17130, 17131, 17132, 17135, 17136, 17137, 17140, 17141, 17143, 17144, 17145, 17146, 17147, 17148, 17150, 17151, 17152, 17153, 17154, 17155, 17157, 17158, 17159, 17160, 17161, 17162, 17163, 17165, 17166, 17167, 17168, 17169, 17170, 17171, 17172, 17173, 17174, 17175, 17176, 17179, 17180, 17181, 17182, 17183, 17184, 17185, 17186, 17187, 17188, 17189, 17190, 17191, 17192, 17194, 17195, 17196, 17197, 17198, 17199, 17200, 17201, 17202, 17204, 17205, 17206, 17207, 17208, 17209, 17210, 17211, 17212, 17214, 17215, 17216, 17217, 17218, 17219, 17220, 17222, 17223, 17224, 17225, 17226, 17227, 17228, 17229, 17230, 17231, 17234, 17235, 17236, 17237, 17238, 17239, 17240, 17241, 17242, 17243, 17244, 17245, 17246, 17247, 17249, 17250, 17252, 17255, 17257, 17258, 17259, 17260, 17261, 17262, 17263, 17264, 17265, 17266, 17267, 17268, 17269, 17272, 17273, 17274, 17275, 17276, 17277, 17278, 17282, 17283, 17284, 17285, 17286, 17288, 17289, 17291, 17292, 17293, 17294, 17295, 17296, 17298, 17299, 17300, 17304, 17307, 17308, 17309, 17310, 17311, 17312, 17313, 17314, 17315, 17316, 17317, 17318, 17319, 17320, 17321, 17322, 17323, 17324, 17325, 17326, 17327, 17328, 17329, 17330, 17331, 17332, 17333, 17335, 17336, 17337, 17338, 17339, 17340, 17341, 17342, 17343, 17346, 17348, 17349, 17351, 17352, 17353, 17354, 17355, 17357, 17358, 17359, 17360, 17361, 17362, 17364, 17365, 17366, 17367, 17368, 17369, 17370, 17371, 17373, 17374, 17375, 17376, 17377, 17380, 17381, 17382, 17383, 17386, 17387, 17388, 17389, 17390, 17391, 17392, 17393, 17394, 17395, 17397, 17398, 17399, 17400, 17402, 17403, 17404, 17405, 17406, 17407, 17408, 17410, 17413, 17414, 17416, 17417, 17419, 17420, 17421, 17423, 17424, 17425, 17426, 17428, 17429, 17431, 17433, 17434, 17435, 17436, 17437, 17439, 17440, 17441, 17442, 17443, 17444, 17445, 17446, 17447, 17448, 17449, 17450, 17451, 17452, 17453, 17454, 17455, 17456, 17457, 17458, 17459, 17460, 17461, 17463, 17464, 17466, 17467, 17468, 17469, 17471, 17472, 17473, 17474, 17475, 17476, 17477, 17478, 17479, 17480, 17481, 17483, 17484, 17486, 17487, 17488, 17489, 17490, 17491, 17493, 17495, 17496, 17499, 17500, 17501, 17502, 17503, 17504, 17505, 17506, 17507, 17508, 17509, 17510, 17511, 17512, 17513, 17514, 17515, 17516, 17517, 17520, 17523, 17526, 17527, 17528, 17529, 17530, 17535, 17536, 17537, 17538, 17539, 17540, 17541, 17543, 17545, 17546, 17547, 17548, 17549, 17550, 17551, 17552.

Of these, 255 are merged PRs; 169 of those target release branches or `website`. 158 items are open and 22 PRs were closed unmerged. Open, closed-unmerged, KEP/WIP, CI/flake, dependency-bump and release-bookkeeping items were triaged by title, labels and description and are not written as shipped behaviour.

**Created**: none (depth added to existing pages).

**Updated: core scheduling**
- `fair-sharing.md`:
  - issue-17022 is fixed by pr-17034 (`queueWithinNominalInRequestedResources`; backports pr-17349/0.20, pr-17390/0.19, after the tags). The within-nominal exemption now covers all requested resources.
  - `FairSharingReevaluatePreemptionCandidates` is Beta/on on main (pr-17285).
  - ZeroWeightBorrows backports (pr-17171, pr-17196).
  - pr-16738 shipped in v0.20.2 (#17031) and v0.19.9.
- `preemption.md` — new `ClassicalPreemptionCandidateOrderCache` section (pr-16340, issue-16338; backports pr-17295/17296). New TryNextFlavor ghost-quota fallback section (issue-10824, fixed by pr-16766; tests pr-17081/17394/17403). #16060 shipped in v0.20.2 / v0.19.9.
- `scheduler-internals.md` — new "Phase 0" wait for the initial cache sync (pr-16630/17455, issue-16624). Admission rollback uses `DeleteWorkloadIfUnchanged` (pr-17041/17474, issue-17040). Scheduling hash skipped for Infos outside the queue (pr-17461). Progress logs at V(3) on main (pr-17227).
- `cache-architecture.md` — initial-sync barrier; Cohort handlers run on every replica (pr-17346/17404/17407). Incremental per-LocalQueue pending counts (pr-17414/17448 and backports). Reserved Workloads look up their CQ from `status.admission` (pr-16728).
- `cluster-queue.md`, `local-queue.md`, `admission.md` — HoldAndDrain evicts admitted Workloads whose LocalQueue is held or deleted (pr-16728/17479/17480). Admission startup and cache-consistency guarantees.
- `cohort.md` — #17079/#17080 Cohort-cycle requeue fix shipped. Cohort event handlers on every replica.
- `workload.md`, `webhooks.md`, `wait-for-pods-ready.md`:
  - `reclaimablePods` no longer blocks eviction (pr-17147, fixes issue-14811; v0.20.2 #17215, v0.19.9 #17220).
  - Negative Pod overhead is rejected under `WorkloadValidateResourcesAreNonNegative` (pr-17090; #17201/#17202).
- `concurrent-admission.md` — flavor removal now evicts the parent even when another Variant is admitted (pr-17144/17337/17338, flake issue-16872).
- `multikueue-orchestrated-preemption.md` — `Closed` gate states are no longer written; a missing state means closed (pr-17157/17468/17469).
- `configurable-preemptions.md` — evaluation order aligned with the KEP (pr-17128); pr-17216 backport.
- `dynamic-quota-orchestration.md` — issue-16356 fixed on main by pr-16767 (`AggregationFailed`, 128-flavor cap).
- `borrowing-and-lending.md`, `workload-resource-adjustment.md`, `performance-and-scale.md` — release attribution; pr-15284 backported to 0.19 (pr-17354); narrow `adjustedFieldsDiffer` compare (pr-17424); event-path CPU fixes table; perf-scheduler generator (pr-16463).

**Updated: TAS / DRA / elastic / WAS**
- `topology-aware-scheduling.md`:
  - Rank-based ungating: Pods whose rank has no domain (pr-16771/17339/17341). `pod-index-offset: "0"` for groups indexed from 0 (pr-17289/17512/17516).
  - `Fits` counts Pod slots and earlier PodSets (pr-14443/17327/17335).
  - Required-topology message suffix (pr-17048; #17172/#17241).
  - Ghost-quota fallback; requests for resources no node publishes (issue-17164, closed without a code change).
  - Node replacement keeps the admitted count and usage when some Pods have succeeded (pr-17375/17502/17503).
  - `TASValidateWorkloadSliceSize` is GA (pr-17167).
  - Cold-start double-booking marked fixed (pr-16630).
  - WAS deep-planner flow rewritten (pr-16482, 16483, 17181, 17183, 17209, 17250, 17278/17286, 17397, 17400, 17499).
- `dra.md`:
  - Implicit `deviceclass.resource.kubernetes.io/<class>` name (pr-17141/17434).
  - A requeued Workload is paired with charges for its current generation (pr-14562; #17208/#17211).
  - DRA events replaced by V(3) logs (pr-17294 and backports).
  - DRA Info build skipped (pr-17424).
  - issue-14372 resolved.
  - Overhead now validated (pr-17090).
- `elastic-jobs.md`, `provisioning-request.md` — a replaced slice keeps ProvisioningRequests whose booking is still live (pr-17119/17359). KubeRay partial scale-up e2e (pr-16189/17224). Ray `MinCount` uses the clamped count (pr-16884).
- `gang-scheduling.md` — the virtual PodGroup now has callers (AddPodGroup / ScheduleWorkload / RemovePodGroup).

**Updated: integrations / MultiKueue**
- `integration-plain-pod.md`:
  - A single-Pod Workload evicted while still gated is requeued, and stuck ones are repaired on upgrade (pr-17053; #17173/#17204).
  - No new group Workload is built from terminating Pods (pr-17454/17501/17505).
  - Queue-name validation (#16972).
  - Role-hash and grace-period release wording.
- `integration-statefulset.md` — scale-to-zero keeps quota while owned Pods are active (pr-16044/17540/17541). Shared `ValidateQueueNameUpdate`. issue-14266 closed (fixed by #16320).
- `integration-leaderworkerset.md` — queue-name change rejected while any group Workload holds quota (pr-17255/17307/17310). LWS v1.0.0 needs no code change (pr-17504).
- `workload-priority.md` — the default WorkloadPriorityClass is skipped on updates to running Deployments/StatefulSets/LWS (pr-16474/17309/17313).
- `job-framework-interface.md` — a finished prebuilt Workload is not adopted (pr-16994/17529/17530). `kueue.x-k8s.io/workload` is always on the PodTemplate (pr-15412, main only). `clearAdmissionAfterEviction` depends on `IsSuspended()`.
- `integration-rayjob.md` — worker counts clamped to `minReplicas`/`maxReplicas` (pr-16884/17366/17367). MultiKueue RayService autoscaling and in-place Serve updates (pr-16259/17466, pr-17464/17513). Field-path fix shipped (#17097/#17205).
- `multikueue.md` — RayService worker autoscaling. ClusterProfile watch skipped when the CRD is absent (pr-17228/17360/17362). ClusterProfile v1alpha2 ACTION REQUIRED on main (pr-17331). `cqReconciler` quota-aggregation walkthrough (pr-17118).
- `integration-jobset.md` — eviction after a JobSet restart (pr-17147); JobSet v0.13.0 on main (pr-17132).
- `integrations.md`, `integration-spark.md`, `integration-kubeflow.md`, `integration-appwrapper.md` — batch summary; "released after snapshot" wording replaced with v0.20.2 / v0.19.9.

**Updated: observability / tooling / security**
- `dashboard.md`:
  - Authz fixes: `/ws/namespaces` watch gating (pr-17088), `/ws/cohorts` ClusterQueue names (pr-17246), SAR cache-key collisions (pr-17249), `KUEUEVIZ_AUTH_MODE` validation (pr-17143).
  - Shutdown: 30 s timeout (pr-17135) and graceful component shutdown (pr-17230).
  - Pods of pod-group Workloads are shown (pr-16849).
  - UI-fix table.
- `metrics.md`, `unadmitted-workloads-observability.md`:
  - Stale CQ series cleared (pr-16653). Custom-label gauge resync (pr-17046). LQ admitted-active metric after label change (pr-17336).
  - Per-LQ pending counts (pr-17414/17448). `ErrInvalidLocalQueueSelector` (pr-16647).
  - **[Alpha]** `MetricsAccessControl` (pr-16035/16535).
  - `SchedulingSimulationFailed` reason; V(3) logging and key renames (pr-17093/17294).
- `feature-gates.md` — re-verified at kueue@3bbb8cce4:
  - `TASValidateWorkloadSliceSize` GA.
  - `FairSharingReevaluatePreemptionCandidates` Beta.
  - New `MetricsAccessControl` (Alpha) and `ClassicalPreemptionCandidateOrderCache` (Beta on main, Alpha in backports).
  - `PodIntegrationVerifyRoleRequests` Alpha in v0.20.2 / v0.19.9.
- `debugging-guide.md` — one row per v0.20.2 / v0.19.9 fix. New "pending next patch" table. Scheduler logs now V(3) on main.
- `release-process.md`, `kueuectl.md` — v0.20.2 / v0.19.9 rows (v0.19.9 action required: invalid `localQueueSelector`, #16977). Release-automation changes (pr-17116, 17126, 17137, 17264–17266). Main action-required items (V(3) logs, Helm `managerConfig`).
- `api-versions.md` — `migrate-to-v1beta2.sh --resources` (pr-17159); v1alpha1 API reference (pr-17528); annotations reference (pr-17121).
- `architecture.md` — initial-sync wait; Helm `structuredOverrides` and the `--reuse-values` gotcha (pr-16312).
- `kueue-overview.md` — adopters list incl. Etsy (pr-17456).
- `testing.md`, `testing-integration.md`, `testing-e2e.md`, `testing-performance.md`, `code-quality.md` — `make verify` failure summary and skillsaw changes; `hack/make/*.mk` paths; GinkgoHelper closure exception; restart drops in-flight Events (pr-17282); MultiKueue perf floor (pr-17158); MultiKueue review skill (pr-17162).
- `reviewers.md`, `reviewer-gabesaba.md` — OWNERS and path filters rewritten; self-nomination checklist; agent instructions and skills.
- `security.md` and `security-*.md` — 2026-10-21 wave: 20 CVEs, none affecting Kueue or a module in `go.mod`; corpus now 795. New rules: option injection without `--`, plugin and search-path confinement, injective cache keys (the KueueViz SAR collision), authorizing secondary fields, the trusted-cache path. Metrics `accessControlMode: None` threat. In-repo KueueViz lessons table.
- `index.md` — header refreshed (scrape through 2026-10-21, kueue@3bbb8cce4, 795 CVEs). Blurbs updated for fair-sharing, multikueue-orchestrated-preemption, metrics, dashboard, release-process, debugging-guide, scheduler-internals, cache-architecture, security.

**Corrections**:
- The WAS deep planner is not inert: it places Fit-mode TAS Workloads and errors only on `Preempt`. `BuildVirtualPodGroup` now has callers.
- Ray: an absent `replicas` counts as `minReplicas`, not 0. Partial scale-up `MinCount` uses the clamped count.
- MultiKueue field is `spec.quotaManagement` (default `Manual`), not `spec.quotaAutomation.mode`.
- `FinalizeTerminatingPodGroups` is Beta/on since v0.20.0; it is Alpha/off only on release-0.19.
- StatefulSet scale-down function is `putWorkloadOnHold` (pr-15056 was never merged).
- #15955 is listed in CHANGELOG-0.20 under v0.20.0. This resolves the previous entry's "needs verification".
- pr-17107, pr-17016 and pr-16767 were listed as open; all three are merged.
- `kueuectl version` fix shipped in v0.20.2 / v0.19.9, not v0.20.1 / v0.19.8.
- pr-17104 fixes issue-17102, not issue-16276.
- Reviewer roster: gabesaba emeritus since 2026-06-01; sohankunkerkar approver.
- Makefile includes are under `hack/make/`.

**Contradictions flagged**:
- `ClassicalPreemptionCandidateOrderCache`: Beta/on on main vs Alpha/off in the 0.20/0.19 backports.
- pr-17289 review says the webhooks set `pod-index-offset`; the code sets it at job start.
- pr-17167's release note says "WorkloadSlice topology fields"; the fields are `spec.podSets[].topologyRequest`.
- pr-15142's description says LWS `setDefault` writes the workload annotation; the merged commit only adds tests.
- pr-17284's description says it adds an AGENTS.md workflow; the commit only deletes CLAUDE.md.
- pr-17093 added inadmissibility Warning Events; pr-17294 replaced them with logs before release.
- pr-17144 makes ConcurrentAdmission evict running parents on flavor removal, unlike plain ClusterQueues. The question is still open upstream (issue-17287).

**Out of scope** (read, excluded): CI/flake fixes and recalibration, test-helper consolidation beyond guideline level, dependency bumps, release prep/sync and website-only PRs, agent/skill tooling beyond contributor-facing make targets, the IsSchedulingTaint refactor (pr-17108, no behaviour change), and every open or closed-unmerged PR/issue as shipped content.

**Open items to revisit when fixed**:
- **Scheduling and quota:**
  - issue-17525: repeated fair-sharing preemptions when shares don't change.
  - pr-17194 / issue-16529: zero-lendable weighted share.
  - issue-16486 / pr-17195: `resourceUsage` overflow.
  - issue-17522 / pr-17523: stale DQO CapacityProvider status.
  - issue-17385 / pr-17386: a RuntimeClass event lists all pending Workloads.
  - issue-17203 / issue-17287: ConcurrentAdmission single-flavor limit and parent eviction.
  - issue-17213: Pods recreated by a JobSet restart run uncharged.
  - The release-0.19 backports of pr-16630 and pr-17041 are pending a manual cherry-pick (pr-17476 closed).
  - pr-17370/17371: V(3) logging gate on release branches.
  - `Cache.CohortStats` still has no cycle guard.
- **TAS / DRA / WAS:**
  - issue-13919: rank ordering with `TASPartialSlices` off.
  - pr-17182: issue-17164 follow-up.
  - issue-17378: NoExecute device taint.
  - issue-17379 / pr-17453: all-succeeded node marked unhealthy.
  - issue-17396: TryNextFlavor bypassed when TAS preemption is needed.
  - issue-17384 / pr-17388: DRA inflight charge dropped.
  - issue-13842 and issue-14401: DRA charge binding and DRA-supplied cpu/memory.
  - issue-17427, issue-17409, pr-17419, pr-17436: preferred topology under deep WAS.
  - pr-17161: replaced slice missing from the equivalence hash.
  - pr-17460: elastic predecessors in TAS preemption.
  - issue-17544 / pr-17545: negative ProvisioningRequestConfig backoff.
  - issue-17156: ProvisioningRequest admission when nodes are usable.
- **Integrations / MultiKueue:**
  - issue-17334 / pr-17383: Ray replica bounds in TAS and MultiKueue sync.
  - issue-17099: RayService pending RayCluster and upgrades.
  - issue-17542 / pr-17552: no event for refused prebuilt adoption.
  - issue-17485 and issue-17418 / pr-17420: MultiKueue pod-group quota and Pod status on the manager.
  - issue-14374 / pr-15239: adoption template compare.
  - issue-17133: MultiKueueClusterProfile to Beta.
  - issue-17521: queue-name change on active Deployments.
  - The pr-17255 queue-name check is cache-based and not atomic with reservation.
- **Observability / KueueViz:**
  - issue-17177 / pr-17207: secondary WebSocket informers.
  - issue-17531/17532/17533/17534 and issue-16276: KueueViz UI bugs.
  - issue-17356 / issue-17524 (pr-17260, pr-17457): LocalQueue counter bugs.
  - issue-17432 / pr-17459: client-certificate metrics authentication.
- **Releases:** issue-17279 / issue-17280 (v0.20.3 / v0.19.10) will ship the many branch fixes merged after 2026-10-15; update the "pending next patch" rows then.

### v0.20.0/v0.20.1 batch: fair-sharing loop fix, exact requests, flavor-scan state, TAS second-pass hardening, v1beta1 removal

**Data-collection commit**: `ed17da0cb28971da805a91773281f434fb601a70` (`[data-collection] 978 new,491 updated items from kubernetes-sigs/kueue, kueue@8922c563e`)

**Operator**: Claude Code, standing wiki ingest, run as four parallel slices with page ownership: core scheduling; TAS/DRA/elastic; integrations/MultiKueue; observability/API/tooling/CVEs. The observability slice forked a fifth agent for kueuectl, KueueViz, release and policy pages.

**Provenance notes**: raw files were read from the `ed17da0c` snapshot (extracted with `git show`), not the newer working tree. Code and CHANGELOG facts were read at kueue@8922c563e via `git -C raw/kueue show 8922c563e:<path>`; `raw/kueue` is a submodule whose working tree is at kueue@3bbb8cce4. The release-prep PR files (pr-16439/16440/16442/16916/16917) carry no changelog text, so release attribution comes from `CHANGELOG/CHANGELOG-0.{18,19,20}.md`. Where a page says a fix ships in v0.20.2 or v0.19.9, it says so explicitly "per CHANGELOG at kueue@3bbb8cce4, released after this snapshot".

**Source files analysed** (978 new files): 26 CVE files in `raw/cve/` (CVE-2026-101919, CVE-2026-103413, CVE-2026-103546, CVE-2026-105216, CVE-2026-105223, CVE-2026-105985, CVE-2026-106487, CVE-2026-106561, CVE-2026-106563, CVE-2026-107446, CVE-2026-108546, CVE-2026-108570, CVE-2026-109358, CVE-2026-18517, CVE-2026-18529, CVE-2026-18533, CVE-2026-18537, CVE-2026-26287, CVE-2026-55252, CVE-2026-55797, CVE-2026-71895, CVE-2026-7767, CVE-2026-86671, CVE-2026-92393, CVE-2026-95837, CVE-2026-95838); 176 issues in `raw/github/kubernetes-sigs__kueue/` (`issue-N`: 12944, 13055, 13151, 13357, 13599, 13781, 13866, 13957, 13991, 14007, 14013, 14015, 14035, 14134, 14186, 14274, 14317, 14371, 14373, 14438, 14486, 14978, 15172, 16346, 16352, 16353, 16354, 16356, 16359, 16363, 16366, 16367, 16368, 16373, 16384, 16386, 16391, 16393, 16405, 16427, 16443, 16445, 16450, 16451, 16453, 16454, 16455, 16457, 16471, 16475, 16477, 16478, 16486, 16497, 16498, 16499, 16504, 16513, 16515, 16517, 16518, 16525, 16526, 16529, 16530, 16534, 16536, 16547, 16559, 16573, 16588, 16590, 16604, 16610, 16615, 16623, 16624, 16629, 16638, 16639, 16643, 16644, 16645, 16646, 16649, 16657, 16661, 16664, 16665, 16666, 16673, 16676, 16680, 16694, 16708, 16729, 16732, 16733, 16734, 16736, 16748, 16749, 16769, 16775, 16782, 16783, 16784, 16785, 16786, 16789, 16794, 16802, 16806, 16825, 16827, 16832, 16840, 16855, 16861, 16862, 16866, 16867, 16872, 16873, 16875, 16876, 16877, 16885, 16887, 16896, 16899, 16900, 16901, 16902, 16906, 16909, 16920, 16924, 16925, 16929, 16938, 16958, 16959, 16970, 16974, 16980, 16983, 16985, 16990, 17011, 17020, 17022, 17026, 17033, 17040, 17043, 17044, 17045, 17047, 17054, 17061, 17066, 17073, 17074, 17085, 17096, 17099, 17102, 17103, 17106, 17112, 17113, 17115, 17120, 17122, 17125); 776 PRs (`pr-N`: 10727, 10774, 10776, 12640, 12678, 12680, 12683, 12684, 12714, 12728, 12767, 12774, 12786, 12839, 12840, 12946, 12948, 12961, 12962, 12963, 12964, 12965, 13014, 13026, 13062, 13063, 13064, 13108, 13244, 13271, 13294, 13316, 13375, 13420, 13433, 13469, 13477, 13481, 13525, 13546, 13555, 13559, 13564, 13616, 13621, 13622, 13635, 13642, 13668, 13671, 13672, 13673, 13706, 13719, 13754, 13755, 13761, 13763, 13775, 13795, 13805, 13844, 13851, 13853, 13896, 13903, 13920, 13945, 13956, 13970, 13995, 13996, 14027, 14036, 14094, 14095, 14110, 14150, 14193, 14283, 14293, 14295, 14296, 14334, 14340, 14343, 14344, 14348, 14405, 14410, 14411, 14414, 14415, 14416, 14439, 14440, 14441, 14443, 14444, 14445, 14446, 14448, 14449, 14520, 14990, 15040, 15092, 15106, 15107, 15111, 15199, 15215, 15222, 15228, 15264, 15265, 15269, 15280, 15281, 15282, 15283, 15286, 15316, 15318, 15320, 15355, 15365, 15371, 15372, 15376, 15387, 15391, 15402, 15403, 15413, 15427, 15432, 15454, 15518, 15520, 15551, 16340, 16341, 16342, 16343, 16344, 16345, 16347, 16348, 16349, 16350, 16351, 16355, 16357, 16358, 16360, 16361, 16362, 16364, 16365, 16369, 16370, 16371, 16372, 16374, 16375, 16376, 16377, 16378, 16379, 16380, 16381, 16382, 16383, 16385, 16387, 16388, 16389, 16390, 16392, 16394, 16395, 16396, 16397, 16398, 16399, 16400, 16401, 16402, 16403, 16404, 16406, 16407, 16408, 16409, 16410, 16411, 16412, 16413, 16414, 16415, 16416, 16417, 16418, 16419, 16420, 16421, 16422, 16423, 16424, 16425, 16426, 16428, 16429, 16430, 16431, 16432, 16433, 16434, 16435, 16436, 16437, 16438, 16439, 16440, 16441, 16442, 16444, 16446, 16447, 16448, 16449, 16452, 16456, 16458, 16459, 16460, 16461, 16462, 16463, 16464, 16465, 16466, 16467, 16468, 16469, 16470, 16472, 16473, 16474, 16476, 16479, 16480, 16481, 16482, 16483, 16484, 16485, 16487, 16488, 16489, 16490, 16491, 16492, 16493, 16494, 16495, 16496, 16500, 16501, 16502, 16503, 16505, 16506, 16507, 16508, 16509, 16510, 16511, 16512, 16514, 16516, 16519, 16520, 16521, 16522, 16523, 16524, 16527, 16528, 16531, 16532, 16533, 16535, 16537, 16538, 16539, 16540, 16541, 16542, 16543, 16544, 16545, 16546, 16548, 16549, 16550, 16551, 16552, 16553, 16554, 16555, 16556, 16557, 16558, 16560, 16561, 16562, 16563, 16564, 16565, 16566, 16567, 16568, 16569, 16570, 16571, 16572, 16574, 16575, 16576, 16577, 16578, 16579, 16580, 16581, 16582, 16583, 16584, 16585, 16586, 16587, 16589, 16591, 16592, 16593, 16594, 16595, 16596, 16597, 16598, 16599, 16600, 16601, 16602, 16603, 16605, 16606, 16607, 16608, 16609, 16611, 16612, 16613, 16614, 16616, 16617, 16618, 16619, 16620, 16621, 16622, 16625, 16626, 16627, 16628, 16630, 16631, 16632, 16633, 16634, 16635, 16636, 16637, 16641, 16642, 16647, 16648, 16650, 16651, 16652, 16653, 16654, 16655, 16656, 16658, 16659, 16660, 16662, 16663, 16667, 16668, 16669, 16670, 16671, 16672, 16674, 16675, 16677, 16678, 16679, 16681, 16682, 16683, 16684, 16685, 16686, 16687, 16688, 16689, 16690, 16691, 16692, 16693, 16695, 16696, 16697, 16698, 16699, 16700, 16701, 16702, 16703, 16704, 16705, 16706, 16707, 16709, 16710, 16711, 16712, 16713, 16714, 16715, 16716, 16717, 16718, 16719, 16720, 16721, 16722, 16723, 16724, 16725, 16726, 16727, 16728, 16730, 16731, 16735, 16737, 16738, 16739, 16740, 16741, 16742, 16743, 16744, 16745, 16746, 16747, 16750, 16751, 16752, 16753, 16754, 16755, 16756, 16757, 16758, 16759, 16760, 16761, 16762, 16763, 16764, 16765, 16766, 16767, 16768, 16770, 16771, 16772, 16773, 16774, 16776, 16777, 16778, 16779, 16780, 16781, 16787, 16788, 16790, 16791, 16792, 16793, 16795, 16796, 16797, 16798, 16799, 16800, 16801, 16803, 16804, 16805, 16807, 16808, 16809, 16810, 16811, 16812, 16813, 16814, 16815, 16816, 16817, 16818, 16819, 16820, 16821, 16822, 16823, 16824, 16826, 16828, 16829, 16830, 16831, 16833, 16834, 16835, 16836, 16837, 16838, 16839, 16841, 16842, 16843, 16844, 16845, 16846, 16847, 16848, 16849, 16850, 16851, 16852, 16853, 16854, 16856, 16857, 16858, 16859, 16860, 16863, 16864, 16865, 16868, 16869, 16870, 16871, 16874, 16878, 16879, 16880, 16881, 16882, 16883, 16884, 16886, 16888, 16889, 16890, 16891, 16892, 16893, 16894, 16895, 16897, 16898, 16903, 16904, 16905, 16907, 16908, 16910, 16911, 16912, 16913, 16914, 16915, 16916, 16917, 16918, 16919, 16921, 16922, 16923, 16926, 16927, 16928, 16930, 16931, 16932, 16933, 16934, 16935, 16936, 16937, 16939, 16940, 16941, 16942, 16943, 16944, 16945, 16946, 16947, 16948, 16949, 16950, 16951, 16952, 16953, 16954, 16955, 16956, 16957, 16960, 16961, 16962, 16963, 16964, 16965, 16966, 16967, 16968, 16969, 16971, 16972, 16973, 16975, 16976, 16977, 16978, 16979, 16981, 16982, 16984, 16986, 16987, 16988, 16989, 16991, 16992, 16993, 16994, 16995, 16996, 16997, 16998, 16999, 17000, 17001, 17002, 17003, 17004, 17005, 17006, 17007, 17008, 17009, 17010, 17012, 17013, 17014, 17015, 17016, 17017, 17018, 17019, 17021, 17023, 17024, 17025, 17027, 17028, 17029, 17030, 17031, 17032, 17034, 17035, 17036, 17037, 17038, 17039, 17041, 17042, 17046, 17048, 17049, 17050, 17051, 17052, 17053, 17055, 17056, 17057, 17058, 17059, 17060, 17062, 17063, 17064, 17065, 17067, 17068, 17069, 17070, 17071, 17072, 17075, 17076, 17077, 17078, 17079, 17080, 17081, 17082, 17083, 17084, 17086, 17087, 17088, 17089, 17090, 17091, 17092, 17093, 17094, 17095, 17097, 17098, 17100, 17101, 17104, 17105, 17107, 17108, 17109, 17110, 17111, 17114, 17116, 17117, 17118, 17119, 17121, 17123, 17124, 17126, 17127, 17128). About 600 are merged PRs, of which 314 are release-branch backports. Roughly 250 merged PRs and 60 issues were read closely; the rest (CI/flake/test-helper refactors, dependency bumps, release bookkeeping, website/agent-tooling, 221 open items) were triaged by title, labels and description.

**Created**: none (depth added to existing pages).

**Updated: core scheduling**
- `fair-sharing.md` — final-target verification (pr-16343, gate `FairSharingVerifyFinalTargets`, Beta/on; v0.20.1, v0.19.8) fixes the "own-workload" preemption loop (issue-14543), with its "own-only" limitation. Candidate pruning to the contested flavor-resources (pr-16738; issues 16665, 16666). Weighted-share edge-case table (pr-16487, pr-16488, pr-16528) and NaN metric semantics (pr-16581, pr-17057). Lendable capacity precomputed per Cohort (#15955).
- `preemption.md` — `GetPreemptionStrategyIterator`/`GetTargetsWithStrategy` with a `verify` hook (pr-16537); `preemption/common` renamed to `preemption/policy` (pr-16619); the borrowing-CQ limitation marked fixed (#16060); the `PreemptionGated` reason and dropped-status fix (pr-16627).
- `scheduler-internals.md` — `FlavorScanState` (pr-13956, pr-15432, pr-16766, pr-17069; gate `FlavorFungibilityPreserveScanProgress`). Zero-count PodSet retry (pr-16466). PodSet groups keyed by name (pr-16658). `isPreferred` ordering (pr-13616). Exact request arithmetic (pr-16479, pr-16492, pr-16527, pr-16672, pr-16682, pr-14520). AFS penalty gating (pr-13844). The `resourceUsage` MaxInt64 known gap (issue-16486).
- `admission-fair-sharing.md`, `local-queue.md` — entry-penalty leak and gating fixes (pr-12786, pr-13844), sub-milli usage (pr-13621, rounds down), zero/negative LocalQueue weight (pr-13481), lookup-error ordering fallback (pr-13433).
- `cohort.md`, `cluster-queue.md`, `cache-architecture.md`, `borrowing-and-lending.md` — Cohort cycles surfaced as `CohortCycleDetected` and synced to the queue manager (pr-16438); effective quotas on ClusterQueues and Cohorts (pr-15040, pr-15107); exact requests; per-flavor-resource borrowing judgement.
- `admission.md`, `workload.md`, `resource-flavor.md` — `quotaReleaseStrategy` revert; new cannot-admit reasons; `PerPodRequests`; `podSetUpdates` location correction; flavor in-place update rules (pr-13622).
- `configurable-preemptions.md` — build errors stop evaluation (pr-16374), overlapping-TAS-flavor candidates (pr-16695), typed references (pr-16598), evaluator cleanup (pr-17091).
- `dynamic-quota-orchestration.md` — PR stack history (pr-15199, pr-15283, pr-15286, pr-16349), `EffectiveResourceGroups` callers, 128-flavor-limit correction (issue-16356).

**Updated: TAS / DRA / elastic**
- `topology-aware-scheduling.md` — `SchedulerLibraryDeepIntegration` (Alpha, main only) and the four TAS modes; `SchedulerLibraryIntegration` now depends on `TopologyAwareScheduling`. Also:
  - NodePorts/hostPort in the simulator (pr-13555); mutable flavor tolerations.
  - Overlapping-flavor preemption candidates (pr-16695); spreading ban reporting (pr-16421); `sliceCount [4]int32` (pr-16350).
  - Slice-size/`subGroupCount` validation (pr-12728, pr-13108); slicing alongside grouping (pr-15111).
  - Non-adjacent group fixes (pr-16658, pr-17052); cross-PodSet device counting (pr-16625).
  - Elastic leader fixes (pr-16740, pr-16776, pr-14446).
  - Second-pass hardening (pr-16462, pr-16468, `OutdatedScheduleCycle` fencing).
  - Ungater ignores Pods outside the current assignment (pr-16788).
- `elastic-jobs.md` — within-cycle slice accounting, shrunken-minimum cap (pr-16371), `ElasticJobsViaWorkloadSlicesFlavorChangeFromZero` (pr-16400), ProvisioningRequest annotations (pr-16514), `workloadslicing.Manager` (pr-16780), MultiKueue replaced-slice finishing (pr-16473), metric registration (pr-16743), field-selector fix (pr-15365).
- `dra.md` — **Correction**: CEL selectors, AdminAccess and constraints are accepted, not rejected. AdminAccess requests are charged nothing (pr-13642). `firstAvailable` under `KueueDRAIntegrationPrioritizedList` with its strict same-resource contract (issue-13599 marked historical).
- `resource-transformer.md` (issue-14007, `multiplyBy` gotchas), `provisioning-request.md`, `admission-check.md` (`podSetUpdates` lives in `status.admissionChecks[]`), `workload-resource-adjustment.md` (per-Pod partial-admission scaling; corrected to say `Requests` are now exact), `gang-scheduling.md`.

**Updated: integrations / MultiKueue**
- `integration-plain-pod.md` — adoption-guard history (pr-13014 → revert pr-13945 → #13960, `PodIntegrationValidateGroupOwner` Beta/on). Role-hash forgery check at ungate (#13382, `PodIntegrationVerifyRoleRequests`). Shape-based PodSet ordering. Deletion-deadline fix (#16076). issue-16517 not implemented.
- `integration-statefulset.md`, `integration-leaderworkerset.md` — independent Pod/Workload reconcile branches (closes issue-14013), rollout gating, legacy finalizer cleanup removed (pr-13316), percentage `maxSurge` (pr-14405).
- `job-framework-interface.md` — `JobWithOnHold`; `SkipChildJobSuspension` (pr-16370, downgraded to Alpha by pr-16436); internal labels/annotations never inherited (pr-16779, pr-16881); queue-name validation on update; namespace-selector-aware defaulting (pr-13375); `ExtractPriority` takes a recorder.
- `multikueue.md` — `clientConnection` reuse for worker clients (pr-15280); autoscaling rejection and its messages (pr-13244, pr-13996, pr-16470); RayService `serveConfigV2` forwarding (pr-14036); replaced-slice recovery (pr-16473); kubeconfig-path gate Beta (pr-13706). **Correction**: the spec is copied unchanged, not stripped of `enableInTreeAutoscaling`.
- `integration-rayjob.md` — worker count is `replicas × numOfHosts`, absent replicas = 0 (pr-16897; **correction** of `× minReplicas`). RayService top-level suspend (pr-16870, ACTION REQUIRED) and validation field paths (pr-17060).
- `integration-spark.md` — `SUBMISSION_FAILED` no longer finishes the Workload (pr-16364); **correction**: dynamic allocation is allowed for elastic jobs.
- `workload-priority.md` (`WorkloadPriorityClassNotFound` event, pr-13775; defaulting Beta, pr-13719; nil priority, pr-14411), `wait-for-pods-ready.md` (`WaitForScheduling` eviction, pr-15372/pr-15402; issue-16366), `webhooks.md`, `local-queue-defaulting.md`, `manage-jobs-selectively.md`, `admission-gated-by-annotation.md` (**correction**: Beta/on since 0.19), `integrations.md` (cross-integration roll-up plus a new graduation-levels table from pr-16937/pr-17035), `integration-jobset.md`, `integration-kubeflow.md`, `integration-appwrapper.md`, `failure-recovery.md`.

**Updated: observability / API / tooling / security**
- `metrics.md` — execution-time histograms (pr-13420). Custom metric labels from Workload labels (pr-13469, pr-13635, pr-16730, pr-16670). Invalid `localQueueSelector` now fails startup (pr-16379, ACTION REQUIRED). Cohort subtree gauges (pr-16398, pr-16762). Pending-gauge refresh (pr-16833). Weighted-share NaN. `kueue_replaced_workload_slices_total` registration. Creation-latency metric GA (pr-16493).
- `unadmitted-workloads-observability.md` — Beta-by-default rationale (pr-13063); new reasons.
- `api-versions.md` — v1beta1 deleted on main (pr-16485, issue-13957); `storedVersions` gotcha; migration script changes (pr-16984); config `clientConnection` defaults 1000/1000; validation messages (pr-14445, pr-14449).
- `visibility-api.md` — v1beta2 paths and response shape; nil-priority 500 (pr-14411).
- `workload-max-execution-time.md` — **correction**: the field is immutable only while `Admitted=True`.
- `feature-gates.md` — stage table rebuilt and machine-checked against `kube_features.go` at kueue@8922c563e (119 gates). New "2026-10 batch" section with graduations and new gates. `SkipFinalizersForPodsSuspendedByParent` removed. `FairSharingReevaluatePreemptionCandidates` loop note updated to fixed. `MultiKueueRayInTreeAutoscaling` → `SkipChildJobSuspension` dependency. **Correction**: `MultiKueueBatchJobClearingTTLSecondsAfterFinishedOnWorkerCluster` is Alpha/off.
- `debugging-guide.md` — log facts; "metrics that lie" table; visibility 500 and v1beta2-migration triage; new tables of scheduling/TAS/integration symptoms and CLI/dashboard/test-suite symptoms.
- `kueuectl.md`, `dashboard.md`, `importer.md` — kueuectl fixes (pr-15376, pr-16510, pr-16531, pr-16609, pr-16667, pr-16850, pr-16981, pr-17055). KueueViz SubjectAccessReview authorization, WebSocket heartbeat (pr-13970) and empty-list `[]` rule (pr-16392, pr-16739, pr-16394, pr-16696). Importer fixes.
- `release-process.md` — eight-week cycle and tentative v0.20–v0.22 timelines (pr-14150); release table for v0.20.0, v0.20.1, v0.19.7, v0.19.8 and v0.18.11; v0.20 action-required list; ChatOps automation changes.
- `code-quality.md` — logging policy (pr-16725). **Correction**: per-object reconcile diagnostics are V(3). AI-assisted contribution rules (pr-10727); Snyk SHA1 false positive (issue-16866).
- `testing.md`, `testing-integration.md`, `testing-e2e.md`, `testing-performance.md`, `performance-and-scale.md`, `reviewers.md`, `reviewer-mimowo.md`:
  - Test-writing guidelines (pr-16723) and helper relocation to `test/util/behavioral/...`.
  - `verifyLogs` teardown check (pr-16793).
  - Helm e2e config parity (pr-16348, pr-17050) and TAS+DRA perf thresholds (pr-16652).
  - Client QPS correction and `HighMaxParallelismWithinReconcile`.
  - `/set-release-note` ChatOps.
- `security.md` and all `security-*.md` pages:
  - 2026-10 wave: 26 CVEs, none affecting Kueue or a module it ships.
  - New rules: CREATE-only validation, kubeconfig exec plugins, controller-identity fallback, redirect/`file://` SSRF, TLS off by default, 0666 file modes, CWE-407.
  - A Kueue example "failed parse ≠ no restriction" (pr-16379).
  - Role-hash forgery added as a second pod-group quota-bypass worked example.
  - KueueViz SAR model and the open `/ws/namespaces` gap.
- `index.md` — header refreshed; blurbs updated for api-versions, fair-sharing, admission-gated-by-annotation (**Beta**), integration-rayjob, metrics, debugging-guide, scheduler-internals, release-process, security (775 CVEs).

**Contradictions flagged**:
- Gate names differ between PR text and code; the pages follow the code. pr-13956 says `PreserveFlavorScanProgress` but the code has `FlavorFungibilityPreserveScanProgress`. pr-16343's AI summary says `FairSharingValidatePreemptionTargets` but the code has `FairSharingVerifyFinalTargets`.
- pr-13621 claims round-half-up; `MulByFloat` rounds down.
- pr-13622 says ResourceFlavor `nodeLabels` stays immutable, while the v0.20.0 changelog lists a change allowing updates. Both are noted.
- pr-16362's "automatically enables TAS" is true only of the test helper.
- The upstream custom-metric-labels guide is stale.
- pr-14227 calls `priority-boost` a label; the code has it as an annotation.
- The lendable-precompute fix (#15955) is in v0.19.7 and v0.18.11, but no 0.20 changelog lists it (needs verification).

**Out of scope** (read, excluded): CI/flake fixes and retries, test-helper reorganisation beyond the guideline-level summary, dependency bumps, main/website sync PRs, CodeRabbit/agent-instruction PRs, website-only docs (pr-16469, pr-16597, pr-16618, pr-16894), and every open or closed-unmerged PR/issue as shipped content.

**Open items to revisit when fixed**:
- **Scheduling and quota:**
  - issue-17022 / pr-17034: second fair-sharing loop, a "within nominal" mismatch.
  - issue-16529: zero `weightedShare` for a CQ borrowing only non-lendable resources.
  - issue-16486: `resourceUsage` capped at MaxInt64, causing endless retries.
  - issue-16356 / pr-16767: DQO with more than 128 flavors.
  - pr-17107: 0.20 backport of pr-16466.
  - pr-17016: 0.19 backport of #16060.
  - issue-16624: cold leader start double-books TAS nodes.
  - issue-17040: cache/API divergence on a client timeout.
- **TAS:**
  - pr-16771: rank-based ungating.
  - TAS+DRA per-node charging above node level.
  - issue-16265: leader/worker roles inferred from counts.
  - The WAS deep planner is inert.
- **Integrations:**
  - issue-16457: `SkipChildJobSuspension` Beta.
  - issue-16471: `annotationKeysToCopy`.
  - issue-16629: JobSet requeue memory growth.
  - issue-16970: wait-for-pods-ready `timeoutSeconds` wraparound.
  - issue-17099: RayService `rayClusterConfig`/`upgradeStrategy` not forwarded by MultiKueue.
  - issue-16736: adoption of a finished prebuilt Workload.
  - issue-16867: Kubeflow eviction quota timing.
  - issue-16985: RayJob TTL-retained Pods.
  - pr-16884: Ray min/max replica bounds.
- **KueueViz:** issue-17073 / pr-17088 (`/ws/namespaces` authz), issue-16276, issue-17102, issue-17103, issue-16694.
- **kueuectl:** issue-16185 (`delete workload --all` handles only the first page).
- **Metrics:** Workload-sourced custom labels on CQ resource metrics (#12629); release-0.19 lacks the pr-16762 fix (backport pr-16940 closed); pr-16379's 0.19 backport is not in a release yet.

## 2026-09-29

### CVE wave, v0.20 configurable preemptions, TAS/DRA/elastic-job fixes

**Data-collection commit**: `7a43850b8c91f2edf7645739eea2b3b61d643e14` (`[data-collection] 983 new,155 updated items from kubernetes-sigs/kueue, kueue@e60e95121`)

**Operator**: Claude Code, standing wiki ingest, run as four parallel slices (TAS/WAS/DRA, integrations, core scheduling, CVEs).

**Source files analysed** (983 new files): 67 CVE files in `raw/cve/` (CVE-2025-71422, CVE-2025-71423, CVE-2025-71424, CVE-2025-71425, CVE-2025-71426, CVE-2026-100704, CVE-2026-100833, CVE-2026-100838, CVE-2026-100839, CVE-2026-15140, CVE-2026-19274, CVE-2026-19283, CVE-2026-19444, CVE-2026-44300, CVE-2026-44778, CVE-2026-45720, CVE-2026-45723, CVE-2026-45726, CVE-2026-47680, CVE-2026-47701, CVE-2026-50125, CVE-2026-50166, CVE-2026-52724, CVE-2026-52831, CVE-2026-53493, CVE-2026-53495, CVE-2026-53713, CVE-2026-53714, CVE-2026-53715, CVE-2026-53716, CVE-2026-53717, CVE-2026-53718, CVE-2026-53719, CVE-2026-53941, CVE-2026-54246, CVE-2026-54247, CVE-2026-55225, CVE-2026-55226, CVE-2026-55636, CVE-2026-59341, CVE-2026-61549, CVE-2026-61672, CVE-2026-61682, CVE-2026-61794, CVE-2026-61795, CVE-2026-77180, CVE-2026-78600, CVE-2026-78609, CVE-2026-79754, CVE-2026-79767, CVE-2026-80352, CVE-2026-84721, CVE-2026-85594, CVE-2026-85596, CVE-2026-85781, CVE-2026-86332, CVE-2026-86464, CVE-2026-86503, CVE-2026-86590, CVE-2026-88877, CVE-2026-91164, CVE-2026-92568, CVE-2026-92574, CVE-2026-93537, CVE-2026-93539, CVE-2026-93991, CVE-2026-94611); 230 issues in `raw/github/kubernetes-sigs__kueue/` (`issue-N`: 12763, 13149, 13237, 13243, 13277, 13356, 13359, 13363, 13396, 13501, 13502, 13534, 13602, 13625, 13746, 13911, 13966, 13969, 14004, 14204, 14229, 14230, 14255, 14393, 14409, 14478, 14541, 14574, 14591, 14596, 14608, 14609, 14615, 14994, 15057, 15062, 15136, 15221, 15340, 15380, 15399, 15401, 15422, 15424, 15431, 15450, 15455, 15458, 15463, 15500, 15504, 15507, 15537, 15544, 15547, 15552, 15563, 15564, 15566, 15570, 15572, 15613, 15614, 15618, 15621, 15625, 15629, 15630, 15631, 15636, 15637, 15638, 15650, 15658, 15669, 15674, 15681, 15685, 15691, 15692, 15702, 15705, 15709, 15722, 15730, 15731, 15732, 15733, 15735, 15740, 15742, 15746, 15747, 15752, 15753, 15756, 15757, 15765, 15766, 15767, 15769, 15771, 15777, 15782, 15784, 15785, 15786, 15787, 15788, 15789, 15790, 15791, 15812, 15817, 15835, 15838, 15843, 15846, 15873, 15874, 15880, 15883, 15890, 15891, 15892, 15893, 15895, 15896, 15898, 15911, 15920, 15921, 15932, 15934, 15936, 15937, 15947, 15948, 15950, 15953, 15957, 15958, 15965, 15968, 15969, 15975, 15978, 15979, 15981, 16007, 16008, 16010, 16013, 16018, 16021, 16025, 16026, 16027, 16029, 16030, 16038, 16043, 16045, 16048, 16049, 16052, 16058, 16068, 16073, 16075, 16083, 16092, 16095, 16109, 16112, 16115, 16116, 16118, 16119, 16120, 16131, 16141, 16142, 16143, 16147, 16155, 16159, 16160, 16172, 16176, 16185, 16203, 16205, 16207, 16210, 16211, 16212, 16213, 16214, 16215, 16226, 16227, 16232, 16233, 16234, 16238, 16239, 16245, 16265, 16266, 16272, 16274, 16275, 16276, 16283, 16285, 16291, 16295, 16297, 16301, 16302, 16304, 16305, 16310, 16322, 16330, 16331, 16333, 16337, 16338); 686 PRs (`pr-N`: 12636, 12756, 13015, 13111, 13114, 13168, 13299, 13646, 13691, 13713, 13714, 13793, 13800, 13912, 14113, 14198, 14199, 14200, 14247, 14367, 14384, 14396, 14397, 14432, 14578, 14579, 14582, 14589, 14999, 15000, 15001, 15002, 15026, 15034, 15035, 15036, 15048, 15049, 15056, 15065, 15116, 15117, 15142, 15146, 15154, 15157, 15200, 15205, 15227, 15235, 15236, 15242, 15247, 15257, 15262, 15263, 15278, 15284, 15288, 15290, 15293, 15307, 15319, 15327, 15335, 15354, 15358, 15366, 15384, 15412, 15417, 15435, 15436, 15444, 15446, 15447, 15456, 15457, 15466, 15467, 15492, 15497, 15499, 15503, 15505, 15526, 15527, 15531, 15533, 15534, 15536, 15538, 15543, 15545, 15553, 15554, 15555, 15561, 15562, 15567, 15568, 15571, 15573, 15574, 15576, 15577, 15578, 15579, 15584, 15586, 15591, 15596, 15597, 15598, 15599, 15600, 15601, 15602, 15603, 15604, 15605, 15606, 15607, 15608, 15609, 15610, 15611, 15612, 15615, 15616, 15617, 15619, 15620, 15622, 15623, 15624, 15626, 15627, 15628, 15632, 15633, 15634, 15635, 15639, 15640, 15641, 15642, 15643, 15644, 15645, 15646, 15647, 15648, 15649, 15651, 15652, 15653, 15654, 15655, 15656, 15657, 15659, 15660, 15661, 15662, 15663, 15664, 15665, 15666, 15667, 15668, 15670, 15671, 15672, 15673, 15675, 15676, 15677, 15678, 15679, 15680, 15682, 15683, 15684, 15686, 15687, 15688, 15689, 15690, 15693, 15694, 15695, 15696, 15697, 15698, 15699, 15700, 15701, 15703, 15704, 15706, 15707, 15708, 15710, 15711, 15712, 15713, 15714, 15715, 15716, 15717, 15718, 15719, 15720, 15721, 15723, 15724, 15725, 15726, 15727, 15728, 15729, 15734, 15736, 15737, 15738, 15739, 15741, 15743, 15744, 15745, 15748, 15749, 15750, 15751, 15754, 15755, 15758, 15759, 15760, 15761, 15762, 15763, 15764, 15768, 15770, 15772, 15773, 15774, 15775, 15776, 15778, 15779, 15780, 15781, 15783, 15792, 15793, 15794, 15795, 15796, 15797, 15798, 15799, 15800, 15801, 15802, 15803, 15804, 15805, 15806, 15807, 15808, 15809, 15810, 15811, 15813, 15814, 15815, 15816, 15818, 15819, 15820, 15821, 15822, 15823, 15824, 15825, 15826, 15827, 15828, 15829, 15830, 15831, 15832, 15833, 15834, 15836, 15837, 15839, 15840, 15841, 15842, 15844, 15845, 15847, 15848, 15849, 15850, 15851, 15852, 15853, 15854, 15855, 15856, 15857, 15858, 15859, 15860, 15861, 15862, 15863, 15864, 15865, 15866, 15867, 15868, 15869, 15870, 15871, 15872, 15875, 15876, 15877, 15878, 15879, 15881, 15882, 15884, 15885, 15886, 15887, 15888, 15889, 15894, 15897, 15899, 15900, 15901, 15902, 15903, 15904, 15905, 15906, 15907, 15908, 15909, 15910, 15912, 15913, 15914, 15915, 15916, 15917, 15918, 15919, 15922, 15923, 15924, 15925, 15926, 15927, 15928, 15929, 15930, 15931, 15933, 15935, 15938, 15939, 15940, 15941, 15942, 15943, 15944, 15945, 15946, 15949, 15951, 15952, 15954, 15955, 15956, 15959, 15960, 15961, 15962, 15963, 15964, 15966, 15967, 15970, 15971, 15972, 15973, 15974, 15976, 15977, 15980, 15982, 15983, 15984, 15985, 15986, 15987, 15988, 15989, 15990, 15991, 15992, 15993, 15994, 15995, 15996, 15997, 15998, 15999, 16000, 16001, 16002, 16003, 16004, 16005, 16006, 16009, 16011, 16012, 16014, 16015, 16016, 16017, 16019, 16020, 16022, 16023, 16024, 16028, 16031, 16032, 16033, 16034, 16035, 16036, 16037, 16039, 16040, 16041, 16042, 16044, 16046, 16047, 16050, 16051, 16053, 16054, 16055, 16056, 16057, 16059, 16060, 16061, 16062, 16063, 16064, 16065, 16066, 16067, 16069, 16070, 16071, 16072, 16074, 16076, 16077, 16078, 16079, 16080, 16081, 16082, 16084, 16085, 16086, 16087, 16088, 16089, 16090, 16091, 16093, 16094, 16096, 16097, 16098, 16099, 16100, 16101, 16102, 16103, 16104, 16105, 16106, 16107, 16108, 16110, 16111, 16113, 16114, 16117, 16121, 16122, 16123, 16124, 16125, 16126, 16127, 16128, 16129, 16130, 16132, 16133, 16134, 16135, 16136, 16137, 16138, 16139, 16140, 16144, 16145, 16146, 16148, 16149, 16150, 16151, 16152, 16153, 16154, 16156, 16157, 16158, 16161, 16162, 16163, 16164, 16165, 16166, 16167, 16168, 16169, 16170, 16171, 16173, 16174, 16175, 16177, 16178, 16179, 16180, 16181, 16182, 16183, 16184, 16186, 16187, 16188, 16189, 16190, 16191, 16192, 16193, 16194, 16195, 16196, 16197, 16198, 16199, 16200, 16201, 16202, 16204, 16206, 16208, 16209, 16216, 16217, 16218, 16219, 16220, 16221, 16222, 16223, 16224, 16225, 16228, 16229, 16230, 16231, 16235, 16236, 16237, 16240, 16241, 16242, 16243, 16244, 16246, 16247, 16248, 16249, 16250, 16251, 16252, 16253, 16254, 16255, 16256, 16257, 16258, 16259, 16260, 16261, 16262, 16263, 16264, 16267, 16268, 16269, 16270, 16271, 16273, 16277, 16278, 16279, 16280, 16281, 16282, 16284, 16286, 16287, 16288, 16289, 16290, 16292, 16293, 16294, 16296, 16298, 16299, 16300, 16303, 16306, 16307, 16308, 16309, 16311, 16312, 16313, 16314, 16315, 16316, 16317, 16318, 16319, 16320, 16321, 16323, 16324, 16325, 16326, 16327, 16328, 16329, 16332, 16334, 16335, 16336, 16339). Most PRs were triaged by title/labels; about 300 merged PRs and about 60 issues were read closely, the rest are cherry-picks, CI/test/dependency/KEP/open items (cited only as backports or known gaps). The slices also cross-checked claims against `raw/kueue/` source.

**Created**
- `configurable-preemptions.md` — PreemptionConfig API, triggers, evaluator, candidate filters, eviction reasons, RBAC (Alpha).
- `dynamic-quota-orchestration.md` — DQO / CapacityProvider (Alpha).
- `wait-for-pods-ready.md` — config, defaults, per-workload override, unscheduled timeout, succeeded pods ready.
- `unadmitted-workloads-observability.md` — tiered `QuotaReserved` reasons, gauges, gate stages.

**Updated**
- TAS/DRA: `topology-aware-scheduling.md` (gate table, spreading, partial slices, leader/worker groups, elastic-slice fixes, simulator/Planner), `dra.md` (per-node device feasibility, taints, charge fixes; gate-stage corrections).
- Integrations: `elastic-jobs`, `integration-plain-pod`, `-statefulset`, `-leaderworkerset`, `-rayjob`, `-spark`, `-trainjob`, `-batchjob`, `-kubeflow`, `-jobset`, `job-framework-interface`, `integrations`, `workload-priority`, `local-queue-defaulting`, `provisioning-request`, `kueuectl`, `dashboard`, `importer` — partial scale-up model, group finalization, TAS validation, Ray/Spark fixes, `RestorePodSetsInfo` context, namespace-selector-aware priority defaulting, kueuectl fixes.
- Core: `preemption`, `fair-sharing`, `admission-fair-sharing`, `concurrent-admission`, `multikueue`, `multikueue-orchestrated-preemption`, `cluster-queue`, `admission`, `workload`, `webhooks`, `borrowing-and-lending`, `api-versions`, `scheduler-internals`, `metrics`, `debugging-guide`, `performance-and-scale`, `failure-recovery`, `preemption-cost`, `feature-gates`, `cache-architecture`, `workload-resource-adjustment`, `resource-transformer`. Corrections: exact quota amounts (no `Unlimited` sentinel), `Info.EffectivePodSpecs` replaces `AdjustResources`, transformation-vs-`excludeResourcePrefixes` ordering, feature-gate stage table.
- Security: `security`, `security-code-patterns`, `-injection-and-input-validation`, `-authn-authz`, `-denial-of-service`, `-information-disclosure`, `-supply-chain`, `-best-practices` — 67 non-Kueue CVEs distilled into guard-coverage / derived-identity / SSRF / operator-trusts-CR-author rules.
- `gang-scheduling.md`, `index.md` — link to and list the new pages.

**Contradictions flagged**: `dra.md` Alpha banner vs Beta gates in code; `TASHandleOverlappingFlavors` / `TASPartialSlices` stage (PR text says Alpha, code says Beta); LimitRange-requeue gotcha appears fixed in code while issue-14965 / pr-14967 still show open; `MaxExecTime` and `KubeRayAccountForRedisCleanup` missing from generated gate list (marked needs verification).

**Open items**: some PR numbers cited in integration pages (14703, 15056, 13375, 13025, 7663, 15565) come from other PR descriptions and were not checked against raw files; `pr-16089` diff not verified.

## 2026-09-01

### GitHub ingest (v0.18/0.19 backports + config validation) + one CVE

**Data-collection commit**: `700ae3f74bacd01011799a9345b5c2c415c6f332` (`[data-collection] 52 new,86 updated items from kubernetes-sigs/kueue, kueue@6617ee8a5`)

**Operator**: Claude Code, standing wiki ingest workflow.

**Source files analysed** (52 files): `raw/cve/CVE-2025-15613.md`; `raw/github/kubernetes-sigs__kueue/` issues `12927`, `13414`, `13982`, `14105`, `14673`, `14936`, `14964`, `14965`, `14969`, `14973`; PRs `13571`, `14078`, `14149`, `14181`, `14442`, `14519`, `14562`, `14937`, `14938`, `14939`, `14940`, `14941`, `14942`, `14943`, `14944`, `14945`, `14946`, `14947`, `14948`, `14949`, `14950`, `14951`, `14952`, `14953`, `14954`, `14955`, `14956`, `14957`, `14958`, `14959`, `14960`, `14961`, `14962`, `14963`, `14966`, `14967`, `14968`, `14970`, `14971`, `14972`, `14974`.

A small batch dominated by cherry-picks and CI-flake retries. Only four merged changes carry behaviour (two of them backports of already-documented fixes), so most of the new depth below comes from bug reports that *describe shipped code* precisely enough to be worth recording as gotchas — each is marked as an open bug where that is the case.

**Created**

- `workload-resource-adjustment.md` — new page on `workload.AdjustResources`: where the adjustment happens (`handlePodLimitRange` consumes only LimitRange `Default`/`DefaultRequest`; `mergeResourceList`; saturating `totalRequestsFromPodSets`), the deep-copy requirement, the raw-vs-adjusted consumer table with all seven call paths (DRA vs validation vs `NewInfo`/`Info.Update`), `ValidateAdmissibility` → `ValidateLimitRange` and its `RequeueReasonGeneric`, and the two LimitRange gotchas.

**Updated**

- `cache-architecture.md` — new "Workload usage can reach the `Unlimited` sentinel" section: the `Amount` invariant is enforced on the quota boundary only, saturating `Mul`/`AddInt64` make `math.MaxInt64` reachable from a Workload's own requests, and the resulting add/sub asymmetry drifts ClusterQueue usage *below* reality (measured `MaxInt64 → 0 → -7`); plus the hierarchy-manager ordering invariant that a part-way-failed `updateClusterQueue` leaves a nil `NamespaceSelector` and panics `MatchingClusterQueues`.
- `workload-priority.md` — sweep fix backported to release-0.19/0.18; the unpaginated `List` + one-error-per-Workload signature of the old shape; the sweep does **not** filter terminal Workloads and is the only Workload-keyed writer that skips `workloadfinish.IsFinished` (with the list of writers that do check); and the MultiKueue hazard where a same-named worker-cluster `WorkloadPriorityClass` re-prices manager-owned remote Workloads.
- `multikueue.md` — manager→worker clients are built without touching `restConfig.QPS`/`Burst`, so they run at client-go's QPS 5 / Burst 10 while Kueue's own client defaults to 300/500; measured 1000-Workload burst ~15 min vs ~1.5 min with the limit raised. Pointer to the priority-overwrite hazard.
- `performance-and-scale.md` — new "Client-side rate limiting" section: `clientConnection` defaults, negative `qps` disables the limiter, MultiKueue's separate leg, and the unvalidated-zero gotcha (`burst: 0` fails every request; `qps: 0` grants the burst then blocks).
- `dra.md` — `validateQualifiedName` silently accepted names with more than one slash (`switch` covered only 1 and 2 parts); fixed by `pr-14951` (+ `pr-14953` on 0.19), with the ratcheting argument for failing fast on a Configuration field and a **correction**: `issue-14846` was logged in the previous ingest as closed-not-a-bug, and the merged fix shows the gap was real.
- `feature-gates.md` — the gate-cleanup umbrella (`issue-12927`) with a done/not-done table (`ManagedJobsNamespaceSelectorAlwaysRespected` Stable; `MultiKueueBatchJobWithManagedBy` / `HierarchicalCohorts` / `ObjectRetentionPolicies` removed; `MultiKueueKubeConfigPathValidation`, `QuotaCheckStrategy`, `WorkloadPriorityClassDefaulting` Beta; `PriorityBoost` deliberately deferred), plus when batching graduations is and is not appropriate.
- `scheduler-internals.md` — snapshot-failure requeue backported to release-0.19 (`pr-14938`) and release-0.18 (`pr-14939`); regression test relocated to `scheduler_afs_test.go`.
- `debugging-guide.md` — three new symptom→cause entries: Workload still pending after a LimitRange is raised; slow MultiKueue dispatch under a burst; ClusterQueue usage drifting below what is admitted.
- `admission.md`, `workload.md` — `ValidateAdmissibility`/LimitRange rejection listed among the reasons a Workload cannot be admitted; cross-links to the new page.
- `security-code-patterns.md`, `security-injection-and-input-validation.md` — `CVE-2025-15613` (Kyverno < 1.13.4 Service Call SSRF, CWE-918, CVSS 6.5, `PR:L`): a low-privilege `(Cluster)Policy` author points `apiCall`/`service` at an external URL and the policy context — Secrets included — is exfiltrated with the request. Rules drawn: an "in-cluster only" endpoint field must be enforced rather than documented, and object context must never ride on a request whose destination the requester chose.
- `index.md` — added `workload-resource-adjustment`.

**Out of scope** (read, excluded): the CI-flake wave that makes up most of this batch — e2e image-pull and `docker manifest inspect` retries (`pr-14940`, `pr-14941`, `pr-14946`–`pr-14948`), image-build oauth 502 retries (`pr-14942`, `pr-14949`, `pr-14950`), `GOTRACEBACK=system` for e2e (`pr-14181`), the kind-cluster-join flake `issue-14673`, and the WAS retention-test flake `pr-14974`; test-only moves (`pr-14956`, `pr-14959`, `pr-14960`); Helm chart work (`pr-14955` configurable controller-manager `affinity` — merged but no chart page exists to hold it; `pr-14957`, `pr-14961`, `pr-14962` doc-comment fixes); WAS cleanup umbrellas `issue-14936`, `issue-14969`; the `PriorityBoost`-scoping KEP `issue-13414`; `pr-14970` (KueueViz authorization KEP); and every open or closed-unmerged PR as *shipped* content — `pr-13571`, `pr-14078`, `pr-14149`, `pr-14442`, `pr-14519`, `pr-14562`, `pr-14937`, `pr-14943`, `pr-14952`, `pr-14954`, `pr-14958`, `pr-14963`, `pr-14966`–`pr-14968`, `pr-14971`, `pr-14972` — of which only `pr-13571`, `pr-14442`, `pr-14958` and `pr-14963` were mined for the *existing* behaviour they describe.

**Open items to revisit when fixed**: `issue-14105` (workload usage reaching the `Unlimited` sentinel; `pr-14519` was the closed-unmerged first attempt), `issue-14965` / `pr-14967` (LimitRange relaxation never requeues), `issue-14964` (consolidate `AdjustResources` into one effective-resource view), `issue-14973` (configurable MultiKueue QPS/Burst), `pr-14442` (validate `clientConnection` `qps`/`burst`), `#13553` / `pr-13571` (nil `NamespaceSelector` panic on cyclic cohorts), `pr-14963` (worker-cluster priority sweep touching MultiKueue remote Workloads), `pr-14952` (JobSet TTL propagation, the JobSet counterpart of the shipped batch/v1 fix), `pr-14954` (parent/variant cleanup when `ConcurrentAdmission` is disabled), `pr-14078` (stale Workload on TAS second-pass retries).

### GitHub ingest (v0.18.6 / v0.19.2 / v0.20 pre-release) + CVE corpus refresh

**Data-collection commit**: `8714655e810262a1913b044ad88ceaaf2fe2cf52` (`[data-collection] 579 new,141 updated items from kubernetes-sigs/kueue, kueue@80042b1a0`)

**Operator**: Claude Code, standing wiki ingest workflow.

**Source files analysed** (the 579-item new set: 467 GitHub files + 112 CVE files):

- `raw/github/kubernetes-sigs__kueue/` — **371 PR files** spanning `pr-12645` … `pr-14934`, and **96 issue files** spanning `issue-12692` … `issue-14935`. Every PR was triaged by state, labels, changed-file count and `release-note` block; the 223 merged PRs were deduplicated by release note (main PR + its cherry-picks collapsed into one entry), and the ~45 carrying documentable merged behaviour were read in full together with the closed/completed issues they fix.
- `raw/cve/` — **112 new CVE files**: `CVE-2026-8590`, `CVE-2026-8715`, `CVE-2026-9165`, `CVE-2026-9181`, `CVE-2026-9182`, `CVE-2026-10059`, `CVE-2026-10079`, `CVE-2026-10090`, `CVE-2026-12564`, `CVE-2026-13019`, `CVE-2026-13020`, `CVE-2026-14450`, `CVE-2026-15228`, `CVE-2026-15378`, `CVE-2026-15416`, `CVE-2026-15687`, `CVE-2026-16543`, `CVE-2026-16745`, `CVE-2026-17107`, `CVE-2026-18381`, `CVE-2026-18608`, `CVE-2026-18942`, `CVE-2026-18951`, `CVE-2026-18982`, `CVE-2026-20770`, `CVE-2026-32637`, `CVE-2026-41579`, `CVE-2026-44180`–`44182`, `CVE-2026-44949`, `CVE-2026-45737`, `CVE-2026-45738`, `CVE-2026-46680`, `CVE-2026-47237`, `CVE-2026-47262`, `CVE-2026-49478`, `CVE-2026-50149`, `CVE-2026-50195`, `CVE-2026-50516`, `CVE-2026-53487`–`53489`, `CVE-2026-53492`, `CVE-2026-53572`, `CVE-2026-53657`, `CVE-2026-54526`, `CVE-2026-54680`, `CVE-2026-54725`, `CVE-2026-54745`, `CVE-2026-54765`, `CVE-2026-55723`, `CVE-2026-55761`, `CVE-2026-55765`, `CVE-2026-55769`, `CVE-2026-55848`, `CVE-2026-55882`–`55884`, `CVE-2026-55997`, `CVE-2026-56163`, `CVE-2026-56743`, `CVE-2026-59269`, `CVE-2026-59818`, `CVE-2026-60401`–`60410`, `CVE-2026-61459`, `CVE-2026-62246`, `CVE-2026-62290`, `CVE-2026-62440`, `CVE-2026-62845`, `CVE-2026-62994`, `CVE-2026-64378`, `CVE-2026-65601`, `CVE-2026-65602`, `CVE-2026-65834`, `CVE-2026-65835`, `CVE-2026-65956`, `CVE-2026-66297`, `CVE-2026-66781`–`66783`, `CVE-2026-66787`, `CVE-2026-66793`, `CVE-2026-66794`, `CVE-2026-67309`, `CVE-2026-69129`, `CVE-2026-71208`, `CVE-2026-71327`, `CVE-2026-72640`, `CVE-2026-72648`, `CVE-2026-73263`, `CVE-2026-73298`, `CVE-2026-73499`, `CVE-2026-73500`, `CVE-2026-73666`, `CVE-2026-73667`, `CVE-2026-73834`, `CVE-2026-73840`–`73843`, `CVE-2026-75485`, `CVE-2026-75889`.

**Pages created (1)**

- `api-versions.md` — **new**. `v1beta1` set `served: false` in v0.20 and v1beta1 conversion support removed ([PR #14558](https://github.com/kubernetes-sigs/kueue/pull/14558), part of #13957, `+42/−9114` across 58 files); the `hack/migrate-to-v1beta2.sh` no-op-update migration script and what else has to change (Helm values, GitOps repos, CI fixtures, scheme registration); the "deprecate on promotion boundaries, not in place" policy; the cross-version CEL gotcha.

**Pages updated (33, plus 8 security pages below)**

- `feature-gates.md` — new "Gates added or changed in v0.19/v0.20" section covering `PrioritizePreemptorWorkloads`, `RecomputeAssignmentUponPreemptionTargetsOverlap`, `TASRecomputeAssignmentWithinSchedulingCycle` (now depends on TAS, action required), `FairSharingReevaluatePreemptionCandidates`, `SchedulingEquivalenceHashingIgnorePodSetName`, `TASCacheTopologyTree`, `ValidateRayAndSparkJobUpdates`, `MultiKueueBatchJobClearingTTLSecondsAfterFinishedOnWorkerCluster`, `ElasticJobsViaWorkloadSlicesWithPartialReplicaScaleUp`, `ReservedResourceNameValidation`, `RejectUpdatesToCQWithInvalidOnFlavors`→Beta, `LendingLimit` removed, and the `SchedulerLibraryIntegration` (WAS) pieces; plus a new "Registering a gate on a release branch" section documenting the **emulation-version trap** (a `{0.20, Beta, Default:true}` spec is still selected on a 0.19 build) and the main-vs-branch gate-dependency mechanisms.
- `scheduler-internals.md` — new sections: preemptor prioritization (`preemptorWorkload` + strict generation match, iterator ordering, `cq.AddUsage` snapshot and TAS-domain locking); recompute-on-overlapping-preemption-targets; popped heads surviving a snapshot failure (`SnapshotFailed`, inflight cleanup moved into `RequeueWorkload`, accepted tight-retry trade-off); what the scheduling-equivalence hash excludes; the shipped WAS pieces.
- `fair-sharing.md` — strategies restated in terms of **`AlmostLCA`** rather than "the preempting ClusterQueue" (wrong for hierarchies deeper than two levels); `fsStrategyUnsatisfiable` `+Inf` tournament skip and why zero-vs-zero is *not* skipped; `ZeroWeightBorrows` reuse; the reevaluate-candidates gate and its documented preemption-loop caveat; per-CQ log collapse.
- `topology-aware-scheduling.md` — cached topology trees + benchmark table; elastic leader-assignment preservation on scale-up/same-count/scale-down; `ComputeTASNetUsage` shrinking-domain guard; cross-cycle topology-domain locking for preemptors; TAS gate dependency; node-health delegation under `SchedulerLibraryIntegration`.
- `preemption.md` — preemptor tracking on the ClusterQueue; pointers to the fair-sharing and rejected-check changes.
- `admission-fair-sharing.md` — LocalQueue identity must be namespace-qualified (`team-a/default` vs `team-b/default`).
- `cluster-queue.md` — "shrinking capacity never evicts admitted Workloads" (four pinned scenarios); `RejectUpdatesToCQWithInvalidOnFlavors` Beta; the new `scheduling.quotaReleaseStrategy` Configuration field (`OnTermination` vs `OnTerminalBestEffort`, API-only scope so far).
- `borrowing-and-lending.md` — `LendingLimit` gate removed; capacity-shrink invariant.
- `admission.md` — when quota is released; the two "Admitted ≠ checks passed" fixes.
- `workload.md` — `minCount >= 0`; `priorityClassRef` frozen once quota is reserved; prefix matching for derived `DeactivatedDueTo<Cause>` reactivation; extended resources declared only in `limits` are now indexed.
- `workload-priority.md` — the refused-transition skip and its `V(4)` demotion; bounded/cancellable `parallelize.Until` sweep (≤8 workers, one error).
- `admission-check.md` — `Rejected` check during an in-flight eviction (before/after table, why the guard moved rather than being deleted); `observedGeneration` refresh.
- `multikueue.md` — `MutatingAdmissionPolicy` clearing of `status.nominatedClusterNames` (why MAP and not a webhook); preemption gates treated independently; worker Job TTL clearing and its 5-step lifecycle; AdmissionCheck `observedGeneration`.
- `metrics.md` — new recovery-wait histograms; readiness metrics no longer emitted after recovery; the two `kueue_pod_scheduling_gate_removal_seconds` fixes (negative clamp — including *why* a negative observation breaks `rate()` — and the `replica_role` label, a series-identity change); overflow/`+Inf`.
- `dra.md` — the reserved `pods` resource name: the `Set`-overwrites-in-`assignFlavors` mechanism, the four refused Configuration positions and why two of them are operands, why only the mapping-name check sits behind `KueueDRAIntegration`, and the `ReservedResourceNameValidation` upgrade escape hatch; stale DRA names after DeviceClass deletion.
- `resource-transformer.md` — `pods` refused in `input` / `multiplyBy` / `outputs`.
- `integration-plain-pod.md` — the pod-group **quota-bypass** in full (`Load` → `finalize` → `ListChildWorkloads` → `FinalizeOrphanedWorkload`, reachability via unmanaged Pods, the two-condition `is-group-workload` + controller-reference predicate and why the marker alone would regress prebuilt Workloads); finalizer removal on non-deletion eviction for serving groups and why batch groups keep the old behaviour; `role-hash` → PodSet name.
- `integration-rayjob.md` — queue-name-removal rejection (`ValidateRayAndSparkJobUpdates`); KubeRay v1.7.0 and what derives from the module version; elastic RayCluster specifics.
- `integration-spark.md` — same webhook validation.
- `integration-leaderworkerset.md` — queue-name backfill on adoption (full failure chain to deactivation); the `||`/`&&` precedence bug in the revision guard and why narrowing it is safe.
- `integration-statefulset.md` — `wlName` resolved once; why its legacy name fallback is *not* exploitable like the pod-group one; same-name replacement deadlock pointer.
- `integration-trainjob.md` — merge patch instead of `Update`, and the unmodelled-field data-loss class.
- `integration-batchjob.md` — MultiKueue does not copy `spec.ttlSecondsAfterFinished`.
- `job-framework-interface.md` — merge-patch rule for integrations vendoring third-party CRDs; "ownership markers, not names" rule for Workload lookup.
- `local-queue.md` — stale pending accounting when a LocalQueue moves; LocalQueue identity is `namespace/name`.
- `cache-architecture.md` — cached TAS topology trees; `RequeueWorkload` owns inflight cleanup.
- `elastic-jobs.md` — `minCount` 0; ungater counts admitted pods; Alpha partial scale-up gate + `elastic-job-scale-up-strategy` annotation; MultiKueue autoscaling rejection.
- `kueuectl.md` — UID delete precondition; `list clusterqueue` chunking.
- `webhooks.md` — MAP as a new mechanism alongside webhooks; the update-rejection webhooks added in v0.19/v0.20.
- `dashboard.md` — WebSocket closed with a status; KueueViz cluster RBAC namespace omission.
- `debugging-guide.md` — four new symptom→cause entries: permanently `SchedulingGated` Pods under `Admitted=True`; Pod stuck `Terminating` / missing replacement; Workload that stays inactive after reactivation; ClusterQueue that stops admitting after a snapshot error; plus the `V(4)` priority-skip log.
- `release-process.md` — v0.18.6 / v0.19.2 paired patch releases and their contents; a consolidated "v0.20: action required" list; cherry-pick mechanics (feature-gate specs cannot be picked verbatim; manual picks on diverged `go.mod`).
- `index.md` — added `api-versions`; refreshed the sources line and date.

**Security pages** — corpus recomputed from `raw/cve/` (**682** files, up from 569): category table, severity distribution (Medium 264 / High 251 / Critical 102 / Low 24 / Unknown 38 / None 3) and per-page counts refreshed on `security.md`, `security-code-patterns.md`, `security-denial-of-service.md` (94), `security-information-disclosure.md` (137), `security-injection-and-input-validation.md` (Injection 22 / Path Traversal 11 / Code Execution 194), `security-authn-authz.md` (34/13/67/37), `security-supply-chain.md` (7, unchanged), `security-best-practices.md`. New content:

- `security.md` — "The first confirmed instance in Kueue's own code": the pod-group quota bypass ([PR #13960](https://github.com/kubernetes-sigs/kueue/pull/13960)) plus three sibling fixes with the same shape (kueuectl UID precondition, AFS namespace qualification, role-hash-derived PodSet name).
- `security-code-patterns.md` — new "Tenant-controlled identifiers as lookup keys" table pairing each ecosystem CVE with its Kueue counterpart (`CVE-2026-15228` Kong KIC ↔ pod-group name; `CVE-2026-65601` Traefik namespace confusion ↔ AFS LocalQueue identity; `CVE-2026-72640` ECK annotation confused-deputy; `CVE-2026-71208` / `CVE-2026-73263` CR-supplied endpoint SSRF ↔ MultiKueue kubeconfig; `CVE-2026-53572` KEDA connection-string injection; `CVE-2026-75889` Alloy CR-named file read; `CVE-2026-65834` regex `MustCompile` webhook panic; `CVE-2026-65835` incomplete-fix shape ↔ the #13014 gap).
- `security-authn-authz.md` — namespace confusion / confused deputy / tenant-reachable hijack-by-name write-ups, plus the over-broad operator ClusterRole entries.
- `security-denial-of-service.md` — admin-writable regex compiled with `MustCompile` inside a webhook.
- `security-injection-and-input-validation.md` — connection strings and file paths built from CR fields.

**Out of scope** (read, excluded): the very large test-infra wave in this batch (e2e stabilization, `ginkgo` restructuring, MultiKueue integration-spec splits, flake fixes, integration teardown bounding, indexer test refactors), all dependency bumps (Kubernetes group, containerd, Helm v4, Hugo, oras, vite/cypress, ray/redis/debian/distroless images, golangci-lint v2.13.2), release bookkeeping and CI/ChatOps automation, website/Hugo/Netlify and KueueViz UI-only work, OWNERS/governance, and every open or closed-unmerged PR. Notable **proposals/KEPs deliberately excluded**: `pr-13163` (KEP-10076 Quota Release Strategy — only the merged API surface from `pr-13224` is documented), `pr-14310` (KEP PartialScaleUp — only the merged Alpha gate from `pr-14909` is documented), `pr-12776` (waitForPodsReady-per-workload KEP), `pr-12645` / `pr-13028` (WIP POCs). Closed-as-not-a-bug: `issue-14846` (`validateQualifiedName` multi-slash — already fixed by the earlier `IsLabelKey` refactor) and `issue-14785` (reported Kustomize RBAC misname — reporter's own porting error).

**Open items to revisit when fixed**: `issue-14543` (FairSharing infinite preemption loop — explicitly called out in the `FairSharingReevaluatePreemptionCandidates` release note), `issue-14736` and `issue-14935` (MultiKueue: manager Workload strands after a remote `OutOfSync` / `OwnerNotFound` finish), `issue-14811` (`waitForPodsReady` recovery eviction leaves admission populated so quota is never released), `issue-14802` (client-set role-hash controls PodSet order and therefore flavor assignment), `issue-14792` (fully reclaimed elastic Workload can switch ResourceFlavor at count zero), `issue-14563` (DeviceClass change never reaches a quota-reserved Workload), `issue-14231` (equivalence hashing vs `UsageBasedAdmissionFairSharing`), `issue-14917` and `issue-14304` (TAS node-replacement bugs), `issue-14698` (controller restart overwrites `.spec.priority`).

**Coverage note**: two earlier data-collection commits — `b3ed9c2` and `f929f80` — have no corresponding entry in this log, so the wiki has a gap between `pr-11502` (the last PR of the 2026-06-29 ingest) and `pr-12645` (the first of this batch). This batch is a sparse sample of the `12645`–`14934` range; behaviour introduced by PRs in the gap is documented here only where a PR in this batch describes it.

## 2026-06-29

### GitHub ingest (v0.17.4 / v0.16.9 patch fixes) + CVE corpus check

**Data-collection commit**: `4c9f1d12da22d98ddb568b46d6e82ee779226f40`

**Operator**: Claude Code, standing wiki ingest workflow for the 224-file data-collection batch (189 PRs + 33 issues + 2 CVEs).

**Source files analysed**:

- `raw/github/kubernetes-sigs__kueue/` — PRs `pr-10688` and `pr-11282`–`pr-11502` (189 merged/closed PR files); issues `issue-11283`, `issue-11287`, `issue-11297`, `issue-11303`, `issue-11311`, `issue-11315`, `issue-11321`, `issue-11330`, `issue-11335`, `issue-11340`, `issue-11346`, `issue-11351`, `issue-11354`, `issue-11359`, `issue-11360`, `issue-11366`, `issue-11369`, `issue-11372`, `issue-11374`, `issue-11375`, `issue-11377`, `issue-11379`, `issue-11414`, `issue-11426`, `issue-11452`, `issue-11453`, `issue-11458`, `issue-11470`, `issue-11480`, `issue-11491`, `issue-11493`, `issue-11495`, `issue-11496` (33 issue files). All four PR chunks + the issue set were read in full by parallel sub-agents; only **merged, shipped** behaviour was carried into the wiki.
- `raw/cve/CVE-2026-27173.md` (Apache Airflow JWT-token exposure → Information Disclosure, CWE-538) and `raw/cve/CVE-2026-45760.md` (Apache Camel K user-controlled Build resource → Authentication Bypass, CWE-610/639). Both are ecosystem CVEs with the standard templated per-category content; neither introduces a new vulnerability class.

**Triage outcome**: of the 189 PRs, ~20 carry documentable merged behaviour (the rest are `ginkgo.Ordered` test-cleanup / e2e-split, flake fixes, dependency bumps, OWNERS/governance, website/docs, agent-skills, WIP/closed-unmerged, or pure refactors). Of the 33 issues, four document confirmed-fixed bugs worth invariants (`issue-11287`, `issue-11297`+`issue-11303`, `issue-11480`) plus the PodSet-limit feature (`issue-11379`); the rest are flaky-test fixes, release-tracking issues, open feature requests/proposals, or CI/tooling.

**Wiki pages updated** (no new pages — depth on existing pages favoured):

- `multikueue.md` — extended the hung-remote section with the **per-cluster reconcile lock** (one slow remote no longer stalls all clusters; `findOrCreateRemoteClient` + per-cluster `setConfigLock`; [PR #11305](https://github.com/kubernetes-sigs/kueue/pull/11305)/[PR #11332](https://github.com/kubernetes-sigs/kueue/pull/11332)/[PR #11333](https://github.com/kubernetes-sigs/kueue/pull/11333), issue-11297) and the **exponential watch-establish timeout** (1m→10m, detect a hung remote in 1 min; [PR #11304](https://github.com/kubernetes-sigs/kueue/pull/11304)/[PR #11328](https://github.com/kubernetes-sigs/kueue/pull/11328)/[PR #11329](https://github.com/kubernetes-sigs/kueue/pull/11329), issue-11303); new "AllAtOnce dispatcher correctness" section (wait-for-eviction-before-re-nomination [PR #11378](https://github.com/kubernetes-sigs/kueue/pull/11378)/[PR #11472](https://github.com/kubernetes-sigs/kueue/pull/11472)/[PR #11473](https://github.com/kubernetes-sigs/kueue/pull/11473); order-insensitive `nominatedClusterSetsEqual` [PR #11497](https://github.com/kubernetes-sigs/kueue/pull/11497)/[PR #11507](https://github.com/kubernetes-sigs/kueue/pull/11507)/[PR #11508](https://github.com/kubernetes-sigs/kueue/pull/11508), issue-11453); new "RBAC: RayService on worker clusters" ([PR #11400](https://github.com/kubernetes-sigs/kueue/pull/11400)).
- `scheduler-internals.md` — new "Admitted workloads must leave `preemptionExpectations`" subsection (the SSA-admission-overwrites-eviction race causing head-of-line blocking / quota oversubscription; [PR #11502](https://github.com/kubernetes-sigs/kueue/pull/11502)/[PR #11648](https://github.com/kubernetes-sigs/kueue/pull/11648)/[PR #11647](https://github.com/kubernetes-sigs/kueue/pull/11647), issue-11480); Phase-2 note that `Snapshot()` is read-only; updated the FinishOrphanedWorkloads paragraph to record the structural fix [PR #11296](https://github.com/kubernetes-sigs/kueue/pull/11296) (re-graduated to Beta/default-on).
- `preemption.md` — new "The `preemptionExpectations` store" section (issue-11480 / [PR #11502](https://github.com/kubernetes-sigs/kueue/pull/11502)); bumped date.
- `cache-architecture.md` — new "Snapshot is strictly read-only" subsection: `skipInactiveCQReason()` + `inactiveCQReasonTASUsageNotSynced`, TAS sync moved off the read-lock path ([PR #11286](https://github.com/kubernetes-sigs/kueue/pull/11286)).
- `topology-aware-scheduling.md` — new "Cumulative Pod-count across PodSets (`addAssumedUsage`)" subsection: per-node `pods` capacity now respected across all PodSets of one Workload ([PR #11293](https://github.com/kubernetes-sigs/kueue/pull/11293)/[PR #11326](https://github.com/kubernetes-sigs/kueue/pull/11326)/[PR #11331](https://github.com/kubernetes-sigs/kueue/pull/11331), issue-11287).
- `feature-gates.md` — `FinishOrphanedWorkloads` re-graduated to **Beta/default-on** via [PR #11296](https://github.com/kubernetes-sigs/kueue/pull/11296); `ElasticJobsViaWorkloadSlices` Beta-graduation webhook validations ([PR #11300](https://github.com/kubernetes-sigs/kueue/pull/11300)) + slice normalization ([PR #11327](https://github.com/kubernetes-sigs/kueue/pull/11327)); new **`WorkloadIdentifierAnnotations`** gate ([PR #11409](https://github.com/kubernetes-sigs/kueue/pull/11409)); `SchedulingEquivalenceHashing` effective-requests refinement for DRA ([PR #11399](https://github.com/kubernetes-sigs/kueue/pull/11399)); new "User-specified gate parameters are validated" section ([PR #11288](https://github.com/kubernetes-sigs/kueue/pull/11288)/[PR #11291](https://github.com/kubernetes-sigs/kueue/pull/11291)).
- `elastic-jobs.md` — annotation-keyed enablement + immutability path fix ([PR #11342](https://github.com/kubernetes-sigs/kueue/pull/11342)); third replacement-correctness bullet `normalizeActiveSlices` ([PR #11327](https://github.com/kubernetes-sigs/kueue/pull/11327)).
- `workload.md` — max PodSets per Workload raised 8→10 ([PR #11388](https://github.com/kubernetes-sigs/kueue/pull/11388), issue-11379 requested 16); bumped date.
- `concurrent-admission.md` — flavor-floor field renamed `minPreferredFlavorName` → `lastAcceptableFlavorName` ([PR #11317](https://github.com/kubernetes-sigs/kueue/pull/11317)).
- `dra.md` — gate names updated to `KueueDRAIntegration` / `KueueDRAIntegrationExtendedResource`; new "Startup safety: DeviceClass index is conditional" ([PR #11405](https://github.com/kubernetes-sigs/kueue/pull/11405)) and "Scheduling-equivalence hash and DRA" ([PR #11399](https://github.com/kubernetes-sigs/kueue/pull/11399)) sections; bumped date.
- `visibility-api.md` — new "Configuration: bind port and address" section: `--visibility-server-port` flag removed ([PR #11309](https://github.com/kubernetes-sigs/kueue/pull/11309), action-required) and `bindAddress` regression fix ([PR #11341](https://github.com/kubernetes-sigs/kueue/pull/11341)); bumped date.
- `job-framework-interface.md` — signature-change callout: `RunWithPodSetsInfo` / `PodSets` / `PodsReady` / `ReclaimablePods` now take a `client.Client` argument ([PR #11310](https://github.com/kubernetes-sigs/kueue/pull/11310), action-required for out-of-tree integrations).
- `integration-leaderworkerset.md` — expanded "Name length": >39-char LWS names failed because PodGroup identifiers were labels; `WorkloadIdentifierAnnotations` raises the limit to 52 ([PR #11409](https://github.com/kubernetes-sigs/kueue/pull/11409)).
- `integration-rayjob.md` — worker-group cap up to 9 (PodSet limit 8→10, [PR #11388](https://github.com/kubernetes-sigs/kueue/pull/11388)); RayService worker RBAC ([PR #11400](https://github.com/kubernetes-sigs/kueue/pull/11400)).
- `workload-garbage-collection.md` — patch-release delivery of the finalizer-GC fix ([PR #11307](https://github.com/kubernetes-sigs/kueue/pull/11307)/[PR #11308](https://github.com/kubernetes-sigs/kueue/pull/11308)); new "don't *finish* a Workload right after creation" note ([PR #11296](https://github.com/kubernetes-sigs/kueue/pull/11296)).
- `release-process.md` — added paired patch releases **v0.16.9** ([issue #11360](https://github.com/kubernetes-sigs/kueue/issues/11360)) / **v0.17.4** ([issue #11359](https://github.com/kubernetes-sigs/kueue/issues/11359)) with their headline fixes; bumped date.

**CVE corpus**: no security-page change. The two new CVE files are already within the 569-file corpus total recorded at the 2026-05-18 / a5d7eec ingests; both map to already-covered categories (Information Disclosure / Authentication Bypass) and add no new pattern.

**Out of scope** (read, excluded): the large `ginkgo.Ordered`/e2e-split and flake-fix test-infra wave (≈100 PRs across the batch), dependency bumps (containerd, k8s.io, vite/vitest, ginkgo, gomega, appwrapper v1.2.2), Helm v3→v4 tooling, OWNERS/infra-approvers governance, website/Hugo/Netlify CI, KueueViz navbar UI, agent-skill PRs, WIP/closed-unmerged PRs, pure refactors (pr-11355 RayJob global-state, pr-11356 SetMultiKueueMeta, pr-11367 MK adapter signature, pr-11323 visibility port refactor), pr-11334 (priority-booster Helm packaging), and pr-11460/pr-11490 ("Unblock ray version update" #11184 — no release note/body in the batch; low-confidence). Open items to revisit when fixed: issue-11372 (orphaned gated Pod when Workload creation fails), issue-11366 (`waitForPodsReady` default-on proposal), issue-11375 (MultiKueue cross-cluster preemption KEP).

### GitHub PR ingest (v0.18 behaviour) + CVE corpus refresh

**Data-collection commit**: `a5d7eec57cd66cb48f85db72e9dad6a78557e706`

**Operator**: Claude Code, "wiki ingest workflow" for the latest data-collection batch.

**Source files analysed**:

- `raw/github/kubernetes-sigs__kueue/` — issue-10761 and issues 11062–11279; PRs 11064–11281 (~220 PR files, ~50 issue files). Only **merged** PRs with shipped behaviour were used; open KEPs/proposals (e.g. pr-11064 WorkloadDependency, pr-11242), draft PRs, dependency bumps, agent-skill changes, doc reorgs, and CI/test-infra/release-bookkeeping PRs were read but excluded as out-of-scope.
- `raw/cve/CVE-*.md` — full corpus, now **569** entries (was 515 at the 2026-05-18 ingest; ~54 new files in this batch). Templated, per-category teaching material; no new vulnerability classes. Used only to refresh the counts on the existing security pages.

**Wiki pages updated** (no new pages — favoured depth on existing pages):

- `feature-gates.md` — DRA gate **rename** (`DynamicResourceAllocation`→`KueueDRAIntegration`, `DRAExtendedResources`→`KueueDRAIntegrationExtendedResource`; old gates deprecated+LockToDefault in v0.18, migration helper) (pr-11255); added `SchedulingEquivalenceHashing` (Beta, v0.18, pr-11097), `TASHandleOverlappingFlavors` (Alpha, pr-11210), `TASReplaceNodeOnNodeTaints` (pr-11185), `MultiKueueManagerQuotaAutomation` (Alpha, pr-11141), `MultiKueueIncrementalDispatcherConfig` (Beta, pr-11208), `KubeRayAccountForRedisCleanup` (Beta, pr-11260).
- `concurrent-admission.md` — new "Migration policy" section: `TryPreferredFlavors` vs new `RetainFirstAdmission` mode (pr-11236), `minPreferredFlavorName`/`lastAcceptableFlavor` flavor floor + `isMigrationAllowed` (pr-11125) and its webhook validation (pr-11126); noted SchedulingEquivalenceHashing beta graduation.
- `topology-aware-scheduling.md` — Balanced-placement → BestFit fallback (pr-11136); NodeHotSwap node-taint relocation now uses *effective* tolerations (pr-11185); overlapping-ResourceFlavor usage aggregation behind `TASHandleOverlappingFlavors` (pr-11210, resolves issue-10659); non-TAS terminal-Pod cache-cleanup fix (pr-11145/11146).
- `multikueue.md` — manager quota automation KEP-9988 (pr-11141); Incremental Dispatcher `stepSize` KEP-9270 (pr-11208); hung-remote-watch establish-timeout (pr-11207); reconnect-backoff guardrail (pr-11275/10990); `clustersReconciler` predicate + replica-role logging (pr-11153).
- `scheduler-internals.md` — WorkloadSlice "admit-first, finish-old-after" ordering in processEntry (pr-11195); SchedulingEquivalenceHashing requeue-reason narrowing in Phase 6 (pr-11097); new "Quota arithmetic and integer-overflow safety" section (pr-11137/11139/11182, points to Amount).
- `cache-architecture.md` — new "Quota amount type and overflow safety" section: `resources.Amount` + `Unlimited` sentinel, `ResourceQuota` field migration, DeepEqual panic gotcha (pr-11156).
- `elastic-jobs.md` — WorkloadSlice replacement correctness: admit-then-finish (pr-11195) and sort-comparator antisymmetry fix (pr-11198).
- `webhooks.md` — integration webhooks now default-exclude `kube-system` + install namespace (pr-11192, action-required).
- `dashboard.md` — KueueViz LocalQueue page filters by `spec.queueName` (pr-11199).
- `job-framework-interface.md` — new optional `JobWithCustomQueueNameChange` interface for serving workloads (pr-11191/11215), queue-name-change logging (pr-11148).
- `integration-leaderworkerset.md` — **corrected**: the "relaxed PodSpec validation / mutable nodeSelector" entry was the #10275 change that pr-11214 **reverted**; strict PodSpec equality is restored. Added manual-queue-name-edit race fix (pr-11191).
- `integration-rayjob.md` — KubeRay Redis-cleanup Job quota accounting folded into the head PodSet (pr-11260, `KubeRayAccountForRedisCleanup`).
- `resource-flavor.md` — toleration dedup bug when `Operator:""` vs `Operator:"Equal"` (pr-11147).
- `workload-garbage-collection.md` — WorkloadSlices stuck after retention because the scheduler-set Finished condition didn't drop the finalizer; new `workload.Delete` helper (pr-11181).
- `manage-jobs-selectively.md` — webhook namespace-exclusion default (pr-11192) and kueue-populator inheriting `managedJobsNamespaceSelector` (pr-11218).
- `security-authn-authz.md` — per-resource ClusterRole aggregation label `rbac.kueue.x-k8s.io/role` (pr-11205); refreshed category counts.
- `security.md` + `security-{denial-of-service,information-disclosure,injection-and-input-validation,supply-chain}.md` — refreshed corpus totals/category counts to 569 (recomputed from `raw/cve/`).
- `index.md` — bumped Last updated and broadened the Sources note to include the CVE corpus.

**Confirmed latest patch releases** from this batch: v0.17.3 and v0.16.8 (both 2026-05-15; pr-11233/pr-11234).

**Out of scope**: pr-11064 (WorkloadDependency KEP — proposal/open), pr-11242 (KEP graduation-criteria doc), pure refactors with no behaviour change (pr-11144 ClusterQueueReference wrappers, pr-11179 constants alias, pr-11217 jobframework package reorg, pr-11156's mechanics beyond the Amount summary), test-infra/e2e-split/flake-timeout PRs, dependency bumps, and agent-skill/website PRs. No per-CVE pages (templated corpus).

## 2026-05-18

### Security ingest from CVE corpus

**Source**: `raw/cve/` — 515 CVE files (2018-2026) covering Kubernetes, kubernetes-sigs, Flux, Argo, Jenkins, Red Hat, Fedora, etc. Each file has a fixed structure with a `Category` field and a `Security Code Patterns` checklist that repeats per category.

**Data-collection commit**: `a5d7eec [data-collection] 736 new,219 updated items from kubernetes-sigs/kueue, kueue@a7ba93ed4` (most recent `[data-collection]` commit; the `raw/cve/` files were added in `6a83ef2 Add collect cve` / `6a3d3f6 update collect_cve`).

**Operator**: Claude Code, in response to "based on these please create wiki pages dedicated to code security and best practices".

**What was created**:

- `wiki/security.md` — NEW: landing page. Threat model for Kueue, CVE corpus shape (counts by Category and severity), and pointer index to the six topic pages.
- `wiki/security-code-patterns.md` — NEW: master checklist of patterns to flag in code review, grouped by Category and cross-referenced by CWE. Single-pane reference distilling the `Security Code Patterns` block that repeats across the corpus.
- `wiki/security-denial-of-service.md` — NEW: DoS-class patterns from 83 CVEs. CWE-400/770/476/1284 with Kueue-specific mappings to the scheduler, webhooks, cache, and workqueue.
- `wiki/security-authn-authz.md` — NEW: combined Authentication Bypass (23), RBAC Misconfiguration (7), Privilege Escalation (48), Unauthorized Write Access (30). Covers Kueue controller SA, webhook handlers, and MultiKueue manager→worker credential boundary.
- `wiki/security-information-disclosure.md` — NEW: 110 Info-Disclosure CVEs. Log hygiene (CWE-532), exposure (CWE-200), credentials (CWE-522), file/dir access (CWE-552). Concrete `git grep` checks for review.
- `wiki/security-injection-and-input-validation.md` — NEW: combined Injection (11), Path Traversal (7), Code Execution (139). CWE-20/22/74/77/78/89/94/502/918/79/352/601. Kueue surface is narrow (no `os/exec`) but constructed API requests and dashboard XSS apply.
- `wiki/security-supply-chain.md` — NEW: 6 Supply-Chain CVEs plus CWE-295/494. Image digest pinning, signature verification, `go.mod` hygiene, CI action SHA pinning.
- `wiki/security-best-practices.md` — NEW: actionable checklist for Kueue contributors and reviewers, organized by topic (input handling, resource bounds, errors/logs, authn/RBAC, nil-safety, supply chain) with suggested `git grep` commands.

**Index updates**:

- Added new "Code security" section in `index.md` after "Reviewers and code quality" with one-line blurbs for all eight new pages.
- Bumped `Last updated` to 2026-05-18.

**Method**: read a stratified sample of CVEs across all 11 categories to confirm the corpus is template-driven (per-category `Security Code Patterns` and `Mitigation` blocks repeat verbatim). The eight pages are therefore organized by *vulnerability class*, not per-CVE — each page synthesizes one or more categories and grounds patterns in Kueue's actual code surface (scheduler, webhooks, controller SA, MultiKueue, dashboard).

**Cross-linking**: every page links back to `security.md` and `security-code-patterns.md`; topic pages link to the relevant existing concept pages (`scheduler-internals`, `webhooks`, `admission`, `multikueue`, `metrics`, `visibility-api`, `dashboard`, `cache-architecture`, `release-process`); `security-best-practices.md` links to all six topic pages and to `code-quality.md` and `testing.md`.

**Out of scope**:

- No per-CVE wiki pages — 515 entries with templated content would not add information beyond the category synthesis. The `raw/cve/` files remain the authoritative per-CVE source.
- Code-level grounding in `pkg/` requires the `raw/kueue/` Go-source submodule (not initialized at the time of this ingest, per the 2026-04-23 entry above). The new pages reference Kueue's design surface by name but do not cite specific files or line numbers. A follow-up ingest with the submodule available could resolve the suggested `git grep` checks into concrete file references.
- No Kueue-specific CVE exists as of 2026-05; the corpus is used to teach patterns, not to document Kueue history.

## 2026-05-12

### Reviewers and code-quality pages

**Source**: `raw/github/kubernetes-sigs__kueue/` review comments across multiple PRs; `raw/kueue/OWNERS`, `OWNERS_ALIASES`, `CONTRIBUTING.md`, `.golangci.yaml`, `Makefile-verify.mk`.

**Operator**: Claude Code.

**Data-collection commit this analysis is based on**: `b8776e3` (`[data-collection] 283 new,184 updated items from kubernetes-sigs/kueue, kueue@f23b3bf06`).

**What was created**:

- `wiki/reviewers.md` — NEW: overview of OWNERS structure (top-level approvers, path-filter overrides for dependency/test/agent paths, emeritus approvers, security/release contacts), reviewer roster table, Prow command reference (`/lgtm`, `/approve`, `/hold`, `/cherrypick`, `/release-note-edit`, etc.), division-of-responsibility matrix across the five most active reviewers, and a "how to get a PR reviewed quickly" checklist.
- `wiki/code-quality.md` — NEW: synthesized cross-reviewer quality bar in 12 themes (upgrade safety, integration tests, naming, API versioning, scope/hygiene, scheduler performance, logging verbosity, helper extraction, release notes, feature-gate lifecycle, tooling, and a pre-flight checklist). Quotes from mimowo (pr-8530, pr-8186, pr-9619, pr-8341, pr-8151, pr-8082, pr-6297, pr-10013, pr-8805), tenzen-y (pr-10282), gabesaba (pr-10082, pr-8709, pr-9359), mbobrovskyi (pr-10595, pr-10323), and PBundyra (pr-10244).
- `wiki/reviewer-tenzen-y.md` — NEW: profile of @tenzen-y as the project's de-facto release manager; release-branch thinking, semantic correctness on annotation pairs, release-note rewriting, conflict-resolution discipline; representative PRs pr-10145, pr-10282, pr-10623, pr-10668, pr-10674, pr-10677, pr-10684.
- `wiki/reviewer-gabesaba.md` — NEW: profile of @gabesaba focused on scheduler invariants, preemption-loop avoidance, cache coherency, performance regressions in event/workqueue paths, MultiKueue manager-worker disconnect scenarios; representative PRs pr-7392, pr-8484, pr-8658, pr-8709, pr-9359, pr-10082, pr-10422, pr-10510, pr-10524.
- `wiki/reviewer-mbobrovskyi.md` — NEW: profile of @mbobrovskyi as test-approver and dependency-approver; "do we need this?" pattern, duplication/helper extraction, multi-concern PR splitting, suggestion-block Go idioms, delegation to top approvers via `/assign`; representative PRs pr-10244, pr-10294, pr-10323, pr-10388, pr-10595.
- `wiki/reviewer-pbundyra.md` — NEW: profile of @PBundyra focused on API design and Kubernetes versioning practices (no in-place removal of beta fields, `+required` vs `omitempty` markers, deprecation migration paths, KEP-first workflow); representative PRs pr-8861, pr-10244, pr-10388.

**Index updates**:

- Renamed "Reviewer profiles" section to "Reviewers and code quality" with entries for all new pages.
- Bumped `Last updated` to 2026-05-12.

**Method**: parallel research agents extracted recurring patterns and direct quotes from PR comment threads per reviewer; `OWNERS_ALIASES` consulted to confirm roles and path-filter responsibilities; `CONTRIBUTING.md` and `.golangci.yaml` checked to ground the formal-tooling sections in code-quality.md.

**Cross-linking**: each reviewer page links to the others, to `reviewers.md`, and to `code-quality.md`. `code-quality.md` links into the technical pages (`testing`, `feature-gates`, `scheduler-internals`, `preemption`, `cache-architecture`, `multikueue`, `job-framework-interface`, `release-process`). Pre-existing `reviewer-mimowo.md` is referenced but not modified.

**Out of scope**: dedicated profile pages for the second-tier reviewers (kannon92, pajakd, olekzabl, kshalot, sohankunkerkar) — listed in `reviewers.md` only with focus areas.

## 2026-05-11

### v0.16.7 / v0.17.2 / v0.18.0 ingest

**Data-collection commit**: `b8776e3175da41ba110c3213e5b7aebdd7f5422e`

**Operator**: Claude Code, per the standing wiki ingest workflow.

**Source files analysed** (283 new + 184 updated raw files in this collection run; the new files are listed in full below):

- Issues (61): `issue-10705`, `issue-10706`, `issue-10750`, `issue-10751`, `issue-10759`, `issue-10773`, `issue-10777`, `issue-10778`, `issue-10802`, `issue-10807`, `issue-10812`, `issue-10813`, `issue-10814`, `issue-10815`, `issue-10816`, `issue-10822`, `issue-10824`, `issue-10827`, `issue-10831`, `issue-10847`, `issue-10848`, `issue-10852`, `issue-10861`, `issue-10865`, `issue-10866`, `issue-10872`, `issue-10876`, `issue-10880`, `issue-10897`, `issue-10901`, `issue-10902`, `issue-10904`, `issue-10911`, `issue-10912`, `issue-10913`, `issue-10918`, `issue-10920`, `issue-10926`, `issue-10929`, `issue-10932`, `issue-10933`, `issue-10934`, `issue-10938`, `issue-10939`, `issue-10942`, `issue-10946`, `issue-10953`, `issue-10960`, `issue-10965`, `issue-10968`, `issue-10986`, `issue-10988`, `issue-10991`, `issue-10995`, `issue-11000`, `issue-11003`, `issue-11006`, `issue-11024`, `issue-11029`, `issue-11055`, `issue-11061`.
- PRs (222): `pr-10686`, `pr-10707`, `pr-10723`, `pr-10744`, `pr-10745`, `pr-10747`, `pr-10754`, `pr-10755`, `pr-10779`, `pr-10784`, `pr-10785`, `pr-10797`–`pr-10801`, `pr-10803`–`pr-10806`, `pr-10808`–`pr-10811`, `pr-10817`–`pr-10821`, `pr-10823`, `pr-10825`, `pr-10826`, `pr-10828`–`pr-10830`, `pr-10832`–`pr-10846`, `pr-10849`–`pr-10851`, `pr-10853`–`pr-10860`, `pr-10862`–`pr-10864`, `pr-10867`–`pr-10871`, `pr-10873`–`pr-10875`, `pr-10877`–`pr-10895`, `pr-10898`–`pr-10900`, `pr-10903`, `pr-10905`–`pr-10910`, `pr-10914`–`pr-10917`, `pr-10919`, `pr-10921`–`pr-10925`, `pr-10927`, `pr-10928`, `pr-10930`, `pr-10931`, `pr-10935`–`pr-10937`, `pr-10940`, `pr-10941`, `pr-10943`–`pr-10945`, `pr-10947`–`pr-10952`, `pr-10954`–`pr-10959`, `pr-10961`–`pr-10964`, `pr-10966`, `pr-10967`, `pr-10969`–`pr-10985`, `pr-10987`, `pr-10989`, `pr-10990`, `pr-10992`–`pr-10994`, `pr-10996`–`pr-10999`, `pr-11001`, `pr-11002`, `pr-11004`, `pr-11005`, `pr-11007`–`pr-11023`, `pr-11025`–`pr-11028`, `pr-11030`–`pr-11054`, `pr-11056`–`pr-11060`.

**Triage outcome**: of the 283 new files, ~75 carry merged behaviour worth documenting. The remainder are open issues, open/draft PRs, KEPs, flaky-test reports, release-tracking issues, dependency bumps, and test-infra cleanups — all excluded by the "merged, shipped behaviour only" rule from CLAUDE.md.

**Wiki pages updated** (no new pages — depth on existing pages favoured per the prompt):

- `wiki/cluster-queue.md` — NEW sections: "Finalizer (`kueue.x-k8s.io/cluster-queue`)" documenting the scheduler-cleanup race and its fix in [PR #10821](https://github.com/kubernetes-sigs/kueue/pull/10821) (cherry-picked to release-0.16, release-0.17 in v0.16.7 / v0.17.2; tracked in [issue #10759](https://github.com/kubernetes-sigs/kueue/issues/10759)); "Configuration: `quotaCheckStrategy` (alpha, v0.18)" covering the new field gated by the `QuotaCheckStrategy` feature gate, with `IgnoreUndeclared` mode (v0.18.0 release note from [issue #10861](https://github.com/kubernetes-sigs/kueue/issues/10861)).
- `wiki/concurrent-admission.md` — NEW "Implementation details (v0.18 hardening)" section covering: scheduling-equivalence hash for Variants ([PR #10910](https://github.com/kubernetes-sigs/kueue/pull/10910)), parent → Variant indexer ([PR #10921](https://github.com/kubernetes-sigs/kueue/pull/10921) / [issue #10904](https://github.com/kubernetes-sigs/kueue/issues/10904)), skip-less-favorable-Variant guard ([PR #10917](https://github.com/kubernetes-sigs/kueue/pull/10917) / [issue #10913](https://github.com/kubernetes-sigs/kueue/issues/10913)), Variant lifecycle Events ([PR #10951](https://github.com/kubernetes-sigs/kueue/pull/10951)), comma-separated annotation parsing cleanup ([PR #10957](https://github.com/kubernetes-sigs/kueue/pull/10957)), `preemption.Target` wrapping cleanup ([PR #10954](https://github.com/kubernetes-sigs/kueue/pull/10954)); also updated the StrictFIFO constraint to note the new webhook rejection in [PR #11022](https://github.com/kubernetes-sigs/kueue/pull/11022).
- `wiki/failure-recovery.md` — NEW "Pods already in a terminal phase" subsection: terminal-phase (Failed/Succeeded) pods on unreachable nodes are now also force-deleted when annotated, fixing JobSet cascade-deletion deadlocks ([PR #10853](https://github.com/kubernetes-sigs/kueue/pull/10853) cherry-picked in v0.16.7 / v0.17.2, KEP follow-up [PR #10854](https://github.com/kubernetes-sigs/kueue/pull/10854), tracked in [issue #10847](https://github.com/kubernetes-sigs/kueue/issues/10847)).
- `wiki/fair-sharing.md` — NEW: "Where you can set `fairSharing.weight` — CQ vs Cohort" clarifying the per-level semantics and the documentation gap in [issue #10872](https://github.com/kubernetes-sigs/kueue/issues/10872); "`SubtreeQuota` invalidation on cohort deletion" describing the cache-staleness fix in [PR #10797](https://github.com/kubernetes-sigs/kueue/pull/10797); "Nil-pointer panic on cohort-less CQs" describing the [PR #10891](https://github.com/kubernetes-sigs/kueue/pull/10891) fix.
- `wiki/feature-gates.md` — Three new bullets (`FinishOrphanedWorkloads` downgrade with full root-cause writeup citing [PR #11010](https://github.com/kubernetes-sigs/kueue/pull/11010) / [PR #11014](https://github.com/kubernetes-sigs/kueue/pull/11014) / [issue #10901](https://github.com/kubernetes-sigs/kueue/issues/10901); new alpha `QuotaCheckStrategy`; new alpha action-required `RejectUpdatesToCQWithInvalidOnFlavors`); new "v0.18 graduations" subsection listing `MultiKueueRedoAdmissionOnEvictionInWorker`, `MultiKueueWaitForWorkloadAdmitted`, `SkipFinalizersForPodsSuspendedByParent`.
- `wiki/integration-appwrapper.md` — NEW "AppWrapper version pin" section: v0.18.0 ships against AppWrapper v1.2.1 ([PR #10898](https://github.com/kubernetes-sigs/kueue/pull/10898)); dependency-only patch.
- `wiki/integration-leaderworkerset.md` — NEW "v0.18.0 behaviour changes" with four subsections: `nodeSelector` mutability on running LWS (#10275, cherry-picks [PR #10944](https://github.com/kubernetes-sigs/kueue/pull/10944) / [PR #10930](https://github.com/kubernetes-sigs/kueue/pull/10930)), `queue-name` mutable while idle (#4932), `WorkloadKeyForLeaderWorkerSet` helper unification (#8843, cherry-pick [PR #10945](https://github.com/kubernetes-sigs/kueue/pull/10945)), PodTemplate metadata propagation (#10330, closes [issue #10326](https://github.com/kubernetes-sigs/kueue/issues/10326)).
- `wiki/integration-rayjob.md` — NEW "Ray version pin (v0.18.0)" section: Ray bumped 2.41.0 → 2.53.0 ([PR #10707](https://github.com/kubernetes-sigs/kueue/pull/10707) with cherry-picks [PR #10958](https://github.com/kubernetes-sigs/kueue/pull/10958) / [PR #10959](https://github.com/kubernetes-sigs/kueue/pull/10959)) due to opencensus SIGABRT in 2.41.0; resource baseline implications.
- `wiki/integration-trainjob.md` — NEW "Mutating webhook scope (v0.18.0)" section: webhook no longer patches the referenced TrainingRuntime, only the TrainJob itself ([PR #10829](https://github.com/kubernetes-sigs/kueue/pull/10829) / fixes #10099); avoids race when one runtime is shared across namespaces.
- `wiki/metrics.md` — NEW "Cohort CPU unit fix" subsection ([PR #10747](https://github.com/kubernetes-sigs/kueue/pull/10747) / [issue #10746](https://github.com/kubernetes-sigs/kueue/issues/10746)) explaining the `kueue_cohort_subtree_*` milliCPU-vs-CPU-units bug; "Stale cohort metrics after subtree change" cross-link to [fair-sharing](fair-sharing.md); new "v0.18.0 metric changes" listing `workload_eviction_latency_seconds` (new histogram, #10323) and the `evicted_workloads_once_total` `detailed_reason` → `underlying_cause` rename (#10637, action-required).
- `wiki/release-process.md` — Updated representative release tracking with v0.16.7 ([issue #10706](https://github.com/kubernetes-sigs/kueue/issues/10706)), v0.17.2 ([issue #10705](https://github.com/kubernetes-sigs/kueue/issues/10705)), v0.18.0 ([issue #10861](https://github.com/kubernetes-sigs/kueue/issues/10861)); NEW "v0.18.0 highlights" section summarising the action-required items, new features, stable graduations, and notable bug fixes from the v0.18.0 changelog.
- `wiki/scheduler-internals.md` — NEW "Inadmissible-workload requeue guard" subsection covering [PR #11014](https://github.com/kubernetes-sigs/kueue/pull/11014) and the `FinishOrphanedWorkloads` regression motivation; NEW "Second-pass seeding (multi-resource workloads)" subsection covering [PR #11005](https://github.com/kubernetes-sigs/kueue/pull/11005) / fixes #9048 (multi-resource second-pass double-counting bug).
- `wiki/topology-aware-scheduling.md` — NEW "Snapshot internals (`tas_flavor_snapshot.go`)" with three deep subsections: empty-children over-estimation in `stateWithLeader` ([PR #10841](https://github.com/kubernetes-sigs/kueue/pull/10841) cherry-pick of #10783, prep [PR #10843](https://github.com/kubernetes-sigs/kueue/pull/10843), tracked in [issue #10778](https://github.com/kubernetes-sigs/kueue/issues/10778) and [issue #10812](https://github.com/kubernetes-sigs/kueue/issues/10812)); negative state propagation into `TopologyAssignment.podCounts.individual` ([PR #10949](https://github.com/kubernetes-sigs/kueue/pull/10949)); multi-resource second-pass double-counting ([PR #11005](https://github.com/kubernetes-sigs/kueue/pull/11005)); NEW "Performance: incremental non-TAS usage cache" describing the per-node aggregation cache in #10366 (cherry-pick [PR #11041](https://github.com/kubernetes-sigs/kueue/pull/11041)); NEW "NodeHotSwap 'late pods'" subsection covering #10760 (cherry-picks [PR #10837](https://github.com/kubernetes-sigs/kueue/pull/10837) / [PR #10838](https://github.com/kubernetes-sigs/kueue/pull/10838)).

**Excluded items of note** (not documented; visible in this batch but not yet shipped behaviour):

- Open ConcurrentAdmission proposals: `HoldFirstAdmission` mode ([issue #10911](https://github.com/kubernetes-sigs/kueue/issues/10911)), mutable `concurrentAdmissionPolicy` API ([issue #10912](https://github.com/kubernetes-sigs/kueue/issues/10912)), reaction to ClusterQueue `resourceGroups` changes ([issue #10918](https://github.com/kubernetes-sigs/kueue/issues/10918)), single-Variant-eviction policy ([issue #10920](https://github.com/kubernetes-sigs/kueue/issues/10920)).
- Open TAS/preemption bug reports: TAS preemption skipped for Deployment-backed workloads ([issue #10929](https://github.com/kubernetes-sigs/kueue/issues/10929)), `flavorFungibility: TryNextFlavor` ghost-quota deadlock ([issue #10824](https://github.com/kubernetes-sigs/kueue/issues/10824)), FairSharing + TAS conflict ([issue #10815](https://github.com/kubernetes-sigs/kueue/issues/10815)), TAS `preferredDuringSchedulingIgnoredDuringExecution` support ([issue #10902](https://github.com/kubernetes-sigs/kueue/issues/10902) / open [PR #10903](https://github.com/kubernetes-sigs/kueue/pull/10903)), Decouple non-leader TAS from `stateWithLeader` ([issue #10812](https://github.com/kubernetes-sigs/kueue/issues/10812)).
- Open MultiKueue / admission bugs: Workload `Admitted` condition not flipped on AdmissionCheck Rejection ([issue #10807](https://github.com/kubernetes-sigs/kueue/issues/10807)), MultiKueue Prebuilt Preemption Event clarity ([issue #10968](https://github.com/kubernetes-sigs/kueue/issues/10968)), FeatureGates not validated on configMap/CLI input ([issue #10866](https://github.com/kubernetes-sigs/kueue/issues/10866) / open fix [PR #10931](https://github.com/kubernetes-sigs/kueue/pull/10931)).
- Open features/proposals: scheduling-goodput metric ([issue #10813](https://github.com/kubernetes-sigs/kueue/issues/10813) / WIP [PR #10987](https://github.com/kubernetes-sigs/kueue/pull/10987)), per-Workload metrics ([issue #10876](https://github.com/kubernetes-sigs/kueue/issues/10876)), Inadmissible-Workloads metrics ([issue #10852](https://github.com/kubernetes-sigs/kueue/issues/10852) / open [PR #10899](https://github.com/kubernetes-sigs/kueue/pull/10899)), pending-resource metric for head-of-queue ([issue #10897](https://github.com/kubernetes-sigs/kueue/issues/10897)), workload/job dependencies API ([issue #11024](https://github.com/kubernetes-sigs/kueue/issues/11024)), Kueue + Grove integration ([issue #10831](https://github.com/kubernetes-sigs/kueue/issues/10831)), `WorkloadPriorityClassDefaulting` (open [PR #10798](https://github.com/kubernetes-sigs/kueue/pull/10798)), composable MultiKueue dispatcher (open [PR #10784](https://github.com/kubernetes-sigs/kueue/pull/10784) / [PR #10937](https://github.com/kubernetes-sigs/kueue/pull/10937)), TAS LFC fragmentation reduction ([PR #10878](https://github.com/kubernetes-sigs/kueue/pull/10878)), DRA → Beta ([PR #10996](https://github.com/kubernetes-sigs/kueue/pull/10996)), Extended Resources → Beta ([PR #10973](https://github.com/kubernetes-sigs/kueue/pull/10973)).
- Documentation/skills/test-infra/release plumbing: numerous merged docs (ConcurrentAdmission docs, Quick Start guide, KubeCon talk update, multikueue-e2e docs), agent-skills additions and skill-tooling work, Helm-test deduplication, test wrappers / labels (`GroupNameLabel`, `PrebuiltWorkloadLabel`), Eventually-wrapping for flake reduction, e2e timeout/recovery bumps, Dockerfile multi-arch fixes, controller-runtime Event Recorder migration ([PR #10971](https://github.com/kubernetes-sigs/kueue/pull/10971) open), HA follower-cache regression test ([PR #10811](https://github.com/kubernetes-sigs/kueue/pull/10811) — test only; the underlying fix was #10518/#10529, already shipped).

**Note for future ingests**: many of the open items above are in active development and will likely land in a future patch or v0.19; revisit when their PRs merge. In particular [PR #10996](https://github.com/kubernetes-sigs/kueue/pull/10996) (DRA → Beta), [PR #10973](https://github.com/kubernetes-sigs/kueue/pull/10973) (Extended Resources → Beta), [PR #10798](https://github.com/kubernetes-sigs/kueue/pull/10798) (WorkloadPriorityClassDefaulting), [PR #10878](https://github.com/kubernetes-sigs/kueue/pull/10878) (TAS fragmentation), and the open MultiKueue dispatcher refactors will each warrant page updates when shipped.

## 2026-05-06

### MultiKueueCluster reconnect mechanics

**Source**: `pkg/controller/admissionchecks/multikueue/multikueuecluster.go` (read directly), prompted by user question about a multikueue e2e log showing two `setting client config` errors 6 ms apart with `retryAfter: 5s` and `retryAfter: 10s`.

**What changed**:

- `wiki/multikueue.md` — added "MultiKueueCluster reconnect mechanics" section documenting the `2^(n-1) * 5s` backoff (capped at ~5m20s, `retryMaxSteps=7`), the `failedConnAttempts` / `connecting` state, and why the condition flip `True/Connected → False/ClientConnectionFailed` causes a self-triggered second reconcile (status-update event re-enqueues the cluster before `RequeueAfter` fires; the cascade stops after one extra cycle because the second status write is a no-op via `cmpConditionState`).

**Why it's worth a wiki entry**: not visible from the [multikueue](multikueue.md) high-level flow; the "double error in the same second" pattern is a real operational footgun when reading manager logs.

## 2026-04-30

### Reviewer profile: mimowo

**Data-collection commit**: `663bb2a2f206bf7f721aebef491d25ac8efb21ee`

**Operator**: Claude Code, driven by user request to analyze maintainer review style for LLM code-review agents.

**What was created**:

- `wiki/reviewer-mimowo.md` — NEW page profiling @mimowo's review philosophy, patterns, communication style, and a checklist for LLM reviewers. Drawn from analysis of review comments across 6,000+ PRs where @mimowo participated, with representative deep reads of [PR #4444](https://github.com/kubernetes-sigs/kueue/pull/4444), [PR #8082](https://github.com/kubernetes-sigs/kueue/pull/8082), [PR #8151](https://github.com/kubernetes-sigs/kueue/pull/8151), [PR #8186](https://github.com/kubernetes-sigs/kueue/pull/8186), [PR #8341](https://github.com/kubernetes-sigs/kueue/pull/8341), [PR #8464](https://github.com/kubernetes-sigs/kueue/pull/8464), [PR #8530](https://github.com/kubernetes-sigs/kueue/pull/8530), [PR #8805](https://github.com/kubernetes-sigs/kueue/pull/8805), [PR #9311](https://github.com/kubernetes-sigs/kueue/pull/9311), [PR #9619](https://github.com/kubernetes-sigs/kueue/pull/9619).

**What changed**:

- `wiki/index.md` — added "Reviewer profiles" section at the bottom; linked `reviewer-mimowo.md` (deleted on 2026-12-09).

**Scope and method**:

Grepped all 8,241 PR files for `@mimowo` comments; identified PRs with 5+ comments from them; read 10 representative PRs spanning 2025-03 through 2026-04 to collect inline review comments, prose feedback, and approval patterns. Synthesized into categories: backwards compatibility, naming, API design, test requirements, log verbosity, helper extraction, communication vocabulary, approval workflow.

## 2026-04-28

### Lint pass on the bulk-expansion entry

**Operator**: Claude Code, follow-up to the same-day gap-analysis ingest.

**What changed**:

- Inline source citations on the 19 new pages stripped of the redundant `raw/kueue/` prefix; paths are now repo-relative (e.g. `(source: keps/4136-admission-fair-sharing/README.md)`), matching the convention already in use on the testing pages.
- Stage labels normalized: every new page that documents a single feature now carries a top-of-page `> **Stage: X** — feature-gate \`Name\`, …` blockquote. Pages that previously held a separate `## Stage` or `## Feature gate` section have had it folded into the top callout. Pages without a single owning feature (`scheduler-internals`, `cache-architecture`, `debugging-guide`) intentionally have no callout.
- `wiki/index.md` — `**[Stable/GA]**` on `[[resource-transformer]]` collapsed to `**[Stable]**`; `Last updated` bumped.
- `wiki/feature-gates.md` — extended the "Gates that have shipped" list to cover `AdmissionFairSharing`, `ConcurrentAdmission`, `MultiKueueOrchestratedPreemption`, `AdmissionGatedBy`, `WorkloadPriorityBoost`, `FailureRecovery`, `MaxExecTime`, `ManagedJobsNamespaceSelectorAlwaysRespected`, `DRAExtendedResources`, `SparkApplicationIntegration`. Existing `LocalQueueDefaulting` bullet repointed at `[[local-queue-defaulting]]`. Added a config-only-knobs callout for `objectRetentionPolicies` and `integrations.frameworks`.
- Wired the eight orphan pages: `[[concurrent-admission]]` from `admission-check`, `scheduler-internals`, `workload`; `[[debugging-guide]]` from `architecture`, `kueuectl`, `metrics`, `scheduler-internals`; `[[integration-spark]]`, `[[integration-statefulset]]`, `[[integration-trainjob]]` from `integrations`; `[[multikueue-orchestrated-preemption]]` from `multikueue`, `preemption`; `[[preemption-cost]]` from `preemption`, `workload-priority`; `[[workload-garbage-collection]]` and `[[workload-max-execution-time]]` from `workload`.
- `[[kueue-overview]]` cross-linked from `integrations`, `kueuectl`, `debugging-guide` (it was previously only linked from `architecture`).
- `wiki/dra.md` — Related-pages list now includes `[[provisioning-request]]`. The duplicated DRA-vs-resource-transformer comparison was collapsed to a one-line cross-link to the canonical version on `[[resource-transformer]]`.
- `wiki/log.md` — annotated the `[[wiki-page]]` literal (line 58) as a placeholder so readers don't mistake it for a broken link.

**Not changed**: the `**Sources**:` headers on individual pages still carry the full `raw/kueue/...` paths, since those serve as a self-contained "where this came from" reference and the redundancy is one-line, not per-paragraph.

### Gap analysis and bulk wiki expansion (19 new pages)

**Data-collection commit**: `663bb2a2f206bf7f721aebef491d25ac8efb21ee`

**Operator**: Claude Code, driven by a gap analysis of KEPs in `raw/kueue/keps/` and job types in `raw/kueue/pkg/controller/jobs/` that lacked wiki coverage.

**What was created** (19 new pages):

#### Features and scheduling
- `wiki/dra.md` — **Alpha** DRA support (KEP-2941): ResourceClaimTemplate and extended-resource paths, `deviceClassMappings` config, feature gates `DynamicResourceAllocation` + `DRAExtendedResources`.
- `wiki/resource-transformer.md` — **GA** Configurable resource transformers (KEP-2937): Replace/Retain modes, MIG GPU slicing, budget credits use case, `multiplyBy` field.
- `wiki/admission-fair-sharing.md` — **Beta** Admission fair sharing (KEP-4136): usage-decay, entry penalty, AdmissionScope, weight config; distinct from preemption-based fair sharing.
- `wiki/concurrent-admission.md` — **Alpha** Concurrent admission (KEP-8691): Parent/Variant Workload model, flavor racing, migration policies.
- `wiki/admission-gated-by-annotation.md` — **Alpha** `kueue.x-k8s.io/admission-gated-by` annotation (KEP-6915): delay admission for external controllers patching resource requests.
- `wiki/preemption-cost.md` — **Alpha** `kueue.x-k8s.io/priority-boost` annotation (KEP-7990): dynamic effective priority for scheduling and preemption candidate ordering.
- `wiki/multikueue-orchestrated-preemption.md` — **Alpha** MultiKueue orchestrated preemption (KEP-8303): PreemptionGate API, serialized ungating, 5-min timeout.
- `wiki/failure-recovery.md` — **Alpha** Failure recovery (KEP-6757): zombie pod force-delete, `safe-to-forcefully-delete` annotation, `FailureRecovery` gate.
- `wiki/workload-max-execution-time.md` — **Beta** Maximum execution time (KEP-3125): `spec.maximumExecutionTimeSeconds`, accumulation across preemption cycles, deactivation outcome.

#### Operator tooling
- `wiki/workload-garbage-collection.md` — **Stable** GC of finished/deactivated Workloads (KEP-1618): `objectRetentionPolicies` config, cascade deletion warning.
- `wiki/local-queue-defaulting.md` — **Stable** LocalQueue defaulting (KEP-2936): auto-inject `queue-name: default` when a `default` LQ exists in the namespace.
- `wiki/manage-jobs-selectively.md` — **Stable** Selective job management (KEP-3589): `manageJobsWithoutQueueName` + `managedJobsNamespaceSelector`, namespace-selector patterns.

#### New integrations
- `wiki/integration-spark.md` — **Alpha** SparkApplication (Spark Operator v2): driver+executor PodSets, no dynamic allocation, no MultiKueue support.
- `wiki/integration-statefulset.md` — **Beta** StatefulSet: pod scheduling gates (no spec.suspend), MultiKueue adapter with limited status sync.
- `wiki/integration-trainjob.md` — **Alpha** TrainJob (Training Operator v2): delegates PodSets to child JobSet, reclaimable pods, full MultiKueue status sync.

#### Developer and debugging
- `wiki/job-framework-interface.md` — **Stable** GenericJob interface (KEP-369): all required methods, optional interfaces, base reconciler, webhook scaffolding, integration registration.
- `wiki/debugging-guide.md` — Synthesized from source code and GitHub issues: workload condition table, 6 root cause categories (quota, flavor mismatch, admission check, PodsReady timeout, TAS, deactivation), kueuectl commands, Prometheus metrics.
- `wiki/scheduler-internals.md` — The 6-phase scheduling cycle (Heads → Snapshot → Nominate → Iterator → processEntry → Requeue), FlavorAssigner modes (Fit/Preempt/NoFit), quota tiers, fair-sharing iterator.
- `wiki/cache-architecture.md` — Scheduler cache vs queue manager, per-cycle snapshot, `hierarchy.Manager`, cycle detection, informer-based consistency model.

**Also changed**:
- `wiki/index.md` — 19 new entries added under existing and new subsections; alpha/beta/stable labels added to relevant entries.
- `wiki/dra.md` — added prominent alpha callout block after the stage reminder from user.

**Sources**: `raw/kueue/keps/` (KEPs 2941, 2937, 4136, 8691, 6915, 7990, 8303, 6757, 3125, 1618, 2936, 3589, 369), `raw/kueue/pkg/scheduler/`, `raw/kueue/pkg/cache/`, `raw/kueue/pkg/controller/jobframework/`, `raw/kueue/pkg/controller/jobs/{sparkapplication,statefulset,trainjob}/`, `raw/kueue/pkg/dra/`, `raw/github/kubernetes-sigs__kueue/` (selected issues for debugging patterns).

## 2026-04-27

### Triage-only batch (no wiki changes)

**Data-collection commit**: `663bb2a2f206bf7f721aebef491d25ac8efb21ee`

**Source files reviewed**:

- Issues: `issue-10766.md`, `issue-10786.md`, `issue-10792.md`, `issue-10795.md`
- PRs: `pr-10725.md`, `pr-10752.md`, `pr-10753.md`, `pr-10760.md`, `pr-10775.md`, `pr-10780.md`, `pr-10782.md`, `pr-10783.md`, `pr-10788.md`, `pr-10793.md`, `pr-10794.md`, `pr-10796.md`

**Outcome**: No wiki pages created or updated. All items fall under the exclusion rules:

- `issue-10766` — KEP discussion ("Composable dispatcher" for MultiKueue); proposal-stage.
- `issue-10786`, `issue-10792` — flaky-test report and E2E cleanup task; admin/test-infra.
- `issue-10795` — open RayService bug ("Redis cleanup jobs enter Suspended"); not yet fixed.
- `pr-10725` — open MultiKueue past-execution-time bug fix; unmerged.
- `pr-10752` — open TAS test fix; unmerged + test-infra.
- `pr-10753` — merged but `kind/flake` only; the bug analysis surfaced a real CQ-cleanup race (CQ may stick around if last evicting workloads + LQ are deleted in a narrow window) which the maintainers explicitly deferred to a separate issue rather than fixing in shipped code. No behaviour change to record.
- `pr-10760` — open TAS NodeHotSwap "late pods" UnhealthyNodes pollution fix; unmerged.
- `pr-10775` — open Dockerfile multi-arch fix; release/build infra.
- `pr-10780` — open additional perf tests; test infra.
- `pr-10782` — open indexer-test addition; test infra.
- `pr-10783` — open TAS `stateWithLeader` aggregation fix for grouped PodSets; unmerged.
- `pr-10788` — merged backport (release-0.17) of an MK e2e flake timeout bump; admin/test-infra.
- `pr-10793`, `pr-10794` — zh-CN doc translations; localization, no behaviour.
- `pr-10796` — open KEP-10765 (`WorkloadPriorityClassDefaulting` feature gate proposal); proposal-stage.

**Note for future ingests**: PR #10725 (MultiKueue past-execution-time), #10760 (TAS late-pods/UnhealthyNodes), #10783 (TAS grouped-PodSet `stateWithLeader`), and the KEP-10765 implementation should be revisited once merged — they each refine non-obvious controller invariants worth documenting in `[[multikueue]]`, `[[topology-aware-scheduling]]`, or `[[workload-priority]]`.

## 2026-04-23

### Developer-workflow (testing) section

**Operator**: Claude Code, per the `/ultraplan` executed on 2026-04-23 (developer testing wiki).

**What was created**:

- `wiki/testing.md` — landing page for the new Developer-workflow section. Test pyramid (unit / integration / e2e), prerequisites, `make kind-image-build` vs `make image-build` ([PR #5414](https://github.com/kubernetes-sigs/kueue/pull/5414)), per-tier run commands, four focus strategies (label filter, `--focus`, `ginkgo.FIt`, narrowed package), CI job map (attested subset), `TEST_LOG_LEVEL`, bot commands (`/retest`, `/test <job>`, `/retitle`), flake-debugging playbook, `make verify` / `make lint-fix` / `make update-helm` / `make generate manifests` notes.
- `wiki/testing-integration.md` — `envtest` suites under `test/integration/`; directory map (singlecluster, multikueue, framework); four CI variants (main/baseline/extended/multikueue); label taxonomy (controllers, jobs, features, areas, slow/redundant); Ginkgo conventions (`Ordered`, `ContinueOnFailure`, `DescribeTable`, `DeferCleanup`, builders in `pkg/util/testing`, helpers in `test/util/util.go`); timeout-constant table from `test/util/constants.go`; three flake patterns citing [issue #9952](https://github.com/kubernetes-sigs/kueue/issues/9952) and [issue #9954](https://github.com/kubernetes-sigs/kueue/issues/9954).
- `wiki/testing-e2e.md` — full suite matrix (singlecluster, multikueue, multikueue-sequential, multikueue-dra, tas, dra, certmanager, sequential/baseline, sequential/extended, upgrade, kueueviz, k8s-main-was); `E2E_MODE=ci|dev` lifecycle from `hack/testing/e2e-common.sh`; dev-mode speedup vars (`E2E_SKIP_REINSTALL`, `E2E_SKIP_IMAGE_RELOAD`, `E2E_ENFORCE_OPERATOR_UPDATE`); the verbatim MultiKueue invocation from [issue #10200](https://github.com/kubernetes-sigs/kueue/issues/10200); parallelization defaults; legacy `E2E_RUN_ONLY_ENV` attach mode; flake patterns from [issue #6525](https://github.com/kubernetes-sigs/kueue/issues/6525), [issue #3044](https://github.com/kubernetes-sigs/kueue/issues/3044), [issue #10200](https://github.com/kubernetes-sigs/kueue/issues/10200).
- `wiki/testing-performance.md` — scheduler perf targets and configs (baseline, TAS); `SCALABILITY_*` env vars; `hack/testing/compare-performance.sh`; primary metric signals; explicit note that Prow job names for perf are not individually attested in the raw/github corpus.

**Also changed**:

- `wiki/index.md` — added a "Developer workflow" section after "Lifecycle and performance" with the four new pages.
- `wiki/performance-and-scale.md` — reciprocal link to [testing-performance](testing-performance.md) under Related pages.

**Sources cited inline**: [issue #9952](https://github.com/kubernetes-sigs/kueue/issues/9952), [issue #9954](https://github.com/kubernetes-sigs/kueue/issues/9954), [issue #3044](https://github.com/kubernetes-sigs/kueue/issues/3044), [issue #6525](https://github.com/kubernetes-sigs/kueue/issues/6525), [issue #10200](https://github.com/kubernetes-sigs/kueue/issues/10200), [PR #2415](https://github.com/kubernetes-sigs/kueue/pull/2415), [PR #5414](https://github.com/kubernetes-sigs/kueue/pull/5414), [PR #6906](https://github.com/kubernetes-sigs/kueue/pull/6906). Authoritative repo files cited by path: `Makefile-test.mk`, `hack/testing/e2e-common.sh`, `hack/testing/e2e-test.sh`, `hack/testing/e2e-multikueue-test.sh`, `hack/testing/performance-test.sh`, `hack/testing/compare-performance.sh`, `test/util/constants.go`, `test/util/util.go`, `site/content/en/docs/contribution_guidelines/testing.md`, and the `test/integration/`, `test/e2e/`, `test/performance/` trees.

**Correction noted**: The 2026-04-23 bulk-ingest entry above stated that `raw/kueue/` was uninitialized. That is no longer true — the submodule is populated, so this section could cite `Makefile-test.mk`, the `hack/testing/*.sh` runners, and the `test/` tree directly.

### Convert citations to Obsidian wiki-link style

**Operator**: Claude Code, per a follow-up request to the `/ultraplan` lint pass.

**What was changed**:

Converted all 300 inline source citations across 36 wiki pages from `(source: issue-NNN.md)` / `(source: pr-NNN.md)` form to Obsidian wiki-links `[[issue-NNN]]` / `[[pr-NNN]]`. Descriptive text after the em-dash is preserved, e.g. `([[issue-9633]] — confirms v0.17 GA)`. Bare in-prose references like `issue-3450.md` were also converted. The style-description sentence on line 23 of this log was updated to reflect the new convention.

**Rationale**: Obsidian-style wiki-links render as clickable references in Obsidian (and compatible viewers), let the existing `[[wiki-page]]` (placeholder) convention extend uniformly to raw sources, and make it trivial to navigate from any claim to its source file under `raw/github/kubernetes-sigs__kueue/`.

### Lint pass (citations + ProvisioningRequest page)

**Operator**: Claude Code, per the `/ultraplan` executed on 2026-04-23 (lint the wiki).

**What was changed**:

- `wiki/feature-gates.md` — corrected `LocalQueueDefaulting` GA citation from [PR #3652](https://github.com/kubernetes-sigs/kueue/pull/3652) (KEP design PR, merged 2024-12-03) to [issue #9633](https://github.com/kubernetes-sigs/kueue/issues/9633) (confirms v0.17 GA). Softened the `AdmissionCheckRetry` bullet: dropped the [issue #10618](https://github.com/kubernetes-sigs/kueue/issues/10618) citation (that issue is about surface-message improvements, not the feature gate), marked the retry-across-flavors semantics claim as needing verification.
- `wiki/admission-check.md` — rewrote the `Retry` bullet to accurately cite [issue #10618](https://github.com/kubernetes-sigs/kueue/issues/10618) as "improving the surfaced reason for Retry"; slimmed the ProvisioningRequest bullet and `admissionCheckStrategy` paragraph to summaries that link to the new `[[provisioning-request]]` page; added the new page to Related pages.
- `wiki/provisioning-request.md` — NEW concept page covering controller + API object, `ProvisioningRequestConfig` (with `managedResources`), per-flavor gating via `admissionCheckStrategy`, tolerations/nodeSelectors flow-through, DWS (Dynamic Workload Scheduler) mode, and Retry interaction. Cites [issue #2572](https://github.com/kubernetes-sigs/kueue/issues/2572), [issue #2213](https://github.com/kubernetes-sigs/kueue/issues/2213), [issue #2260](https://github.com/kubernetes-sigs/kueue/issues/2260), [issue #10660](https://github.com/kubernetes-sigs/kueue/issues/10660).
- `wiki/index.md` — added `[[provisioning-request]]` under "Admission and scheduling" after `[[admission-check]]`.

**Also flagged (not fixed)**:

- Weakly connected operator-tooling pages (`dashboard`, `importer`, `kueuectl`, `release-process`) each have only one non-index inbound link. They are not orphans per CLAUDE.md's definition; improvement deferred.
- DRA / `DynamicResourceAllocation` (KEP-2941) does not yet warrant its own page (3 references total, no dedicated source ingested into `raw/`). Deferred.

### Initial bulk ingest

**Source**: `raw/github/kubernetes-sigs__kueue/` — 2,427 issues + 8,229 pull requests scraped from `kubernetes-sigs/kueue` (through April 2026).

**Operator**: Claude Code, per the `/ultraplan` executed on 2026-04-23.

**What was created**:

- `wiki/index.md` — table of contents with 30+ entries, organized into seven sections (Start here, Core API objects, Admission and scheduling, Advanced scheduling, Integrations, Operator tooling, Lifecycle and performance).
- Core concept pages: `kueue-overview`, `architecture`, `cluster-queue`, `local-queue`, `cohort`, `resource-flavor`, `workload`.
- Admission and scheduling: `admission`, `admission-check`, `queueing-strategy`, `preemption`, `fair-sharing`, `borrowing-and-lending`, `workload-priority`, `gang-scheduling`, `elastic-jobs`.
- Advanced scheduling: `topology-aware-scheduling`, `multikueue`.
- Integrations: `integrations` + `integration-batchjob`, `integration-jobset`, `integration-kubeflow`, `integration-rayjob`, `integration-leaderworkerset`, `integration-appwrapper`, `integration-argo-workflow`, `integration-plain-pod`.
- Operator tooling: `kueuectl`, `visibility-api`, `metrics`, `dashboard`, `webhooks`, `importer`.
- Lifecycle: `feature-gates`, `release-process`, `performance-and-scale`.

**Method**: For each concept, representative issues and PRs were located by grepping title lines in `raw/github/kubernetes-sigs__kueue/*.md` (e.g. foundational KEPs, graduation trackers, and representative bug reports). Pages cite those files inline as Obsidian wiki-links — `[[issue-NNN]]` or `[[pr-NNN]]` — which resolve to the corresponding files under `raw/github/kubernetes-sigs__kueue/`.

**Out of scope**:

- The `raw/kueue/` submodule (Kueue Go source) was not initialized, so code-level detail (file paths, function names in `pkg/`) is not covered.
- The 10,656 raw issue/PR files are not individually summarized; they are cited only where they substantiate a conceptual claim.
