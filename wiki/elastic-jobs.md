# Elastic jobs

**Summary**: Elastic jobs let an already-admitted [[workload]] change its Pod count (scale up or down) without going back through admission from scratch. Implemented via **WorkloadSlices** (KEP-77), the feature splits a Workload's quota into slices so that a scale-down releases quota immediately and a scale-up only needs incremental admission.

**Sources**: `raw/github/kubernetes-sigs__kueue/` (cited inline; this update: pr-16125.md, pr-16601.md, pr-16613.md, pr-16371.md, pr-16400.md, pr-16514.md, pr-16521.md, pr-16743.md, pr-16780.md, pr-16473.md, pr-16740.md, pr-16776.md, pr-13996.md, pr-12964.md, pr-12965.md, pr-12963.md, pr-14283.md, pr-15106.md, issue-16443.md, issue-16623.md; this update: pr-17119.md, pr-17359.md, pr-16771.md, pr-16189.md, pr-17224.md, issue-15323.md, pr-17107.md, pr-17146.md; this update (2026-10-28): pr-16662.md, pr-17561.md, pr-17580.md, issue-16657.md, pr-17643.md, pr-17765.md, pr-17772.md, pr-16754.md, pr-17816.md, pr-17874.md, pr-17591.md, pr-17161.md, pr-17682.md, pr-17688.md, issue-14230.md, pr-17690.md, pr-17692.md, pr-17700.md, pr-17460.md), `raw/kueue/pkg/workloadslicing/`, `raw/kueue/pkg/scheduler/scheduler.go`, `raw/kueue/pkg/scheduler/flavorassigner/flavorassigner.go`, `raw/kueue/pkg/controller/jobframework/reconciler.go`, `raw/kueue/pkg/controller/jobframework/interface.go`, `raw/kueue/pkg/controller/jobs/job/job_controller.go`, `raw/kueue/pkg/workload/workload.go`, `raw/kueue/CHANGELOG/CHANGELOG-0.20.md`, `raw/kueue/CHANGELOG/CHANGELOG-0.19.md`., pr-18397.md, issue-18396.md, issue-17948.md, pr-18064.md, pr-18568.md, pr-18569.md, pr-18613.md

**Last updated**: 2026-12-07

---

## Why this is hard

A vanilla Kueue [[admission]] is binary: a Workload is either Admitted (quota reserved for its full size) or not. If a user wants to scale the underlying job — e.g. a RayCluster auto-scaling up, a Deployment scaling replicas — there's no good path: evicting and re-admitting a whole training job to change its replica count is too disruptive.

WorkloadSlices (feature gate `ElasticJobsViaWorkloadSlices`) handle resizing without re-admission from scratch. A scale-down updates the admitted slice's counts in place and releases the freed quota. A scale-up creates a replacement slice for the full new size, which is admitted in its place; the old slice is finished only after that admission succeeds (source: raw/kueue/pkg/workloadslicing/manager.go).

**Enablement is keyed off an annotation, not a label.** A managed Job opts into workload slicing via the `kueue.x-k8s.io/elastic-job` annotation (`workloadslicing.EnabledAnnotationKey`), and that annotation is **immutable** on an existing managed Job — the webhook (`validatedUpdateForEnabledWorkloadSlice` in `pkg/controller/jobframework/validation.go`) rejects adding/removing it with `apivalidation.FieldImmutableErrorMsg`. [[pr-11342]] fixed the validation to report the error against the correct field path `metadata.annotations[kueue.x-k8s.io/elastic-job]` (it previously pointed at `metadata.labels[...]`).

## Opt-in per integration

Elastic behavior is opt-in per Workload / integration. The initial implementation tracks a couple of integrations:

- **RayCluster** — add/remove worker replicas dynamically ([[issue-10170]] — RayCluster with elastic jobs via workload-slices support should support scheduling pending workload after freeing capacity on scale-down).
- **batch/v1 Job with parallelism changes** — scale parallelism while running ([[issue-6161]] — flaky integration test for elastic Job scale-down/up).

KEP-77 adoption was tracked under [[issue-5528]] (Initial implementation of KEP-77: Elastic Jobs via WorkloadSlices).

## Scheduling gates as the vehicle

For Pod-level integrations (plain Pods, RayCluster's dynamic Pods), Kueue uses Pod scheduling gates rather than `.spec.suspend`. Gates can be removed per-Pod, so new Pods appearing during a scale-up can be independently gated and admitted.

Bugs have clustered around gate removal edge cases:

- "Kueue sometimes does not inject scheduling gates for elastic jobs" ([[issue-10167]]).
- "Kueue does not remove the scheduling gate from Ray's redis-cleanup jobs" ([[issue-8443]]).
- "Kueue will say a workload is admitted if its scheduling gates are removed" — externally removing the gate confuses the accounting ([[issue-9482]]).
- Kubernetes 1.30 behavior change broke gate removal temporarily ([[issue-2029]]).

## WorkloadSlice replacement correctness (v0.18)

Scale-up replaces the old admitted slice with a new, larger one. Two ordering/sorting bugs here caused **quota leaks**, both fixed in v0.18:

- **Admit-first, finish-old-after** ([[pr-11195]], fixes #9015). The scheduler previously finished the old slice *before* the new slice's admission was confirmed. Admission is asynchronous, so if it then failed, the old slice was already `Finished` while the new one was not admitted — the job kept running unsuspended with no admitted slice holding quota. `replaceOldWorkloadSlice` now runs **inside `admit`'s success path** (after `PatchAdmissionStatus`). See [[scheduler-internals]]. (Later the single-use `replaceOldWorkloadSlice` wrapper was inlined: the success path calls `s.replaceWorkloadSlice(ctx, cq, newWl, oldSlice.DeepCopy())` directly, only when `ElasticJobsViaWorkloadSlices` is on. Ordering is unchanged, and a cleanup failure is only logged and never rolls back the admission; source: pr-16521.md, backports pr-16541, pr-16542.) Residual window: if the *finish* of the old slice fails after the new one is admitted, both slices sit admitted in the cache until the job reconciler's `EnsureWorkloadSlices` finishes the old one on the next reconcile — this is conservative **over-counting** (sum, not max), which can cause brief excessive preemptions but never over-commits.

- **Sort comparator antisymmetry** ([[pr-11198]], fixes [[issue-11166]]). The `slices.SortFunc` comparator inside `FindNotFinishedWorkloads` had a one-sided tiebreaker on the `WorkloadSliceReplacementFor` annotation: when two slices had **equal `CreationTimestamp`** and neither replaced the other, `cmp(a,b)==1` *and* `cmp(b,a)==1`, violating the strict-weak-ordering contract `slices.SortFunc` requires. The undefined ordering made `EnsureWorkloadSlices` swap old/new and **finish the wrong slice**, leaking quota. The fix adds the symmetric reverse check and returns `0` for the neutral case. Repro: a `v1→v2→v3` chain where `v2` is finished but `v1` is not, so `FindNotFinishedWorkloads` returns `[v1, v3]` and `v3` points to `v2` (not `v1`).

- **Duplicate replacement slices under rapid scaling** ([[pr-11327]], surfaced during beta stress testing). Rapidly scaling an elastic Job could leave duplicate replacement slices admitted indefinitely, leaking/reserving quota. The old two-active-slice `case 2` handling in `pkg/workloadslicing/workloadslicing.go` was replaced by a generic `normalizeActiveSlices()` that enforces the invariant: **exactly one** non-evicted admitted Workload (the latest), **at most one** non-evicted pending replacement directly replacing it, the newest non-evicted Workload kept when none is admitted, and **evicted Workloads always Finished** — reason `WorkloadFinishedReasonOutOfSync`, message "The workload slice is out of sync with its parent job" — so their quota is released. Note: "latest-admitted" (LA) selection deliberately *excludes* evicted workloads to preserve the preemption flow, and the slice DAG is **not necessarily linear** (forked replacements are possible).

## Interaction with TAS

Elastic + [[topology-aware-scheduling]] is genuinely complex: a scale-up needs to add replicas to the same topology domain. "Job controller with TAS and ElasticJobsViaWorkloadSlices should scale up an elastic job with TAS unconstrained topology" ([[issue-9341]]) captures the bridge work.

## Interaction with gang scheduling

Elastic is almost the opposite of [[gang-scheduling]]'s all-or-nothing: one says "partial is fine, add/remove on the fly," the other says "evict if any Pod isn't ready." Integrations must pick one; enabling both on the same CQ is nonsensical for training jobs but reasonable for services-on-Kueue patterns.

## Documentation gap

Elastic Jobs documentation has lagged the implementation ([[issue-6349]] — Document the feature of Elastic Jobs / Workloads).

## `PodSet.minCount` may be zero

The OpenAPI `Minimum` for `PodSet.minCount` was 1 while `PodSet.count` already allowed 0, so the combination `count=0, minCount=0` — needed for partial scale-up of elastic workload slices — was rejected. [[pr-14720]] (fixes [[issue-14719]]) lowers the minimum to **0** in both `v1beta1` and `v1beta2`; the CEL rule `minCount <= count` is unchanged, as is all scheduler and controller behaviour. CRDs and Helm charts were regenerated.

## The ungater counts admitted pods, not PodSet pods

The elastic-job ungater used to ungate `podSet.count` Pods. [[pr-14835]] makes it read the count from **`status.admission.podSetAssignments[].count`** instead, so it never ungates more Pods than the admission actually granted. This matters once partial scale-up exists, where `admission.count` can be lower than `podSet.count`; it also fixes accounting after a scale-down. Workloads with no admission data, or with an unset count, fall back safely. Scale-down coverage was added in [[pr-14897]] / [[pr-14899]] / [[pr-14900]] ([[issue-14896]]).

## Partial scale-up (Alpha, RayCluster only so far)

[[pr-14909]] (part of #12100) adds the Alpha, off-by-default gate **`ElasticJobsViaWorkloadSlicesWithPartialReplicaScaleUp`** plus two annotation constants:

- `kueue.x-k8s.io/elastic-job` — marks a Job as elastic (existing).
- `kueue.x-k8s.io/elastic-job-scale-up-strategy` — `atomic` (default) or `partial`.

When the gate is on, the annotation is `partial`, and the RayCluster worker group sets `minReplicas`, `BuildPodSets` sets the worker PodSet's `MinCount` to the effective minimum worker count. With the gate off there is no behaviour change.

End-to-end coverage for partial scale-up was added on main and release-0.20 with a real KubeRay operator: `test/e2e/.../extended/kuberay_partial_scaleup_test.go` checks that a RayCluster, RayJob and RayService scale-up above free quota is admitted partially and finished opportunistically once quota frees up (source: pr-16189.md, pr-17224.md, fixes issue-15323.md; tests only). Per the issue thread, partial scale-up for `batch/v1` Jobs is a Beta goal of the KEP, not part of the Alpha.

> **Superseded detail.** The `minReplicas` requirement above no longer holds: since [[#Partial scale-up: the baseline/target model]] (pr-16209), `BuildPodSets` bootstraps a worker group's `MinCount` to its own `Replicas` whenever the partial annotation is set, and `MinReplicas` is not consulted at all (source: pr-16209.md). Since pr-16884 (backports pr-17366/0.20, pr-17367/0.19; shipped in v0.20.3 / v0.19.10 per the CHANGELOGs) that "own count" is `effectiveWorkerCount`, i.e. `Replicas` clamped to `[minReplicas, maxReplicas]`, not the raw `Replicas`; see [[integration-rayjob]] (source: pr-16884.md).

## MultiKueue rejects an autoscaling elastic RayCluster

An elastic RayCluster (`ElasticJobsViaWorkloadSlices`) dispatched through [[multikueue]] with `enableInTreeAutoscaling` set is now **rejected at admission** ([[pr-14061]], original #13244). Previously it was accepted and then deleted immediately after admission, because the autoscaler sidecar was accounted for inconsistently between the manager and the worker cluster.

## TAS interaction: the leader keeps its placement

Resizing an elastic Workload with a leader/workers PodSet group no longer recomputes the leader's `TopologyAssignment` — see [[topology-aware-scheduling#Elastic workloads: the leader's assignment is preserved]] ([[pr-14064]], [[pr-14076]]). This now also covers workers scaling up **from zero**, which used to re-place the running leader (source: pr-16776.md, issue-16775.md). It also fixes a scheduler panic when workers scale to the leader's count, because roles are inferred by count (source: pr-16740.md). Both shipped in v0.19.8 / v0.20.1.

Formerly open gap: a fully reclaimed elastic Workload could switch [[resource-flavor]] when re-admitted at count zero ([[issue-14792]]). Fixed, see [[#Zero-count PodSets and flavor selection]].

## Partial scale-up: the baseline/target model

Applies to multi-PodSet elastic jobs (RayCluster worker groups, RayJob) with the Alpha `ElasticJobsViaWorkloadSlicesWithPartialReplicaScaleUp` gate and the `partial` scale-up strategy. The replacement slice's `spec.podSets[i]` carries `count` = **target** (what the job now asks for) and `minCount` = **baseline** (the count the job last ran at), so each PodSet's admissible range is `[baseline, target]`.

- **Progress is required once per Workload, not once per PodSet.** Originally the controller set `minCount = granted + 1` on every growing PodSet, forcing every group to grow in the same admission. That blocked scale-up when one group had no room, sent spare capacity to the wrong group, and could stop an evicted job from being re-admitted at its old size. `minCount` is now the granted count itself, and `PodSetReducer.Reduce` takes a `mustGrow` flag that rejects the all-at-baseline assignment. The check runs **after** the give-back phase (with independently constrained flavors the ordered shrink often only fits once everything is at baseline) and applies **only while the replaced slice still holds quota**, so classic `PartialAdmission` (user-authored `minCount`) is unaffected (source: pr-15776.md).
- **`mustGrow` only when the predecessor is actually admitted.** The old code used `mustGrow := replaceableWorkloadSlice != nil`. If the predecessor held reserved quota but was still waiting on an AdmissionCheck (no replicas running), growth beyond `minCount` was demanded even when quota could not fit it, stalling the scale-up. Now the replacement may first be admitted at `minCount`; the larger target stays in `count` for later scale-up (source: pr-15855.md). `PodSetReducer` was later simplified: the `R` type parameter and the `refine` field were removed, and `giveBack` itself reports whether counts grew above the admitted baseline (source: pr-15887.md).
- **`minCount` is copied forward, never ratcheted.** `prepareWorkloadSliceForScaleUp` copies the predecessor's *recorded* `minCount` verbatim, so it traces back to the chain's origin. Before, each step recomputed it from the predecessor's live grant, so a later quota shrink below the most recent grant (even to a level the job had already run at) left the probe pending. The scheduler's `effectiveReducerPodSets` swaps the live granted count in as the reducer baseline for the single `mustGrow` check, without mutating the persisted `MinCount` (source: pr-16209.md).
- **PodSets are matched by name, not position.** Reordering worker groups used to swap minima between groups (RayCluster `analytics`/`serving` example) and adding a PodSet could panic or break the scale-up-probe naming chain. A matched PodSet inherits the predecessor's `minCount`; a new PodSet keeps its initialised `minCount` (source: pr-16216.md, pr-16242.md). A helper `PreviousAdmittedPodSetCounts` in `pkg/workloadslicing` extracts the previous counts (source: pr-16206.md).
- **`minCount` is capped at the PodSet's own `count`.** If one group shrinks while another grows in the same update, the copied-forward `minCount` could exceed `count`, giving the reducer a negative shrink budget and leaving the scale-up pending (source: pr-16289.md).
- **Eviction mid scale-up needs no special code.** An evicted slice whose probe sibling is still pending: `normalizeActiveSlices` finishes only the evicted slice and keeps the probe as an ordinary pending replacement. Once the predecessor is gone, `mustGrow` no longer applies and the probe can be admitted at its own `minCount` floor. Known gap (covered by an integration spec): if ClusterQueue quota shrinks below what the job held before eviction, the probe stays pending until quota is restored to at least that floor (source: pr-15417.md, issue-15399.md).

## Evicted slices drain before quota is released

An elastic Job with a pending scale-up slice used to lose its reservation when preempted while its Pods still ran, so a higher-priority Job could be admitted before the victim stopped (with TAS on or off). The evicted slice is now returned to the Job reconciler while it still holds quota, unless an **admitted, non-evicted** replacement has taken over; the normal eviction path then suspends the Job and waits for it to become inactive before clearing the reservation. A replacement that only has quota reserved (waiting on admission checks) does not count as having taken over (source: pr-15661.md; backported to release-0.19 in pr-15667.md/pr-15700.md).

## Zero-count PodSets and flavor selection

With `count = 0` every request is scaled to zero, so every flavor "fits" and the first flavor in the ClusterQueue wins by position. Its `nodeLabels` are then stamped into the Job's pod template at unsuspend, and elastic Jobs never re-suspend, so a later scale-up can never be admitted elsewhere. This happens when an elastic Job is created at `parallelism: 0` as well as after a full drain. The fix probes each flavor against **one pod** of the PodSet (potential capacity, not currently available quota; the probe never enters the request map, so accounted usage stays zero) and skips flavors that cannot hold a single pod. If no flavor passes, assignment falls back to the old behaviour with a warning event, so workloads with only zero-count PodSets are still admitted. It does not repair an already-stuck Job because the damage is in the pod template (source: pr-15444.md; fixes issue-14792.md; backports pr-16078.md, pr-16079.md). A related TAS fix covers mixed groups containing zero-count PodSets (source: pr-16174.md).

## Pod tracking and TAS across slices

- The tracker controller follows only the **active** WorkloadSlice; before, pod tracking could follow a finished or deleted origin slice (source: pr-15531.md).
- With TAS, Pod annotations keep pointing at the **origin** slice. The topology ungater now resolves the latest active slice before reading its admission and records ungating expectations under the stable origin name; previously grown Pods stayed gated or reconcile reported `pending ungate operations` (source: pr-15578.md, backport pr-15693.md/pr-15706.md).
- Growing an elastic TAS Workload (e.g. 2 to 4 one-CPU Pods on a 4-CPU node) was classified as needing preemption because the snapshot already charged the old slice and elastic placement counted it again. The replaced slice's TAS usage is temporarily removed during placement, then the snapshot is restored (source: pr-15579.md, backports pr-15586.md/pr-15634.md).

## MultiKueue and elastic slices

- An evicted, quota-less scale-up slice was always treated as "scale-up in progress", so reconciliation returned before deleting its remote Workload and job. Evicted slices are now excluded from that shortcut so the normal no-quota-reservation path removes the remote objects (source: pr-15871.md; backports pr-16178.md, pr-16179.md).
- For an autoscaling **RayJob** on a worker cluster, the live replica counts sit in the child RayCluster that KubeRay creates. MultiKueue now queues the manager Workload directly from child RayCluster events instead of waiting for KubeRay to mirror the change into `RayJob.status`. KubeRay copies the origin/prebuilt-workload markers onto the child; after the remote job is repointed to a replacement slice the child's marker is stale (names the finished origin), so the handler resolves it through the slice chain (index from pr-14703) and queues the **currently admitted** slice (source: pr-16315.md; issue-13243.md). See [[multikueue]].

## Replacement accounting within one scheduling cycle

Main #16125 (fixes [[issue-16118]], [[issue-16119]]; backports pr-16601.md/0.20 and pr-16613.md/0.19; shipped v0.20.1 / v0.19.8). Before it, resizing an elastic job could let the scheduler admit *other* Workloads beyond a Cohort's quota in the same cycle. With `ElasticJobsViaWorkloadSlicesWithTAS`, the replaced slice's topology usage also deferred other Workloads to the next cycle. Now, within the cycle, the old slice's usage is **released exactly once** (`Snapshot.ReleaseWorkloadUsage`; since pr-17460 the cycle-local `released` set lives on the `ClusterQueueSnapshot`, not on `Snapshot`; source: raw/kueue/pkg/cache/scheduler/clusterqueue_snapshot.go) and the replacement is booked in full. Fair-sharing ranking still uses only the incremental request. The released slice stays in its ClusterQueue for replacement and fork detection. Simulated remove/add calls skip its usage, and a preemptor that selects it gains no capacity and keeps looking for other victims. With the TAS gate off, quota moves to the replacement but the old topology usage stays counted, because those Pods are still running (source: pr-16125.md, raw/kueue/pkg/cache/scheduler/snapshot.go). Details: [[topology-aware-scheduling#Elastic (workload-slice) TAS fixes]].

Follow-up for TAS preemption (source: pr-17460.md; backports pr-17792/0.20, pr-17797/0.19, pending the next patch releases): `Assignment.FindTopologyAssignments` now removes the predecessor slice's TAS usage exactly once, guarded by a same-UID check. Details on [[topology-aware-scheduling]].

## Partial scale-up: a shrinking PodSet's minimum is capped at its new target

The baseline/target model above swaps the predecessor's **live grant** in as the reducer's `MinCount` (`effectiveReducerPodSets` in `pkg/scheduler/scheduler.go`). Example: a RayCluster slice was admitted with 1 head, 4 `workers-a` and 2 `workers-b` (quota 7). In one update `workers-a` shrinks to 1 and `workers-b` grows to 6 (target 8). The replacement capped `workers-a.minCount` at 1 correctly, but scheduling overwrote it with the old grant of 4. The minimum then exceeded the target, the reducer got a negative shrink budget, and the replacement stayed pending although a 7-Pod allocation (1 + 1 + 5) fits. Now `MinCount = min(old grant, new Count)`, matched by PodSet name. This only applies when `mustGrow` is set, i.e. the predecessor is **admitted** (source: pr-16371.md, scheduler.go). It shipped in v0.20.1 via backport #16892. It is not needed on 0.19, which lacks partial replica scale-up (source: CHANGELOG-0.20.md, pr-16371.md).

## Quota freed by a shrinking PodSet is visible to PodSets checked before it

Source: pr-16662.md (fixes issue-16657.md); backports pr-17561 (0.20) and pr-17580 (0.19). Shipped in **v0.20.3** (#17561) and **v0.19.10** (#17580) (source: CHANGELOG-0.20.md, CHANGELOG-0.19.md). This needs only `ElasticJobsViaWorkloadSlices`; it is not specific to partial scale-up.

For a replacement slice, `FlavorAssigner.AssignFlavors` (`pkg/scheduler/flavorassigner/flavorassigner.go`) checks PodSet groups one at a time in `spec.podSets` order. The quota usage it checks against holds only replacement **deltas** (new request minus old request). A shrinking PodSet's negative delta was recorded by `Assignment.append` only after that PodSet had been visited. So when a growing PodSet came first, it was checked before the freed quota was credited.

Example (issue-16657.md): a ClusterQueue with `pods: 7` and an elastic RayCluster with head 1, then `workers-b: 2`, then `workers-a: 4`. Changing to `workers-b: 5`, `workers-a: 1` keeps the total at 7, but the replacement stayed pending with `couldn't assign flavors to pod set workers-b: insufficient unused quota for pods in flavor default, 3 more needed`. With the worker groups listed in the other order it was admitted. For a RayCluster, PodSet order is the worker-group order in the user's spec. This shape is typical of the Ray autoscaler on a full ClusterQueue: a scale-up waits for quota, then an idle group is scaled down to make room.

Fix (source: flavorassigner.go):

- `groupShrinkingQuotaDeltas(podSets)` compares each PodSet with the replaced slice's `TotalRequests` (matched by PodSet name) and sums `new - old` per `(old flavor, resource)`. It keeps only **negative** sums. It returns nil when the gate is off or there is no replaced slice. With `ElasticJobsViaWorkloadSlicesFlavorChangeFromZero` on, PodSets whose replaced count was 0 are skipped.
- Before the group loop, every group's shrinking deltas are summed into `unvisitedShrinkingUsage`. When a group is visited, its own delta is subtracted from that sum, because `findFlavorForPodSets` and `Assignment.append` already account for it directly. `findFlavorForPodSets`, including the zero-count probe fallback, then receives a **clone** of `assignment.Usage.Quota.Assigned` with the remaining pre-credit added.
- The pre-credit is speculative and never stored as assignment usage. The order of `groupedRequests.InOrder`, `Assignment.PodSets` and `FlavorScanState.TriedFlavors` is unchanged, so callers that index by PodSet order are unaffected.

The release-0.19 backport adapts the usage field and aligns `groupShrinkingQuotaDeltas` with that branch's `Assignment.findOldPodSetRequest` (source: pr-17580.md).

## Flavor change for a PodSet that had zero Pods (`ElasticJobsViaWorkloadSlicesFlavorChangeFromZero`, Alpha)

A replacement slice must keep each PodSet's ResourceFlavor, so that a PodSet is never split across flavors. Kueue also gives a `count: 0` PodSet a flavor (see *Zero-count PodSets and flavor selection*). Together these pin an autoscaling workload to the flavor picked while the PodSet was empty. Example: a RayCluster worker group with `minReplicas: 0` in a ClusterQueue with `[reserved, flex]` flavors. Every scale-up was rejected on `flex` with `could not assign flex flavor since the original workload is assigned: reserved`, even with `reserved` out of quota, and the Workload stayed Pending. With the gate on, the flavor-consistency check in `flavorassigner.go` is skipped for a PodSet whose replaced slice has `Count == 0`. No Pods run on the old flavor, and the old requests are zero, so the usage delta stays correct. PodSets with running Pods keep the old behaviour. With `ElasticJobsViaWorkloadSlicesWithTAS`, `getPreviousTopologyAssignment` returns no domains for a zero-count PodSet, so TAS starts fresh on the new flavor. The gate is Alpha/off in v0.20 and depends on `ElasticJobsViaWorkloadSlices`. The maintainer suggested it could become the default after integration tests are added (source: pr-16400.md, kube_features.go; shipped v0.20.0).

Fixed by pr-16466 (backports pr-17107/0.20 and pr-17146/0.19, both merged; **correction (2026-10-21)**: earlier text said pr-17107 was still open): with the one-pod probe, an admission **retry** could make a zero-count PodSet resume the flavor scan *after* the suitable flavor it had chosen. It then fell back to a flavor with no capacity, and the later 0 to 1 scale-up stayed pending (issue-16443.md). The CHANGELOG lists the fix ("Kueue now selects a suitable flavor across retries") under v0.20.2 (#17107) / v0.19.9 (#17146) in the CHANGELOG at kueue@3bbb8cce4, releases cut after this snapshot (source: issue-16443.md, pr-16466.md, pr-17107.md, pr-17146.md, CHANGELOG-0.20.md, CHANGELOG-0.19.md). See [[scheduler-internals]] for the flavor-assigner side.

## ProvisioningRequest-backed elastic Pods get every admission-check annotation

With `ElasticJobsViaWorkloadSlicesForProvisioningRequests`, the elastic ungater stamps annotations on each gated Pod before removing the `kueue.x-k8s.io/elastic-job` scheduling gate. It used to stamp only `autoscaling.x-k8s.io/consume-provisioning-request` and relied on `autoscaling.x-k8s.io/provisioning-class-name` arriving through the job template. Pods created **before** the template was stamped, such as those of the first ProvisioningRequest-backed slice in a chain (e.g. a 0 to 1 GPU scale-up after a head-only slice), got the consume annotation without the class. GKE's provisioning-request mutator treats such a Pod as `queued-provisioning.gke.io`. It injects the immutable node selector `autoscaling.gke.io/provisioning-request=<id>` plus the `cloud.google.com/gke-queued` toleration. For `best-effort-atomic-scale-up.autoscaling.x-k8s.io` no node ever carries that label, and the cluster autoscaler ignores consume-annotated Pods for ordinary scale-up (`IgnoredInScaleUp`), so the Pod is Unschedulable forever. `admissionUpdateForPodSet` (`pkg/controller/elasticjobs/elastic_job_ungater.go`) now copies **every** annotation, and every node-selector entry, from the admission checks' `PodSetUpdates` for that PodSet. Conflicting values across updates are an error. `podAdmissionCompatible` still treats only the consume annotation as the Pod's immutable request identity; a stale class annotation from the template is overwritten (source: pr-16514.md, elastic_job_ungater.go; backport pr-16543, shipped v0.20.1). See [[provisioning-request]].

## A replaced slice keeps ProvisioningRequests whose booking is still live

Source: pr-17119.md; backport pr-17359/0.20, shipped in **v0.20.3** (#17359; source: CHANGELOG-0.20.md); not in the v0.19.10 CHANGELOG; gate `ElasticJobsViaWorkloadSlicesForProvisioningRequests` (Alpha, off, v0.20; depends on `ElasticJobsViaWorkloadSlices`).

Pods ungated by a slice stay bound to that slice's ProvisioningRequest through `autoscaling.x-k8s.io/consume-provisioning-request` (see the previous section). When a further scale-up replaced the slice, the provisioning controller deleted its requests at once, while the nodes they had triggered were still booting. The cluster autoscaler ignores Pods bound to a request that no longer exists (`MissingProvisioningRequest` / `IgnoredInScaleUp`), so those Pods stayed `Pending` until the job was deleted or the annotations removed. This was seen on GKE with KubeRay elastic RayClusters, where the Ray autoscaler stepping a GPU group one replica at a time replaced the slice every 20 to 70 s, and Pods waited 14 to 31 minutes per episode.

Now `determineProvisioningRequestsToKeep` (`pkg/controller/admissionchecks/provisioning/controller.go`) keeps, for a Workload finished as `WorkloadSliceReplaced`, the requests with a **live booking**: `Provisioned` and not `Failed`, `BookingExpired` or `CapacityRevoked` (`hasLiveBooking`). All other requests are deleted as before. The controller already owns ProvisioningRequests, so the status update that ends the booking (for example `BookingExpired` / `CapacityBookingConsumed` once the Pod lands) triggers the reconcile that deletes the request. Requests are kept only when all three hold:

- the slice is replaced (`workloadslicing.IsReplaced`);
- the replaced slice was **Admitted**. It keeps `Admitted=True` after `Finished/WorkloadSliceReplaced`, and the guard relies on that;
- `workloadslicing.IsEnabledForProvisioningRequests(wl)` (the gate).

The reason is that the next slice's request is sized as an increment over the last **admitted** slice. Keeping the booking of a slice replaced before admission (for example while another check was pending), or with the gate off (requests are not incremental), would book the same capacity twice. Other `Finished` reasons and eviction are unchanged. Detaching Pods from a request that ends after admission (stock-out, `BookingExpired`) is not part of this fix. See [[provisioning-request]].

## TAS ungating after a scale-down keeps rank order

With `ElasticJobsViaWorkloadSlicesWithTAS`, Pods above the new count of a scaled-down elastic Workload have no domain in the truncated assignment. The topology ungater used to drop rank-based ordering for the whole PodSet then, and could ungate those Pods into lower ranks' domains. It now lends free domain capacity in ascending rank order (source: pr-16771.md; backports pr-17339/0.20, pr-17341/0.19; shipped in v0.20.3 / v0.19.10 per the CHANGELOGs). Details: [[topology-aware-scheduling#Rank-based ungating (topology ungater)]].

## PodsReady while a scale-up slice is pending

With `waitForPodsReady`, a scale-up could get the **admitted** slice evicted with `PodsReadyTimeout` while the replacement slice waited for quota. The eviction suspended the job, e.g. deleting the head of a RayCluster a user was working on. Three fixes work together. All were merged on main and backported to release-0.20 and release-0.19 after v0.20.3 / v0.19.10 were prepared, so they are pending the next patch releases (source: CHANGELOG-0.20.md, CHANGELOG-0.19.md). Details: [[wait-for-pods-ready#Elastic jobs: PodsReady stays on the admitted slice]].

- **Which slice gets the condition** (source: pr-17643.md; backports pr-17765/0.20, pr-17772/0.19). During a scale-up the job reconciler's selected Workload is the pending replacement slice, and it wrote `PodsReady` there. The admitted slice, where the workload controller runs the timeout, kept a stale `PodsReady=False`. Now `podsReadyWorkload` (`pkg/controller/jobframework/reconciler.go`) redirects the condition to `workloadslicing.FindLatestAdmittedWorkload(ctx, c, wl, true)` (ConcurrentAdmission variants excluded) when slicing is enabled for the job and the selected Workload is not admitted. If no admitted slice exists, the condition stays on the selected Workload. The timeout still applies during a scale-up: if the Pods never become ready, the admitted slice is evicted as before. An earlier revision skipped the timeout while a replacement was pending; review reverted it because that removed PodsReady protection during scale-up.
- **Readiness counts only admitted capacity** (contract, `GenericJob.PodsReady` doc in `pkg/controller/jobframework/interface.go`). An elastic job's `PodsReady` must consider only the Pods admitted by the latest admitted slice and ignore the Pods of a pending scale-up, such as scheduling-gated ones. Otherwise the admitted slice still gets `PodsReady=False` and can be evicted.
- **batch/v1 Job** (source: pr-16754.md; backports pr-17816/0.20, pr-17874/0.19). `PodsReady` became `PodsReady(ctx, c, options ...PodsReadyOption)`. The reconciler passes `WithWorkload(wl)` with the slice chosen above, and `PodsReadyWorkload(options...)` reads it back. `Job.PodsReady` lowers its target from `podsCount()` (`min(parallelism, completions)`) to the granted `main` PodSet count (`workload.ExtractGrantedPodSetCounts`) when slicing is enabled and the passed Workload is admitted. The Job is ready when `succeeded + ready + len(uncountedTerminatedPods.succeeded) >= target`. Other integrations accept the option and ignore it.
- **RayCluster**: `PodsReady` checks only the head behind `RayClusterHeadPodReady` (source: pr-17591.md); see [[integration-rayjob#RayCluster PodsReady uses the head Pod (`RayClusterHeadPodReady`)]].

## Replacement slices get their own scheduling-equivalence class

Source: pr-17161.md (fixes issue-14230.md); backports pr-17682 (0.20) and pr-17688 (0.19), merged after v0.20.3 / v0.19.10 were prepared, so pending the next patch.

With `SchedulingEquivalenceHashing` (Beta, on since v0.18), a `NoFit` or `PreemptionNoCandidates` result for one Workload moves every Workload with the same hash to inadmissible. A replacement slice needs only the quota beyond what its replaced slice holds, but the hashed shape contained only the total requests. Example from the PR: two replacements each request 8 CPU and 2 CPU are free. `new-1` replaces a slice holding 6 CPU, so it needs 2 and fits. `new-2` replaces a slice holding 2 CPU, so it needs 6 and does not fit. They shared a hash, so `new-2`'s failure could defer `new-1`.

`computeSchedulingHash` (`pkg/workload/workload.go`) now adds `shape["replacementFor"]`, set to the value of `kueue.x-k8s.io/workload-slice-replacement-for`, when `ElasticJobsViaWorkloadSlices` is on. The replaced slice's key is unique per job, so each replacement gets its own class. The constant `WorkloadSliceReplacementForAnnotation` moved to `pkg/constants` to avoid an import cycle.

**The PR description is out of date.** It (and the 0.19 backport's copy of it) says replacements return `SchedulingHashUnknown`. That revision was reverted before merge. `SchedulingHashUnknown` is also the "cannot compare" value for `FlavorScanState.MatchesSchedulingShape`, so with `FlavorFungibilityPreserveScanProgress` a second rescale made while the first replacement is pending would reuse the first replacement's flavor-scan progress. The merged code uses the `replacementFor` shape key (source: pr-17161.md, raw/kueue/pkg/workload/workload.go). See [[scheduler-internals]].

## Slice-maintenance code structure and metric

- `workloadslicing.Manager` (`pkg/workloadslicing/manager.go`) holds the shared dependencies: client, clock, recorder, custom labels, role tracker. It is initialised once as `JobReconciler.workloadSlices`, and `EnsureWorkloadSlices` is now its method. The selection, update, eviction and normalisation behaviour is unchanged (source: pr-16780.md; prerequisite for the open pr-16778).
- `kueue_replaced_workload_slices_total` was defined and documented but never registered, so it never appeared on `/metrics`. It is now registered (source: pr-16743.md, fixes issue-16623.md; backports pr-16763/0.20, pr-16856/0.19; shipped v0.20.1 / v0.19.8). The scale-up still emits the `WorkloadSliceReplaced` event on the old slice ("Replaced to accommodate a workload ... due to workload slice aggregation"; source: issue-16623.md). See [[metrics]].
- MultiKueue workers: the scheduler admits the replacement and then finishes the old slice. If that finish failed (e.g. update conflict), the ordinary job reconciler recovered, but the **prebuilt-workload path** used on MultiKueue workers did not, so the old slice kept quota on the worker. `FinishReplacedWorkloadSlices` now runs during prebuilt job reconciliation. It finishes a slice when some replacement points to it via `replacement-for` and that replacement holds quota and is neither evicted nor finished (source: pr-16473.md; backport pr-16772, shipped v0.20.1).
- One lookup for a slice chain: the private `listMatchingWorkloadSlices(ctx, c, namespace, sliceName, keep)` in `pkg/workloadslicing/workloadslicing.go` lists the chain through the slice-name index (`WorkloadSliceNameKey`) and filters it with a predicate (`slicesutil.Pick`). `FindLatestAdmittedWorkloadForSlice` keeps admitted, non-evicted slices, excludes finished ones unless `WithFinishedWorkloads()` is passed, and optionally excludes ConcurrentAdmission variants. `FinishReplacedWorkloadSlices` keeps the slices that are not finished. No behaviour change, release note NONE. The 0.19 backport keeps that branch's `excludeVariants bool` API and has a single caller, because `FinishReplacedWorkloadSlices` does not exist there (source: pr-17690.md, pr-17700.md; 0.20 backport pr-17692).
- RayCluster webhook message: an autoscaling RayCluster that is not elastic is rejected with `a kueue-managed job can use autoscaling only as an elastic job: enable the ElasticJobsViaWorkloadSlices feature gate and set the "kueue.x-k8s.io/elastic-job": "true" annotation`. The text is built from `workloadslicing.EnabledAnnotationKey`/`Value` (source: pr-13996.md, reworded by #16071; raycluster/common.go).

## Older fixes backported in this batch

| Fix (main PR) | Release note | Shipped |
|---|---|---|
| #12931 | Same-second slice misordering: with 3+ slices created in the same second, a correctly admitted slice could be finished | v0.18.3, v0.17.7 (pr-12964, pr-12965) |
| #12766 (0.17 pick titled as #12959) | Scaling a Job below its accumulated succeeded count could wedge the Workload reconciler and leak quota | v0.17.7 (pr-12963) |
| #14261 | Worker Pods could stay `SchedulingGated` for up to ~90 s after a rollover when the ungater requeued an already-finished slice | v0.18.5 (pr-14283) |
| #14703 | Elastic RayService Pods stuck gated on `kueue.x-k8s.io/elastic-job` after the origin slice was deleted (Pods and Workload with different owners) | v0.18.7 (pr-15106) |

(Versions from CHANGELOG-0.17/0.18.md.)

## Known open gaps

~~`SchedulingEquivalenceHashing` does not yet handle slice-replacement state ([[issue-14230]])~~. **Update (2026-10-28)**: fixed by pr-17161, and issue-14230 is closed; see *Replacement slices get their own scheduling-equivalence class* (source: pr-17161.md, issue-14230.md).

**Update (2026-10-21)**: three gaps listed here earlier are fixed. Cohort over-commit on slice replacement ([[issue-16118]]) and a replaced slice staying in the TAS snapshot ([[issue-16119]]) are fixed by #16125; see *Replacement accounting within one scheduling cycle*. The panic when an elastic TAS group scales workers 0 to 1 ([[issue-16239]]) is fixed by pr-16740 (source: pr-16125.md, pr-16740.md).

## The cache charges one slice per chain during replacement (pr-18397)

During scale-up the scheduler cache used to charge the ClusterQueue for both the replacement slice and the slice it replaces, from the moment the replacement is assumed until the replaced slice's `Finished` update arrives, so usage could exceed what the job runs, even exceed quota, and the scheduler admitted and preempted against inflated usage (issue-18396). Now each chain is charged once (source: pr-18397.md):

- A chain is identified by namespace, controller and the `kueue.x-k8s.io/workload-slice-name` annotation (every slice carries it); a `workloadSliceTracker` in the cache keeps the slices. A slice covered by another slice of its chain is not charged.
- The larger of two slices covers the smaller one; at equal usage the newer covers the older (ordered by creation time). Equal usage in the same second, or slices that each charge more of some resource, all stay charged: a tie can over-charge but never under-charge.
- A replacement can shrink while it waits for quota (e.g. Spark driver lowers its executor target); the larger slice keeps covering it until it finishes, so a failed admission of the smaller one cannot leave the ClusterQueue over quota.
- TAS slices keep the old accounting (a newer slice may be placed on other nodes than the older slice's running Pods).
- The job UID label is not used for identity because `ConstructWorkload` omits it when the UID is not a valid label value. Slices without controller or slice name (as in `TestSchedule`) keep the old accounting. Gate `ElasticJobsViaWorkloadSlices` off charges both.

## Replacement Pod stuck behind a Terminating Pod

Issue-17948 (closed 2026-11-02): an elastic Job's replacement Pod stayed gated while the evicted Pod was stuck `Terminating` on an unreachable node. The first fix PR (pr-18099) was closed without merging, and the ungater follow-up for stuck-deleting Pods (pr-18530) was still open at this snapshot, so the final behaviour is unverified (source: issue-17948.md, pr-18099.md).

## Elastic SparkApplication and partial scale-up

Partial scale-up now also exists for SparkApplication, with `minCount = spec.dynamicAllocation.minExecutors` (superseded by pr-19250: `minCount` is now the initial executor count, so the first slice is all-or-nothing); see [[integration-spark#Elastic SparkApplication (main, not in a release as of v0.20)]] (source: pr-18064.md). Elastic RayCluster, RayJob, RayService and SparkApplication reject required/preferred topology at creation when `ElasticJobsViaWorkloadSlicesWithTAS` is on (source: pr-18568.md, pr-18569.md, pr-18613.md).

## Partial scale-up: a pending scale-up slice follows scale-down below `minCount` (pr-19249, fixes issue-19247)

With the `partial` strategy a pending scale-up slice (the probe after a partial admission, or a slice not admitted yet) copies `minCount` from the admitted slice. When the job scaled down below that value, `EnsureWorkloadSlices` applied the new count to the pending slice and the API server rejected the update (`minCount should be less or equal to count`); the job reconcile then failed on every retry, the admitted slice kept its quota and was not finished when the job completed. `CanReduceMinCountOnScaleDown` (`pkg/workload/podsetscounts.go`) is now also true for a scale-up slice that is **not admitted yet** — a Workload carrying `kueue.x-k8s.io/workload-slice-replacement-for`, with or without a quota reservation (a slice can hold a reservation while waiting for admission checks) — and `ApplyPodSetCounts` caps its `minCount` at the new count. The Workload webhook, the other caller, calls it only when the old Workload has a reservation, and now allows the same reduction for a reserved-but-unadmitted scale-up slice.

- The **initial** Workload keeps its `minCount` until admitted, so its first admission stays all-or-nothing (lowering it would let a 4 → 1 → 5 sequence admit partially, a KEP-12100 non-goal).
- A lowered `minCount` on a pending slice does not permit a smaller admission while the replaced slice is admitted: the scheduler still requires the replacement to grow past the replaced slice's grant.
- For RayCluster this is the path the KubeRay autoscaler takes when it lowers `replicas` on an idle cluster (source: pr-19249.md).

A scheduler panic when an elastic group's leader scales up from zero while the workers keep or reduce their count is fixed in [[topology-aware-scheduling#Elastic PodSet group: leader scaling up from zero no longer panics (pr-20392)]] (source: pr-20392.md).

## Related pages

- [[workload]] — gets sliced when elastic.
- [[admission]] — per-slice.
- [[integration-rayjob]] — primary elastic consumer.
- [[gang-scheduling]] — the anti-pattern.
- [[topology-aware-scheduling]] — elastic TAS placement and slice accounting.
- [[provisioning-request]] — ProvisioningRequest-backed elastic slices.
- [[multikueue]] — elastic slices on worker clusters.
- [[metrics]] — `kueue_replaced_workload_slices_total`.
- [[wait-for-pods-ready]] — which slice carries `PodsReady` during a scale-up.
- [[scheduler-internals]] — scheduling-equivalence hash and flavor assignment.
