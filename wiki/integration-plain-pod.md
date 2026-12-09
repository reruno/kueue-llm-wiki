---
type: Integration
title: "Integration: plain Pods and PodGroups"
description: "The plain-Pod integration lets Kueue govern Pods that aren't owned by a supported higher-level controller. Kueue attaches a scheduling gate at Pod admission-webhook time, creates a Workload, and removes the gate once the Workload is admitted. Groups of related Pods can be treated as a gang using the `kueue.x-k8s.io/pod-group-name` label — a \"PodGroup.\""
tags: [integrations]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-13014
    resource: https://github.com/kubernetes-sigs/kueue/pull/13014
  - id: pr-19266
    resource: https://github.com/kubernetes-sigs/kueue/pull/19266
  - id: pr-20076
    resource: https://github.com/kubernetes-sigs/kueue/pull/20076
  - id: pr-20077
    resource: https://github.com/kubernetes-sigs/kueue/pull/20077
  - id: pr-13945
    resource: https://github.com/kubernetes-sigs/kueue/pull/13945
  - id: pr-17123
    resource: https://github.com/kubernetes-sigs/kueue/pull/17123
  - id: pr-17124
    resource: https://github.com/kubernetes-sigs/kueue/pull/17124
  - id: pr-16358
    resource: https://github.com/kubernetes-sigs/kueue/pull/16358
  - id: pr-16365
    resource: https://github.com/kubernetes-sigs/kueue/pull/16365
  - id: pr-16385
    resource: https://github.com/kubernetes-sigs/kueue/pull/16385
  - id: pr-17077
    resource: https://github.com/kubernetes-sigs/kueue/pull/17077
  - id: pr-17087
    resource: https://github.com/kubernetes-sigs/kueue/pull/17087
  - id: issue-16517
    resource: https://github.com/kubernetes-sigs/kueue/issues/16517
  - id: pr-17053
    resource: https://github.com/kubernetes-sigs/kueue/pull/17053
  - id: pr-17173
    resource: https://github.com/kubernetes-sigs/kueue/pull/17173
  - id: pr-17204
    resource: https://github.com/kubernetes-sigs/kueue/pull/17204
  - id: issue-16901
    resource: https://github.com/kubernetes-sigs/kueue/issues/16901
  - id: pr-17454
    resource: https://github.com/kubernetes-sigs/kueue/pull/17454
  - id: pr-17501
    resource: https://github.com/kubernetes-sigs/kueue/pull/17501
  - id: pr-17505
    resource: https://github.com/kubernetes-sigs/kueue/pull/17505
  - id: pr-16044
    resource: https://github.com/kubernetes-sigs/kueue/pull/16044
  - id: pkg-controller-jobframework-reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/reconciler.go
  - id: pkg-controller-jobs-pod-pod_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/pod/pod_controller.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: pr-17420
    resource: https://github.com/kubernetes-sigs/kueue/pull/17420
  - id: pr-17738
    resource: https://github.com/kubernetes-sigs/kueue/pull/17738
  - id: pkg-controller-jobs-pod-pod_multikueue_adapter.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/pod/pod_multikueue_adapter.go
  - id: pr-18266
    resource: https://github.com/kubernetes-sigs/kueue/pull/18266
  - id: pr-16156
    resource: https://github.com/kubernetes-sigs/kueue/pull/16156
  - id: pr-18195
    resource: https://github.com/kubernetes-sigs/kueue/pull/18195
  - id: issue-18154
    resource: https://github.com/kubernetes-sigs/kueue/issues/18154
  - id: pkg-controller-jobs-pod
    resource: https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/pod
  - id: CHANGELOG-CHANGELOG-0.18.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.18.md
  - id: pr-15154
    resource: https://github.com/kubernetes-sigs/kueue/pull/15154
  - id: pr-15628
    resource: https://github.com/kubernetes-sigs/kueue/pull/15628
  - id: pr-15734
    resource: https://github.com/kubernetes-sigs/kueue/pull/15734
  - id: pr-15641
    resource: https://github.com/kubernetes-sigs/kueue/pull/15641
  - id: pr-16033
    resource: https://github.com/kubernetes-sigs/kueue/pull/16033
  - id: pr-14578
    resource: https://github.com/kubernetes-sigs/kueue/pull/14578
  - id: pr-16047
    resource: https://github.com/kubernetes-sigs/kueue/pull/16047
  - id: issue-14255
    resource: https://github.com/kubernetes-sigs/kueue/issues/14255
generated: { by: kueue-llm-wiki/agent, at: "2026-12-01T00:00:00Z" }
---

# Integration: plain Pods and PodGroups

## Scheduling gates, not suspend

Plain Pods don't have `.spec.suspend`. Instead, the integration's mutating webhook stamps a scheduling gate onto each Pod at creation time. The Pod is visible to `kube-scheduler` but remains Pending because the gate blocks scheduling. On Workload admission, Kueue removes the gate and `kube-scheduler` proceeds.

This is the same mechanism [elastic-jobs](elastic-jobs.md) use; bug classes overlap.

## Lifecycle hazards

The gate-based model has sharper edges than suspend-based integrations:

- **Finalizer leaks.** "Failure to remove finalizer for pod / podgroup workload type" ([issue #6919](https://github.com/kubernetes-sigs/kueue/issues/6919)) — Pods stuck undeletable.
- **Stuck terminating.** "Plain Pod remains in Terminating state after deleting" ([issue #1339](https://github.com/kubernetes-sigs/kueue/issues/1339)).
- **Inability to delete before completion.** "Plain Pods cannot delete before completion" ([issue #6149](https://github.com/kubernetes-sigs/kueue/issues/6149)).
- **Admission-check interactions.** "Plain Pod gets deleted once admitted via ProvisioningRequest (DWS)" ([issue #2213](https://github.com/kubernetes-sigs/kueue/issues/2213)) — DWS's reservation model conflicted with the Pod's lifecycle.
- **Externally-removed gates.** "Kueue will say a workload is admitted if its scheduling gates are removed" ([issue #9482](https://github.com/kubernetes-sigs/kueue/issues/9482)) — a third party stripping gates confuses the accounting.
- **WaitForPodsReady.** "Unexplained behavior with plain pods + waitForPodsReady" ([issue #1648](https://github.com/kubernetes-sigs/kueue/issues/1648)) — gang semantics over plain Pods differ from Jobs.

## PodGroups

A PodGroup is a set of Pods sharing `kueue.x-k8s.io/pod-group-name: <name>`. Kueue treats the group as a single Workload — all Pods in the group must be co-admitted and co-evicted. This is how gang scheduling works for plain-Pod workloads.

## Known-owner plain Pods

Some workflows (including custom controllers) create plain Pods with owner references to their own CRDs. "Add Support for Plain Pods with Known OwnerReferences" ([issue #4106](https://github.com/kubernetes-sigs/kueue/issues/4106)) covers the case where Kueue should treat those Pods as a PodGroup but respect the owner's lifecycle.

**No opt-out exists at the snapshot.** The Pod integration skips any Pod whose owner chain contains an object of another enabled Kueue integration, for example TrainJob → JobSet → Job → Pod. [issue #16517](https://github.com/kubernetes-sigs/kueue/issues/16517) asked for an explicit opt-in such as `kueue.x-k8s.io/manage-as-standalone-pod: "true"`. The use case was a MultiKueue setup where plain Pods are the cross-cluster boundary and the worker cluster has no TrainJob/KubeRay CRDs. The issue was closed without an implementation, and no such annotation exists in the code[^issue-16517][^pkg-controller-jobs-pod].

## MultiKueue

"Support MultiKueue for Plain Pod Integration" ([issue #2341](https://github.com/kubernetes-sigs/kueue/issues/2341)) and PodGroup-specific MultiKueue ([issue #4719](https://github.com/kubernetes-sigs/kueue/issues/4719) — Support PodGroups for MultiKueue, including e2e testing & docs) extended the mechanism cross-cluster, but with caveats because mirroring gated Pods cross-cluster is non-trivial.

How the single-Pod adapter works[^pkg-controller-jobs-pod-pod_multikueue_adapter.go]:

- `SyncJob` creates the remote Pod from the local metadata and spec, with the prebuilt-workload and origin metadata (`SetMultiKueueMeta`). Once the remote Pod exists, it patches the local Pod status to the remote one. While the local Pod is gated and the remote Pod is not yet `PodScheduled=True`, the local `PodScheduled=False/SchedulingGated` condition is kept, so the manager's cluster-autoscaler does not see an `Unschedulable` Pod and scale up for it. Pod groups go through `syncPodGroup` instead.

**The copied status is reset after a requeue ([PR #17420](https://github.com/kubernetes-sigs/kueue/pull/17420)).** When the Workload was evicted on the worker and requeued, the worker Pod was deleted, but the gated manager Pod kept the copied status (phase `Running`, Pod IP, container statuses) until the next dispatch. The adapter now implements `MultiKueueLocalStatusResetter`. `ResetLocalStatus` does nothing if the Pod is missing, belongs to a pod group, is not gated, is terminated, is being deleted, or carries no remote status. `hasRemoteStatus` is true if the phase is not `Pending`, `PodScheduled` is not `False/SchedulingGated`, or any of `podIP`, `hostIP`, `startTime`, container statuses or init-container statuses is set. Otherwise it replaces the status with phase `Pending`, the existing `QOSClass` and one `PodScheduled=False/SchedulingGated` condition, reusing the existing one so its `lastTransitionTime` is preserved. Pod groups are excluded on purpose: a gated group with a copied `Running` phase still counts as active, so its evicted Workload keeps the quota reservation and the reset path is never reached. When the reconciler calls it is described in [multikueue: Manager-side status reset after a requeue (`MultiKueueLocalStatusResetter`)](multikueue.md#manager-side-status-reset-after-a-requeue-multikueuelocalstatusresetter). Releases: `main` (merged 2026-10-26) and release-0.20 ([PR #17738](https://github.com/kubernetes-sigs/kueue/pull/17738)). There is no release-0.19 backport in the raw data, and it is not in v0.20.3[^pr-17420][^pr-17738].

## When to disable

Enabling the plain-Pod integration mutates every Pod in the cluster that matches certain namespaces. "Allow usage of plain Pod owned by integrations that are disabled" ([issue #2481](https://github.com/kubernetes-sigs/kueue/issues/2481)) is the control for letting specific owner kinds through without Kueue gating.

## PodGroup Workload adoption is guarded by `is-group-workload`

**This was an exploitable quota-bypass.** [PR #13960](https://github.com/kubernetes-sigs/kueue/pull/13960) (re-landing #13014 plus the gap it missed; cherry-picks [PR #14617](https://github.com/kubernetes-sigs/kueue/pull/14617), [PR #14630](https://github.com/kubernetes-sigs/kueue/pull/14630)) closes it.

**The bug.** A Pod carrying `kueue.x-k8s.io/pod-group-name: <victim-workload-name>` could make Kueue finish an *unrelated* Workload:

1. `(*Pod).Load` returns `shouldFinalize = !p.isFound`, which is true whenever a reconcile of `{Name: <groupName>, Namespace: "group/<ns>"}` finds **zero** Pods with that group name. `key` is left as `{groupName, ns}`.
2. `JobReconciler.ReconcileGenericJob` calls `r.finalize` **before** the namespace-selector check, before `FindAncestorJobManagedByKueue`, before the queue-name check, and before `ensureOneWorkload`. `(*Pod).Skip` does not help — its first branch requires `p.isFound`.
3. `finalizeWorkloads` → `getWorkloads` → `ListChildWorkloads`, which resolved the Workload **by name alone**.
4. `FinalizeOrphanedWorkload` then marks the victim's Workload `Finished` with reason `OwnerNotFound` and strips the `kueue.x-k8s.io/resource-in-use` finalizer.

It never *deletes* the victim — the damage is Finish + de-finalize. The victim's quota is released from the cache while its real Pods keep running, and the victim's own Job reconciler then sees `IsFinished`, emits `FinishedWorkload`, and drops the Job finalizer, so the Job runs completely untracked. `controllerutil.HasControllerReference(wl)` makes it *worse* for a real victim: a Workload owned by a `batch/Job` has a controller reference, so `canFinish` is true and it gets Finished; a genuine pod-group Workload only has non-controller owner references and merely loses its finalizer.

**Reachability.** A *managed* attacker Pod cannot get there (it carries `podconstants.PodFinalizer`, so deleting it leaves it `Terminating`, `p.isFound` stays true, and the group wedges on `errNotPodGroupWorkload`). The reachable variants are Pods that never received the finalizer:

- a Pod with **no queue name**, with `manageJobsWithoutQueueName=false` and no default LocalQueue — the webhook adds no gate, no finalizer and no managed label, yet the Pod still carries the group-name label and `podEventHandler.Delete` enqueues `{groupName, "group/<ns>"}` unconditionally. **Creating and deleting one throwaway Pod is enough** — no queue, no quota reservation, no admission required;
- Pods with `SuspendedByParentAnnotation` (`suspendByParent` gates the Pod but deliberately skips `AddFinalizer`);
- namespace/pod-selector-excluded Pods, and Pods created while the webhook was down.

**The fix (as first landed; the marker exemption was later removed, see the follow-up below).** `ListChildWorkloads` refuses a Workload that **lacks the `kueue.x-k8s.io/is-group-workload` marker *and* carries a controller reference**. `NewGroupWorkload` always stamps the marker, and a pod group only ever adds *non-controller* owner references, so a controller reference means the Workload belongs to someone else.

Two design points worth remembering:

- It returns an **empty list**, not an error and not an event. `ListChildWorkloads` has exactly one caller chain (`getWorkloads` → `finalizeWorkloads`), so no caller can be driven into creating a duplicate Workload; an error would propagate through `finalize` and requeue the doomed request forever while short-circuiting `finalizeJob`; and an event is impossible because `p.pod` is the zero Pod when no Pods exist. The user-visible `WorkloadNameConflict` warning still fires on the `FindMatchingWorkloads` path, where a real Pod exists.
- The predicate needs **both** conditions. Checking only the marker would regress user-supplied **prebuilt pod-group Workloads**: the prebuilt branch bypasses `FindMatchingWorkloads`, and `isOrphanedWorkload` returns false while owner refs exist, so `finalizeWorkloads` is the only thing that removes their `resource-in-use` finalizer — they would leak it forever.

See [security-code-patterns](security-code-patterns.md): a client-supplied string used as a cross-object primary key is the pattern.

**Follow-up: the marker no longer exempts a foreign controller owner (pr-19266, fixes issue-15463).** The `is-group-workload` annotation can be set by whoever creates a Workload, so it is not proof of ownership. A same-named Workload carrying the annotation *and* a controller reference to another object still had its `resource-in-use` finalizer removed (and its quota released) when an emptied pod group of that name was finalized. `Pod.ListChildWorkloads` now drops the annotation exemption: **any controller-referenced Workload is treated as not owned by the pod group**, because a pod group only adds non-controller owner references (`EnsureWorkloadOwnedByAllMembers`), prebuilt Workloads included. `ComposableJob.ListChildWorkloads` is now documented as returning only Workloads the job owns, so an empty result does not mean no Workload with that name exists. Unchanged: `FindMatchingWorkloads` still adopts any Workload with the annotation, controller reference or not; `FinalizeTerminatingPodGroups` reads the Workload by name in `Load` and so still keeps the group from being finalized. Gate: `PodIntegrationValidateGroupOwner` (Beta, default on); with it off, the foreign Workload is finalized as before. Backported to release-0.21 (pr-20076) and release-0.20 (pr-20077)[^pr-19266][^pr-20076][^pr-20077].

### How the fix got there: merge, revert, re-land

The fix landed twice on `main`. Knowing why the first attempt was reverted explains why the shipped predicate has two conditions.

1. **[PR #13014](https://github.com/kubernetes-sigs/kueue/pull/13014)** (merged 2026-08-05) guarded only the **adoption** path. Inside `FindMatchingWorkloads`, a Workload found by group name without the `is-group-workload` marker was refused. Kueue emitted a `WorkloadNameConflict` Warning, returned an unretryable error, and kept the foreign Workload out of the to-delete set. The gate was described as `RefuseForeignPodGroupWorkloadAdoption` and merged as `PodIntegrationValidateGroupOwner`[^pr-13014][^pr-13945].
2. **[PR #13945](https://github.com/kubernetes-sigs/kueue/pull/13945)** reverted it two days later. The **finalization** path still resolved by name alone: `(*Pod).ListChildWorkloads` → `JobReconciler.getWorkloads` → `finalizeWorkloads` → `workload.FinalizeOrphanedWorkload`. That path could still strip the finalizer from a victim Workload and finish it. The release-0.18 cherry-pick (#13882) was closed. The gate had never been released, so removing it withdrew nothing[^pr-13945].
3. **[PR #13960](https://github.com/kubernetes-sigs/kueue/pull/13960)** re-landed a fix that covers both paths (described above). At the snapshot, `PodIntegrationValidateGroupOwner` is **Beta and on by default**, with its versioned spec at 0.18[^pkg-features-kube_features.go]. It shipped in **v0.20.0, v0.19.2 and v0.18.6**[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md][^CHANGELOG-CHANGELOG-0.18.md].

A second attack, forging the role hash, was split out of #13014 into #13382. See [integration-plain-pod: Role-hash forgery: requests are verified before ungating](integration-plain-pod.md#role-hash-forgery-requests-are-verified-before-ungating).

## Finalizer removal on eviction (serving pod groups)

`Stop()` used to call `Finalize()` unconditionally only for `StopReasonWorkloadDeleted`. For every other stop reason — a `waitForPodsReady.recoveryTimeout` eviction, a `spec.active` toggle, scheduler preemption — removal of the `kueue.x-k8s.io/managed` finalizer was left to a later `FindMatchingWorkloads` pass, which had two independent gaps for **serving** groups ([issue #13830](https://github.com/kubernetes-sigs/kueue/issues/13830), fixed by [PR #14632](https://github.com/kubernetes-sigs/kueue/pull/14632); cherry-picks [PR #14793](https://github.com/kubernetes-sigs/kueue/pull/14793), [PR #14795](https://github.com/kubernetes-sigs/kueue/pull/14795)):

- `isPodRunnableOrSucceeded` counted a Pod as still "active" as long as it kept its `NodeName`, even after it had actually terminated and was stuck mid-deletion. A correctly-gated **replacement** Pod for the same role could then be picked as "excess" and deleted instead of the stuck one, driving the owning controller (e.g. a Deployment) into a create/delete thrash loop.
- `finalizeablePodsCount` only cleared an inactive Pod's finalizer once a replacement already existed for its role. For a StatefulSet-owned Pod the API server refuses to create a replacement with the same ordinal name while the old object still exists in etcd — and it exists precisely because of the finalizer only this formula could remove. **Circular deadlock**, previously resolvable only by manually stripping the finalizer.

`Stop()` now removes the finalizer as soon as an evicted Pod has actually terminated. Both changes are gated on `isServing()`: **batch (non-serving) groups keep the old behaviour on purpose**, because a Pod that finishes mid-eviction must stay listed so the group can still be declared finished (`Pods succeeded: N/N`) once every member has concluded.

## `role-hash` determines the PodSet name

`getRoleHash` returns the `kueue.x-k8s.io/role-hash` annotation verbatim when the client already set it, and that value becomes the PodSet name. Two consequences:

- It fed the scheduling-equivalence hash, so a client stamping a unique role hash per Workload got one equivalence class per Workload — fixed by excluding the PodSet name from the hash (see [scheduler-internals: Scheduling-equivalence hash: what it does and does not include](scheduler-internals.md#scheduling-equivalence-hash-what-it-does-and-does-not-include), [PR #14784](https://github.com/kubernetes-sigs/kueue/pull/14784)).
- Because the client controls it, it used to control **PodSet order** as well, which changed flavor assignment and the representative mode ([issue #14802](https://github.com/kubernetes-sigs/kueue/issues/14802)). **Correction (2026-10-21)**: this page listed issue-14802 as open. It was fixed by #14809, described in the next section[^pr-16358][^CHANGELOG-CHANGELOG-0.20.md].
- It is the PodSet a Pod is **charged against**. Kueue now checks a Pod against that PodSet before ungating it. See the role-hash forgery section below.

## PodSet order comes from scheduling shape, not role-hash (`PodGroupSchedulingShapeOrdering`)

#14809 (fixes [issue #14802](https://github.com/kubernetes-sigs/kueue/issues/14802)) sorts a pod group's PodSets by a hash derived from their scheduling shape instead of by the client-supplied role-hash name. The sort key at the snapshot is: shape hash, then PodSet `count`, then PodSet name[^pkg-controller-jobs-pod-pod_controller.go]. The count tie-breaker has its own unit coverage (pr-16385, backport pr-16975). When a Workload already has a PodSet order (`referenceOrder`), reconciliation keeps that order, so existing Workloads are not reshuffled.

- Gate `PodGroupSchedulingShapeOrdering`: **Beta, on by default in v0.20.0**. The backports are **Alpha and off by default**: v0.19.7 ([PR #16358](https://github.com/kubernetes-sigs/kueue/pull/16358)) and v0.18.11 ([PR #16365](https://github.com/kubernetes-sigs/kueue/pull/16365))[^pr-16358][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md][^CHANGELOG-CHANGELOG-0.18.md].
- Effect: flavor assignment for a pod group is deterministic whatever role-hash values clients choose.

## Role-hash forgery: requests are verified before ungating

**This was the second pod-group quota bypass.** `getRoleHash` trusts a client-supplied `kueue.x-k8s.io/role-hash`. A tenant could copy a cheap role's hash onto an oversized Pod and run it under that role's reservation, within the role's count. #13382 (merged 2026-10-12) closes this[^pr-17124][^pkg-controller-jobs-pod-pod_controller.go].

**Design: check once, where quota starts being used.** The annotation is treated as a PodSet *name*, not a credential. The webhook does not rewrite it, and the Workload is built exactly as before. The check runs only in `Pod.Run()`, the single place where the `kueue.x-k8s.io/admission` gate is removed (through `prepare()`). Replacement Pods that join an admitted group also pass through `startJob` → `Run`, so they are checked too.

- `validatePodsBeforeUngating` takes each **still-gated** Pod and looks up the PodSet its role hash names. It compares the Pod's requests with that PodSet's **effective** spec, the same view quota is charged against. The effective spec comes from `workload.ResolveAdjustmentInputs` + `workload.EffectivePodSpecs`, which apply LimitRange defaults, default requests from limits, and add RuntimeClass overhead. The comparison covers **requests only** (`resources.NewRequestsFromPodSpec`). Full template equivalence was rejected because drift in image, env or tolerations would block ungating without affecting quota.
- A Pod that exceeds its PodSet stays **gated** and gets a Warning event `PodExceedsRoleRequests` ("Pod %q requests more %s than podset %q reserves"). The rest of the group is ungated as usual. This is not an error: the Workload stays admitted and running peers are left alone, so a Pod that anyone can create in the namespace cannot fail someone else's group. The cost: the group cannot become `PodsReady` until the oversized Pod is replaced by one that fits. With [wait-for-pods-ready](wait-for-pods-ready.md), the Workload is evicted and requeued, up to the requeue limit.
- A role hash that names no PodSet returns the permanent `podset.ErrInvalidPodsetInfo`. This check moved into the pre-pass; its behaviour did not change.
- Adjustment inputs are resolved only when the gate is on **and** the group has a gated Pod.
- Not covered: Pods that never carried Kueue's gate, for example Pods in an excluded namespace, Pods whose gate another plugin stripped, or Pods created while the webhook was down.
- Gate **`PodIntegrationVerifyRoleRequests`**: **Beta, on by default** on `main`, versioned 0.21. The backports to release-0.20 ([PR #17123](https://github.com/kubernetes-sigs/kueue/pull/17123)) and release-0.19 ([PR #17124](https://github.com/kubernetes-sigs/kueue/pull/17124)) ship it **Alpha and off by default**. The 0.19 backport uses `workload.AdjustResources` on a copy, because `EffectivePodSpecs` does not exist on that branch. The backports shipped in **v0.20.2** (#17123) and **v0.19.9** (#17124), with the gate Alpha and off[^pr-17123][^pr-17124][^pkg-features-kube_features.go][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md].
- **Action required** (release note): if a trusted controller sets `role-hash` itself, for example to a stable per-group value so replacement Pods keep matching immutable PodSet names, check that its Pods never request more than the PodSet built from the group's first Pod of that role. Larger Pods now stay gated[^pr-17124].

Validation of owner-reference UIDs in `FindAncestorJobManagedByKueue`, raised in the same review, was moved to a separate PR (#13802) and is not part of this check.

## All-terminating groups are finalized, not re-adopted

Production incident: a pod stuck `Terminating` (kubelet-stuck teardown) whose Workload the platform had deleted regained a Workload on the next controller restart. The rebuild used the admission-mutated spec (TAS `kubernetes.io/hostname` pin), was permanently `NoFit`, and as an inadmissible head consumed ~78% of scheduling cycles of its ClusterQueue for ~16 h.

`Pod.Load` now treats a group whose **every member is terminating**, once **no (child) Workload remains**, like a terminating job: it returns `ShouldFinalize`, so the framework removes the pods' remaining Kueue finalizers instead of creating a Workload. Design points[^pr-15154]:

- The gate keys on "no Workload remains", not on pod finalizers: finalizer removal tied to Workload deletion (`Stop` with `StopReasonWorkloadDeleted`) only runs while the Workload is observable mid-deletion.
- While a child Workload exists nothing changes, so eviction/quota-release bookkeeping is still observed. With `PodIntegrationValidateGroupOwner`, a same-named foreign-owned Workload is not mistaken for "no Workload".
- It runs before pod-set composition, so it also covers fast-admission groups; the `ErrWorkloadCompose` warning event is no longer emitted for all-terminating groups.
- The removal of the reconcile-request key rewrite (`key.Name = p.pod.Name`) is an independent, ungated fix.
- The finalization is behind the gate **`FinalizeTerminatingPodGroups`**: **Beta, on by default since v0.20.0** on `main` and release-0.20; on release-0.19 it is Alpha and off. With the gate off, `Load` returns the legacy result and a Workload is re-created[^pr-15628][^pr-17505][^pkg-features-kube_features.go] (backports [PR #15554](https://github.com/kubernetes-sigs/kueue/pull/15554), [PR #15555](https://github.com/kubernetes-sigs/kueue/pull/15555), [PR #15665](https://github.com/kubernetes-sigs/kueue/pull/15665), [PR #15666](https://github.com/kubernetes-sigs/kueue/pull/15666)). **Correction (2026-10-21)**: this page called the gate Alpha and off by default. That is true only for release-0.19. Open question: whether finalization should also require the `pod-group-total-count` to be met.

### Mixed groups: terminating Pods do not shape a new Workload

#15154 acted only when **every** group Pod was terminating. A mixed group had the same problem. Say a group's Workload is deleted and replacement Pods arrive while the old Pods are still in their grace period. A Pod that is being deleted but is still bound to a node counts as runnable, so it could be picked as the PodSet template. Its spec carries the earlier admission (`nodeName`, flavor node labels, TAS hostname `nodeSelector`), so the new Workload fit only that node. A multi-node gang was never admitted and blocked the head of its ClusterQueue. If the old Pod still had Kueue's finalizer, the excess-Pod trim also kept it and deleted the gated replacement as `ExcessPodDeleted`[^pr-17454].

[PR #17454](https://github.com/kubernetes-sigs/kueue/pull/17454) extends `FinalizeTerminatingPodGroups` to this case[^pr-17454][^pkg-controller-jobs-pod-pod_controller.go]:

- When Kueue builds a **new** group Workload (`ConstructComposableWorkload`), `dropTerminatingPods` removes the Pods that have a non-zero `deletionTimestamp` and are still bound to a node. Kueue strips their finalizer. They do not count toward the group size, shape the PodSets, own the Workload, or receive its events. The check is for a set `deletionTimestamp`, not a comparison with now, because the bug happens inside the grace period.
- If fewer live Pods remain than the group's total count, Kueue waits for more replacements.
- `FindMatchingWorkloads` still counts terminating bound Pods, because they still hold node resources.
- An all-terminating group whose old Workload is still being deleted is now finalized, as #15154 intended, instead of getting a new Workload.
- **Not gated:** Kueue used to wait for excess Pods without a Kueue finalizer to disappear before ungating admitted replacements. It no longer waits. That wait could happen with the gate off too.

Releases: `main` and release-0.20 ([PR #17501](https://github.com/kubernetes-sigs/kueue/pull/17501)) have it on by default. On release-0.19 ([PR #17505](https://github.com/kubernetes-sigs/kueue/pull/17505)) the gated part works only if you enable the Alpha gate. All three merged 2026-10-20, after v0.20.2 / v0.19.9, so the next patch releases are the first to include it[^pr-17501][^pr-17505].

## `PodsReady` counts Succeeded pods as ready

The kubelet sets `PodReady=False` once a pod completes, so a pod group reported `PodsReady=False` as soon as any member finished; with `waitForPodsReady.recoveryTimeout` the Workload entered `WaitForRecovery` and was evicted, deleting pods that were still running. A `Succeeded` pod now counts as ready (matching batch/Job, which counts `Status.Succeeded`). Serving pod groups still require all pods to be ready. Behind **`PodIntegrationCountSucceededPodsAsReady`** (Beta, on by default; disable to restore the old behaviour)[^pr-15734] (backports [PR #15910](https://github.com/kubernetes-sigs/kueue/pull/15910), [PR #15912](https://github.com/kubernetes-sigs/kueue/pull/15912)).

## Deployments: `job-uid` label

A Deployment yields one Workload per Pod, each labelled `kueue.x-k8s.io/job-uid` with its own Pod UID, so nothing tied a Deployment's Workloads together and topology spreading had to use `workloadLabelSelectors`. Behind **`DeploymentJobUIDLabel`** (Beta, on by default) the Pod integration resolves the owning Deployment while building the Workload (via `FindAncestorJobManagedByKueue`; the ReplicaSet hop is metadata-only) and labels it with the **Deployment UID**, like StatefulSet and LeaderWorkerSet. Details[^pr-15641] (backports [PR #16004](https://github.com/kubernetes-sigs/kueue/pull/16004), [PR #16005](https://github.com/kubernetes-sigs/kueue/pull/16005)):

- A Pod not managed through a Deployment keeps its own UID; a failed owner read is returned for retry, no fallback.
- Existing Workloads keep the label they were created with (never re-synced).
- Adds a Deployment informer (the integration previously registered a noop reconciler); reads are cache-backed.
- `kueuectl list workload --for deployment/foo` matched nothing before; with the gate it returns that Deployment's Workloads (see [kueuectl](kueuectl.md)).

## Failure recovery: no duplicate conditions

With `FailureRecoveryPolicy` on, retries of forceful termination of a Pod stuck in termination added a duplicate `KueueFailureRecovery` Pod condition and a duplicate `KueueForcefullyDeleted` warning event on every reconcile. The condition is now set once and the event emitted only when the condition changes; deletion is still retried[^pr-16033] (backport [PR #16113](https://github.com/kubernetes-sigs/kueue/pull/16113), [PR #16133](https://github.com/kubernetes-sigs/kueue/pull/16133)).

## Empty PodGroups of StatefulSet / LeaderWorkerSet

When the last member Pod of a StatefulSet/LWS-backed PodGroup is gone, `Pod.Load()` reports an empty composable job (`jobFound=false`) and finalization ran before the normal eviction branch, so a Workload evicted by `PodsReadyTimeout` kept its admission and quota, or was finished as an orphan while the owner was still live. The empty-PodGroup path now reads the owner through the `IntegrationManager` and checks UID and deletion state; for an unfinished Workload with a live, Kueue-managed non-Pod owner it retains the Workload and finalizer and completes eviction via the same admission-clearing helper as the normal inactive-job path (which re-checks eviction and quota-reservation state inside the status patch). Deleted, terminating or UID-mismatched owners still let the Workload be finished[^pr-14578] (backports [PR #16127](https://github.com/kubernetes-sigs/kueue/pull/16127), [PR #16128](https://github.com/kubernetes-sigs/kueue/pull/16128)). Scale-to-zero of a StatefulSet with active Pods releasing quota early ([issue #16043](https://github.com/kubernetes-sigs/kueue/issues/16043)) is now fixed by [PR #16044](https://github.com/kubernetes-sigs/kueue/pull/16044), which reuses this page's Pod activity rule; see [integration-statefulset: Scale-to-zero keeps quota while owned Pods are active](integration-statefulset.md#scale-to-zero-keeps-quota-while-owned-pods-are-active). **Correction (2026-10-21)**: this section listed issue-16043 as open. The deletion-grace double count ([issue #16075](https://github.com/kubernetes-sigs/kueue/issues/16075)) is also fixed; see the next section.

## PodGroup activity at the Pod deletion deadline

`Pod.IsActive()` decides whether a group still holds quota. Only `Running` Pods count. A Running Pod with a `deletionTimestamp` used to stay active until `deletionTimestamp + deletionGracePeriodSeconds`. But for graceful deletion the API server already sets `deletionTimestamp` to the *end* of the grace period, so a Pod stuck Running past its deadline (for example on a lost node) kept the group's quota for one extra grace period (#16076, fixes [issue #16075](https://github.com/kubernetes-sigs/kueue/issues/16075); source: pr-17087.md).

Rules at the snapshot[^pkg-controller-jobs-pod-pod_controller.go]:

- A Running, terminating Pod **with** a recorded `deletionGracePeriodSeconds` is inactive once `now` is after `deletionTimestamp`. At exactly the timestamp it still counts as active.
- A terminating Pod **without** a recorded grace period still counts as active, as before.
- With `FastQuotaReleaseInPodIntegration` (Alpha, off) any terminating Pod is inactive at once.
- For pod groups, the new decision applies at the **next reconcile** after the deadline. No reconcile is scheduled at the deadline itself. The StatefulSet reconciler does schedule one recheck just after the deadline (see [integration-statefulset](integration-statefulset.md)).

Main merged 2026-10-12. Shipped in **v0.20.2** ([PR #17077](https://github.com/kubernetes-sigs/kueue/pull/17077)) and **v0.19.9** ([PR #17087](https://github.com/kubernetes-sigs/kueue/pull/17087))[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]. The check now lives in `PodActivity(pod, now)`, which returns whether the Pod is active and, for a terminating Pod with a recorded grace period, how long until its deadline. `Pod.IsActive()` and the StatefulSet scale-to-zero path both use it (#16044). **Correction (2026-10-21)**: the "Empty PodGroups" section above listed [issue #16075](https://github.com/kubernetes-sigs/kueue/issues/16075) as open.

## Single-Pod Workloads evicted while still gated are requeued

`SkipReassignmentForPodOwnedWorkloads` (**Beta, on by default since v0.19**) changes what happens after a Workload owned by a single Pod (`workload.OwnedBySinglePod`) is evicted by preemption or node failure. `clearAdmissionAfterEviction` sets `Requeued=False` instead of `True`. A Pod that already runs cannot use a new assignment, so the Workload is parked and finishes with its Pod. The owner (for example a ReplicaSet) creates a replacement Pod, which gets a new Workload[^issue-16901][^pkg-features-kube_features.go].

**The bug ([issue #16901](https://github.com/kubernetes-sigs/kueue/issues/16901)).** That reasoning fails while the Pod still has the `kueue.x-k8s.io/admission` scheduling gate. This happens when the Workload is preempted after `QuotaReserved` but before `Admitted`, typically while an AdmissionCheck such as a ProvisioningRequest is still `Pending`. `Pod.Stop()` skips gated Pods (`podSuspended` = terminated or gated), so the Pod is never deleted. The queue manager does not retry a Workload with `Requeued=False`, and nothing sets it back to `True` for these eviction reasons. The Workload and its Pod were stuck forever, and the Deployment stayed at 0 available replicas. The visibility API still listed the Workload as pending. A common trigger: borrow-only ClusterQueues reclaimed with `reclaimWithinCohort: Any`, combined with a TAS + ProvisioningRequest setup, where the "reserved but gated" window lasts as long as node provisioning[^issue-16901].

**The fix ([PR #17053](https://github.com/kubernetes-sigs/kueue/pull/17053)).** The parking branch now also requires `!job.IsSuspended()`. For the Pod integration, suspended means the Pod still has the admission gate, which is the same test `Stop()` uses. So[^pkg-controller-jobframework-reconciler.go]:

- A gated Pod's Workload is requeued (`Requeued=True`), as it was before the gate existed. The Pod stays in place and is ungated when the Workload is admitted again.
- An evicted Workload whose Pod was already ungated is still parked.
- **Repair on upgrade.** Some Workloads were parked by an earlier version: `Evicted=True`, `Requeued=False` with the same reason as the eviction, quota already released, Pod still gated. Reconcile now sets `Requeued=True` on them, so you do not have to delete Pods by hand. The repair is marked `TODO(#16901)` and will be removed once v0.19 and v0.20 are out of support.
- Only the Pod integration satisfies `OwnedBySinglePod`, so other integrations are not affected.
- Remaining window: `IsSuspended()` reads the Pod from the informer cache. If the eviction reconcile runs before the cache sees the ungate written by `Run()`, the Workload is requeued while its Pod already runs. Pod groups, and single Pods with the gate off, already had this window[^pr-17053].
- Also out of scope: TAS `shouldKeepExistingAssignment` still keeps the topology assignment of a pod-owned Workload on node failure even while the Pod is gated[^pr-17053].

Shipped in **v0.20.2** ([PR #17173](https://github.com/kubernetes-sigs/kueue/pull/17173)) and **v0.19.9** ([PR #17204](https://github.com/kubernetes-sigs/kueue/pull/17204))[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]. See [topology-aware-scheduling](topology-aware-scheduling.md) and [preemption](preemption.md).

## Pod-level requests and quota

`resourcehelpers.PodRequests` let an explicit pod-level request smaller than the aggregate container request replace it, so a directly created Workload could reserve less quota than its containers ask for. A shared `PodRequests` helper (in `pkg/resources`) now keeps effective requests at least the aggregate container requests, then adds Pod overhead; valid specs are unchanged[^pr-16047][^issue-14255]. Open: pod-level CPU defaulting from limits ([issue #15702](https://github.com/kubernetes-sigs/kueue/issues/15702)).

## Webhook-side defaulting of WorkloadPriorityClass

The Pod webhook enforces `managedJobsNamespaceSelector` earlier in admission, so it passes `nil` to `ApplyDefaultWorkloadPriorityClass` (see [workload-priority: Defaulting respects the namespace selector](workload-priority.md#defaulting-respects-the-namespace-selector)).

## Queue-name changes on gated Pods are validated

The Pod webhook does not re-run create validation on update. A gated Pod could therefore switch `kueue.x-k8s.io/queue-name` to a value that is not a valid LocalQueue name, and the reconciler then failed on every retry. A changed, non-empty value is now validated. Shipped in v0.20.2 (#16972) and v0.19.9 (#16973). Details: [job-framework-interface: Queue-name format is validated on update](job-framework-interface.md#queue-name-format-is-validated-on-update)[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md].

## Stale single-pod reconcile requests for pods that joined a group are dropped (pr-18266)

StatefulSet and LeaderWorkerSet Pods are created without `kueue.x-k8s.io/pod-group-name`; the Pod create event queues a single-pod request, and shortly after the parent's reconciler sets the group name, whose update event queues a group request. When the pod controller reached the stale single-pod request, `Load` returned a retryable error (`got a single pod reconcile request for a pod group`), so controller-runtime requeued it with backoff until the Pod was deleted. The error is now unretryable and the stale request is dropped[^pr-18266].

## `DeclareWorkloadFailureOnUnretriablePodGroups` (pr-16156, pr-18195)

A Pod group that ends because a Pod has `kueue.x-k8s.io/retriable-in-group: "false"` and no Pods are running used to be reported by `Pod.Finished()` as `success=true` even if Pods failed, so the Workload finished with reason `Succeeded` and a message like `Pods succeeded: 0/2.`. #16156 reports the group as successful only if all Pods succeeded; otherwise the Workload finishes with reason `Failed`. #18195 put the behaviour behind the `DeclareWorkloadFailureOnUnretriablePodGroups` feature gate, enabled by default on main, so it can be cherry-picked to released branches with the gate downgraded to Alpha (default off); the maintainers decided not to backport the ungated change because users read the Workload status as the job result[^pr-16156][^pr-18195][^issue-18154]. The gate default on released branches is taken from PR text and is unverified.

## Related pages

- [integrations](integrations.md) — integration mechanics.
- [elastic-jobs](elastic-jobs.md) — same scheduling-gate mechanism.
- [gang-scheduling](gang-scheduling.md) — PodGroups are the gang primitive.
- [webhooks](webhooks.md) — the mutating webhook stamps the gate.
- [multikueue](multikueue.md) — MultiKueue with plain Pods.
- [security](security.md) — the pod-group adoption bug is the wiki's worked example of a tenant-reachable quota bypass.
- [integration-statefulset](integration-statefulset.md) — shares the Pod reconciler and the same-name replacement hazard.
- [wait-for-pods-ready](wait-for-pods-ready.md)
- [security-code-patterns](security-code-patterns.md)

[^issue-16517]: [issue #16517](https://github.com/kubernetes-sigs/kueue/issues/16517)
[^pkg-controller-jobs-pod]: [`pkg/controller/jobs/pod`](https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/pod)
[^pkg-controller-jobs-pod-pod_multikueue_adapter.go]: [`pkg/controller/jobs/pod/pod_multikueue_adapter.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/pod/pod_multikueue_adapter.go)
[^pr-17420]: [PR #17420](https://github.com/kubernetes-sigs/kueue/pull/17420)
[^pr-17738]: [PR #17738](https://github.com/kubernetes-sigs/kueue/pull/17738)
[^pr-19266]: [PR #19266](https://github.com/kubernetes-sigs/kueue/pull/19266)
[^pr-20076]: [PR #20076](https://github.com/kubernetes-sigs/kueue/pull/20076)
[^pr-20077]: [PR #20077](https://github.com/kubernetes-sigs/kueue/pull/20077)
[^pr-13014]: [PR #13014](https://github.com/kubernetes-sigs/kueue/pull/13014)
[^pr-13945]: [PR #13945](https://github.com/kubernetes-sigs/kueue/pull/13945)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^CHANGELOG-CHANGELOG-0.18.md]: [`CHANGELOG/CHANGELOG-0.18.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.18.md)
[^pr-16358]: [PR #16358](https://github.com/kubernetes-sigs/kueue/pull/16358)
[^pkg-controller-jobs-pod-pod_controller.go]: [`pkg/controller/jobs/pod/pod_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/pod/pod_controller.go)
[^pr-17124]: [PR #17124](https://github.com/kubernetes-sigs/kueue/pull/17124)
[^pr-17123]: [PR #17123](https://github.com/kubernetes-sigs/kueue/pull/17123)
[^pr-15154]: [PR #15154](https://github.com/kubernetes-sigs/kueue/pull/15154)
[^pr-15628]: [PR #15628](https://github.com/kubernetes-sigs/kueue/pull/15628)
[^pr-17505]: [PR #17505](https://github.com/kubernetes-sigs/kueue/pull/17505)
[^pr-17454]: [PR #17454](https://github.com/kubernetes-sigs/kueue/pull/17454)
[^pr-17501]: [PR #17501](https://github.com/kubernetes-sigs/kueue/pull/17501)
[^pr-15734]: [PR #15734](https://github.com/kubernetes-sigs/kueue/pull/15734)
[^pr-15641]: [PR #15641](https://github.com/kubernetes-sigs/kueue/pull/15641)
[^pr-16033]: [PR #16033](https://github.com/kubernetes-sigs/kueue/pull/16033)
[^pr-14578]: [PR #14578](https://github.com/kubernetes-sigs/kueue/pull/14578)
[^issue-16901]: [issue #16901](https://github.com/kubernetes-sigs/kueue/issues/16901)
[^pkg-controller-jobframework-reconciler.go]: [`pkg/controller/jobframework/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/reconciler.go)
[^pr-17053]: [PR #17053](https://github.com/kubernetes-sigs/kueue/pull/17053)
[^pr-16047]: [PR #16047](https://github.com/kubernetes-sigs/kueue/pull/16047)
[^issue-14255]: [issue #14255](https://github.com/kubernetes-sigs/kueue/issues/14255)
[^pr-18266]: [PR #18266](https://github.com/kubernetes-sigs/kueue/pull/18266)
[^pr-16156]: [PR #16156](https://github.com/kubernetes-sigs/kueue/pull/16156)
[^pr-18195]: [PR #18195](https://github.com/kubernetes-sigs/kueue/pull/18195)
[^issue-18154]: [issue #18154](https://github.com/kubernetes-sigs/kueue/issues/18154)
