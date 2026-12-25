---
type: Integration
title: "Integration: LeaderWorkerSet (LWS)"
description: LeaderWorkerSet is a SIG-Apps API for running groups of Pods where each group has a designated leader and a number of followers. It targets inference serving (disaggregated prefill/decode) and training with tightly-coupled worker groups. Kueue integrates per-group, treating a leader+workers as one gang.
tags: [integrations]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-14405
    resource: https://github.com/kubernetes-sigs/kueue/pull/14405
  - id: pr-16402
    resource: https://github.com/kubernetes-sigs/kueue/pull/16402
  - id: pr-16423
    resource: https://github.com/kubernetes-sigs/kueue/pull/16423
  - id: pr-13316
    resource: https://github.com/kubernetes-sigs/kueue/pull/13316
  - id: pr-16401
    resource: https://github.com/kubernetes-sigs/kueue/pull/16401
  - id: pr-13775
    resource: https://github.com/kubernetes-sigs/kueue/pull/13775
  - id: pr-17255
    resource: https://github.com/kubernetes-sigs/kueue/pull/17255
  - id: pr-17307
    resource: https://github.com/kubernetes-sigs/kueue/pull/17307
  - id: pr-17310
    resource: https://github.com/kubernetes-sigs/kueue/pull/17310
  - id: issue-17251
    resource: https://github.com/kubernetes-sigs/kueue/issues/17251
  - id: pr-16474
    resource: https://github.com/kubernetes-sigs/kueue/pull/16474
  - id: pr-17309
    resource: https://github.com/kubernetes-sigs/kueue/pull/17309
  - id: pr-17313
    resource: https://github.com/kubernetes-sigs/kueue/pull/17313
  - id: issue-16333
    resource: https://github.com/kubernetes-sigs/kueue/issues/16333
  - id: pr-17504
    resource: https://github.com/kubernetes-sigs/kueue/pull/17504
  - id: pr-15142
    resource: https://github.com/kubernetes-sigs/kueue/pull/15142
  - id: pr-15412
    resource: https://github.com/kubernetes-sigs/kueue/pull/15412
  - id: pkg-controller-jobs-leaderworkerset-leaderworkerset_reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobs/leaderworkerset/leaderworkerset_reconciler.go
  - id: pkg-controller-jobs-leaderworkerset-leaderworkerset_webhook.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobs/leaderworkerset/leaderworkerset_webhook.go
  - id: pkg-controller-jobframework-validation.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/validation.go
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/CHANGELOG/CHANGELOG-0.20.md
  - id: pr-16612
    resource: https://github.com/kubernetes-sigs/kueue/pull/16612
  - id: pr-17644
    resource: https://github.com/kubernetes-sigs/kueue/pull/17644
  - id: pr-17647
    resource: https://github.com/kubernetes-sigs/kueue/pull/17647
  - id: pkg-controller-jobs-leaderworkerset-leaderworkerset_multikueue_adapter.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobs/leaderworkerset/leaderworkerset_multikueue_adapter.go
  - id: pkg-controller-admissionchecks-multikueue-workload.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/admissionchecks/multikueue/workload.go
  - id: pr-17903
    resource: https://github.com/kubernetes-sigs/kueue/pull/17903
  - id: pr-18250
    resource: https://github.com/kubernetes-sigs/kueue/pull/18250
  - id: pr-18591
    resource: https://github.com/kubernetes-sigs/kueue/pull/18591
  - id: pr-18783
    resource: https://github.com/kubernetes-sigs/kueue/pull/18783
  - id: pr-18434
    resource: https://github.com/kubernetes-sigs/kueue/pull/18434
  - id: pkg-controller-jobframework-reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/reconciler.go
  - id: pr-14578
    resource: https://github.com/kubernetes-sigs/kueue/pull/14578
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/CHANGELOG/CHANGELOG-0.19.md
  - id: CHANGELOG-CHANGELOG-0.18.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/CHANGELOG/CHANGELOG-0.18.md
  - id: pr-20333
    resource: https://github.com/kubernetes-sigs/kueue/pull/20333
  - id: pr-20510
    resource: https://github.com/kubernetes-sigs/kueue/pull/20510
  - id: pkg-controller-jobs-leaderworkerset-leaderworkerset_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobs/leaderworkerset/leaderworkerset_controller.go
  - id: go.mod
    resource: https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/go.mod
  - id: pkg-workload-create.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/workload/create.go
  - id: pkg-cache-scheduler-cache.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/scheduler/cache.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go
  - id: pr-13904
    resource: https://github.com/kubernetes-sigs/kueue/pull/13904
  - id: issue-15570
    resource: https://github.com/kubernetes-sigs/kueue/issues/15570
  - id: issue-10178
    resource: https://github.com/kubernetes-sigs/kueue/issues/10178
  - id: pkg-util-pod-pod.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/util/pod/pod.go
generated: { by: kueue-llm-wiki/claude, at: "2026-12-25T09:41:37Z" }
x-code-commit: "48134195f871750f3274c47794605e682c3b5000"
---

# Integration: LeaderWorkerSet (LWS)

## Code map

The table lists the code that implements this integration.[^pkg-controller-jobs-leaderworkerset-leaderworkerset_reconciler.go][^pkg-controller-jobs-leaderworkerset-leaderworkerset_webhook.go][^pkg-controller-jobs-leaderworkerset-leaderworkerset_controller.go]

All links are at commit `48134195`.

| Item | Code |
| :--- | :--- |
| Package | `pkg/controller/jobs/leaderworkerset` (framework `leaderworkerset.x-k8s.io/leaderworkerset`) |
| Feature gate | None for the integration. It enables the `pod` integration implicitly ([`leaderworkerset_controller.go:62`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobs/leaderworkerset/leaderworkerset_controller.go#L62)). |
| Job type | No `GenericJob`. A custom reconciler ([`Reconcile`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobs/leaderworkerset/leaderworkerset_reconciler.go#L151)) manages the Workloads, and the Pod integration manages the Pods as pod groups. See [pod-group](pod-group.md). |
| Workloads | One prebuilt group Workload for each LWS replica (group index), named from `<lws-name>-<group-index>` and the LWS UID ([`GetWorkloadName`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobs/leaderworkerset/leaderworkerset_webhook.go#L323), [`constructWorkload`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobs/leaderworkerset/leaderworkerset_reconciler.go#L361)). |
| PodSets | With a leader template: PodSet `leader` (count 1) and PodSet `worker` (count `size - 1`). Without a leader template: one PodSet `main` (count `size`). `size` defaults to 1 ([`podSets`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobs/leaderworkerset/leaderworkerset_reconciler.go#L422)). With TAS, the worker Pod index label is `leaderworkerset.sigs.k8s.io/worker-index`. |
| Suspend | No suspend field. The webhook adds `kueue.x-k8s.io/pod-suspending-parent` and `kueue.x-k8s.io/pod-group-serving: "true"` to the Pod templates ([`podTemplateSpecDefault`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobs/leaderworkerset/leaderworkerset_webhook.go#L143)). The Pod webhook then gates each Pod. |
| Pod defaulting | [`setDefault`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobs/leaderworkerset/leaderworkerset_reconciler.go#L642) adds the managed label, the group name, the prebuilt Workload name, the total count (`size`), and the role hash (`leader`, `worker` or `main`) when the Pod gets its group index label. It sets the queue name only on a gated Pod. |
| Resume and stop | The Pod integration ungates and deletes the Pods of each group. |
| MultiKueue | [`multiKueueAdapter.SyncJob`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobs/leaderworkerset/leaderworkerset_multikueue_adapter.go#L53). See [MultiKueue](#multikueue). |
| Elastic | Not supported. Scaling adds or removes group Workloads. |
| Dependency | `sigs.k8s.io/lws` v1.1.0 in `go.mod` ([`go.mod:50`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/go.mod#L50)). |

## Shape

An LWS defines `spec.leaderWorkerTemplate` (leader + workers) and `spec.replicas` groups. Total Pods = `replicas × leaderWorkerTemplate.size` (`size` includes the leader; Kueue builds a leader PodSet of 1 and a worker PodSet of `size − 1`).

Kueue makes one Workload for each group (LWS replica). With a leader template, the Workload has two PodSets: `leader` (count 1) and `worker` (count `size − 1`). Without a leader template, it has one PodSet `main` (count `size`)[^pkg-controller-jobs-leaderworkerset-leaderworkerset_reconciler.go]. The Pod integration manages the Pods of each group as a pod group, see [pod-group](pod-group.md). History: the MVP support ([issue #3232](https://github.com/kubernetes-sigs/kueue/issues/3232) — MVP support for serving workloads running as LeaderWorkerSet) landed with leader-and-workers counted together. Rank-based placement of leaders and followers across topology domains became a TAS-specific feature ([issue #4531](https://github.com/kubernetes-sigs/kueue/issues/4531) — TAS: support co-scheduling (and rank-based ordering) of leaders and workers for LWS groups).

## Startup policies and scaling

LWS supports `startupPolicy: LeaderCreated` or `LeaderReady`. Kueue's integration must handle both: in LeaderReady mode, the workers are created after the leader is Ready, which affects PodsReady accounting. Flaky tests around scaling cover this ([issue #4374](https://github.com/kubernetes-sigs/kueue/issues/4374), [issue #4626](https://github.com/kubernetes-sigs/kueue/issues/4626), [issue #4674](https://github.com/kubernetes-sigs/kueue/issues/4674) — scaling up/down LeaderReady/LeaderCreated).

## Name length

"Kueue fails for run LWS with long name" ([issue #10032](https://github.com/kubernetes-sigs/kueue/issues/10032)) — a naming-collision/derivation edge case specific to the integration. The concrete failure: an LWS whose name exceeded **39 characters** failed to create Pods with `metadata.labels: Invalid value`, because the integration set the PodGroup identifiers `kueue.x-k8s.io/pod-group-name` and `kueue.x-k8s.io/prebuilt-workload-name` as **labels**, whose values are capped at 63 characters. The fix ([PR #11409](https://github.com/kubernetes-sigs/kueue/pull/11409), cherry-pick of #10311) introduces the **`WorkloadIdentifierAnnotations`** feature gate (default-enabled — see [feature-gates](feature-gates.md)) that lets those identifiers be carried as annotations instead of labels; LWS now uses the annotation counterparts, raising the supported name length to **52 characters**. Labels remain a valid way to manually define a PodGroup (see [pod-group](pod-group.md)).

## NodeSelector mutation

Admission-check-applied node selectors or flavor-injected selectors need to reach the LWS Pod templates. "Allow to mutate nodeSelector for LWS" ([issue #10178](https://github.com/kubernetes-sigs/kueue/issues/10178)) was the tracking issue. A bot closed it as "not planned" on 2026-12-16, after it became rotten[^issue-10178]. On main, the webhook still rejects a `nodeSelector` change on a LWS that Kueue manages. `nodeSelector` is part of the Pod spec shape that must not change ([`SpecShape`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/util/pod/pod.go#L169), [`validateContainersUpdate`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobs/leaderworkerset/leaderworkerset_webhook.go#L535))[^pkg-util-pod-pod.go].

## PodTemplate metadata propagation

"Propagate LeaderWorkerSet PodTemplate metadata to PodSet" ([issue #10326](https://github.com/kubernetes-sigs/kueue/issues/10326)) — labels/annotations on the LWS template must flow into the Workload's PodSet and back to Pods.

## WorkloadPriorityClass on LWS

LWS with WorkloadPriorityClass had specific flakes around PodTemplate updates ([issue #4744](https://github.com/kubernetes-sigs/kueue/issues/4744) — Should allow to update the PodTemplate in LeaderWorkerSet).

## Naming consistency

"[LWS] Use consistent naming for prebuilt workload across the codebase" ([issue #4324](https://github.com/kubernetes-sigs/kueue/issues/4324)) — an internal hygiene issue.

## v0.18.0 behaviour changes

### Relaxed PodSpec validation was reverted — strict equality restored

An earlier change (#10275, with cherry-picks [PR #10944](https://github.com/kubernetes-sigs/kueue/pull/10944)/[PR #10930](https://github.com/kubernetes-sigs/kueue/pull/10930)) had relaxed the LWS PodSpec validation by adding `ignoreTolerations` / `ignoreNodeSelector` flags to `ComparePodSetsOptions` (`pkg/util/equality/podset.go`), so `nodeSelector`/toleration mutations on a running LWS were tolerated. This was found to be a **regression** and was **reverted** by [PR #11214](https://github.com/kubernetes-sigs/kueue/pull/11214) (net `-161` lines; cherry-picked to 0.16/0.17). Kueue again enforces **strict PodSpec equality**: the running PodSpec's tolerations and nodeSelector must match what Kueue expects, and a mutation is rejected rather than silently ignored. (The small struct cleanup of the ignore-flag fields may be re-applied later, but the behavioural relaxation is gone.) Do not rely on mutating `nodeSelector` on an admitted LWS.

**Update for main (tolerations):** the text above is history for tolerations. With the `AllowAddingPodTemplateTolerations` gate (Beta, on by default since v0.21), the webhook accepts new tolerations on a managed LWS. It rejects a removed or changed toleration. It also rejects new tolerations when `rolloutStrategy.rollingUpdateConfiguration.partition` is greater than 0. The reconciler copies the new tolerations to the group Workloads ([`validateOnlyAddedTolerations`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobs/leaderworkerset/leaderworkerset_webhook.go#L480), [`syncTolerations`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobs/leaderworkerset/leaderworkerset_reconciler.go#L539))[^pkg-features-kube_features.go].

### Manual `queue-name` edits no longer reverted (race fix)

A race in the jobframework reconciler could revert a **manual `queue-name` label change** on an LWS (or StatefulSet) at the Workload-object level. [PR #11191](https://github.com/kubernetes-sigs/kueue/pull/11191) fixes it by introducing the `JobWithCustomQueueNameChange` integration interface (see [job-framework-interface](job-framework-interface.md)); the Pod controller (which backs LWS and StatefulSet) implements it and owns queue-name-change handling for these serving workloads instead of the generic path.

### Mutating `queue-name` while idle

When `status.readyReplicas == 0` (no live group), `kueue.x-k8s.io/queue-name` may now be re-labeled on the LWS itself — useful for moving an LWS to a different LocalQueue without recreating it. Released as #4932 in v0.18.0.

**Not while a group Workload holds quota.** `readyReplicas == 0` does not mean "no reservation". A group's Workload can already hold quota while its Pods pull images. The Workload's `spec.queueName` is immutable while quota is reserved, so the webhook accepted the new label and the reconciler then failed on every retry with `queueName is immutable while workload quota reserved`. The Workload stayed in the old queue ([issue #17251](https://github.com/kubernetes-sigs/kueue/issues/17251)). [PR #17255](https://github.com/kubernetes-sigs/kueue/pull/17255) makes the webhook reject the change if **any** Workload of the LWS holds a quota reservation. LWS has one Workload per group, so `hasWorkloadWithQuotaReservation` lists them all through the `OwnerReferenceUID` index. The lookup runs only when the queue name changes to a non-empty value on an LWS with no Ready replicas. The check is the shared `jobframework.ValidateQueueNameUpdate`, also used by StatefulSet (see [integration-statefulset: Queue changes are rejected while the Workload holds quota](integration-statefulset.md#queue-changes-are-rejected-while-the-workload-holds-quota)). The webhook reads from the informer cache, so a reservation made just before the update can still slip through[^pr-17255][^pkg-controller-jobs-leaderworkerset-leaderworkerset_webhook.go].

Releases: `main` (merged 2026-10-16), release-0.20 ([PR #17307](https://github.com/kubernetes-sigs/kueue/pull/17307)) and release-0.19 ([PR #17310](https://github.com/kubernetes-sigs/kueue/pull/17310)). The fix shipped in v0.20.3 and v0.19.10[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]. The 0.19 backport keeps the StatefulSet lookup on `findWorkloadName` + `client.Get` and has unit tests only, because that branch has no LWS controller integration suite[^pr-17310].

### `WorkloadKeyForLeaderWorkerSet` helper

The integration's lookup key (used to map LWS objects back to their owning Workload) was unified into `WorkloadKeyForLeaderWorkerSet()` in #8843. The helper reduces several duplicated key-derivation paths to a single function. Cherry-picked to release-0.16 in [PR #10945](https://github.com/kubernetes-sigs/kueue/pull/10945).

### PodTemplate metadata propagation (#10330)

Labels/annotations on the LWS PodTemplate now propagate into the Workload's PodSets so they are also visible to admission-check controllers (e.g. ProvisioningRequest). Closes the long-standing [issue #10326](https://github.com/kubernetes-sigs/kueue/issues/10326).

## `queue-name` is backfilled onto adopted Pods

When the `queue-name` write moved from the LWS **pod reconciler** into the LWS **webhook** (#4932), the webhook began stamping the leader and worker pod *templates* instead of the Pods. Webhooks only run on create/update, so a LeaderWorkerSet admitted **before** that change keeps templates without the label and nothing backfills it.

The failure mode is silent and self-reinforcing (#13968, fixed by [PR #14138](https://github.com/kubernetes-sigs/kueue/pull/14138); follow-ups [PR #14602](https://github.com/kubernetes-sigs/kueue/pull/14602), [PR #14603](https://github.com/kubernetes-sigs/kueue/pull/14603)):

1. a Pod recreated from such a template starts with no queue name;
2. the Pod integration skips it (`"queue-name label is not set, ignoring the job"`), so no workload annotation is written and the Pod is missing from the `WorkloadSliceNameKey` index;
3. the topology ungater finds no candidates, so the scheduling gates are never removed;
4. `waitForPodsReady` eventually evicts the Workload, the Pods are recreated from the same template, and the loop repeats until `requeueState.count` hits `backoffLimitCount` and the Workload is **deactivated**.

Throughout all of this the Workload reports `Admitted=True` with a valid TAS assignment, so quota looks perfectly healthy — the only symptom is permanently `SchedulingGated` Pods.

`setDefault` now reads the queue name from the LeaderWorkerSet. It sets the queue name on a gated Pod when it **adopts** the Pod, and reconciles it on already-adopted gated Pods ([`setDefault`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobs/leaderworkerset/leaderworkerset_reconciler.go#L642)) — mirroring what the StatefulSet pod reconciler already did. Guarded by `queueName != ""`, so the webhook stays authoritative and `manageJobsWithoutQueueName` behaviour is unchanged.

## Operator-precedence bug in the revision guard

`lwsStsHandler.enqueue` mixed `||` and `&&` without parentheses:

```go
if sts.Status.CurrentRevision == "" || sts.Status.UpdateRevision == "" &&
    sts.Status.CurrentRevision == sts.Status.UpdateRevision {
    return
}
```

Go binds `&&` tighter, so this is `A || (B && C)`; `(B && C)` requires `UpdateRevision == "" && CurrentRevision == UpdateRevision`, which already implies `CurrentRevision == ""`. The whole guard therefore collapsed to `if CurrentRevision == "" { return }`, and **every** StatefulSet status update with a non-empty `CurrentRevision` enqueued a LeaderWorkerSet reconcile — including the steady state with no rollout in progress. Later guards dropped most of them, so it was over-enqueue rather than a correctness failure.

[PR #14447](https://github.com/kubernetes-sigs/kueue/pull/14447) (cherry-picks [PR #14892](https://github.com/kubernetes-sigs/kueue/pull/14892), [PR #14893](https://github.com/kubernetes-sigs/kueue/pull/14893)) extracts a named `revisionChanged` helper that is true only when both revisions are set and differ. The narrowing is safe because this controller watches Pods directly, so the reconcile that removes their scheduling gates does not depend on the StatefulSet event; `Create`, `Delete` and `Generic` on the handler are already no-ops.

**Update (2026-10-21)**: on `main` (v0.20.0) the whole LWS StatefulSet watch, including `lwsStsHandler` and `revisionChanged`, is gone. #16329 removed it together with the rollout-ungating rule it served (see the rollout section below; source: raw/kueue/pkg/controller/jobs/leaderworkerset/). The release-0.19 backport keeps the watch[^pr-16401].

## `WorkloadAnnotation` on LWS Pods

The scheduler cache (`Cache.TrackPod`) uses `kueue.x-k8s.io/workload` on each Pod for the WAS simulation. If a Pod does not have the annotation, it logs that the simulation quality can be lower[^pkg-cache-scheduler-cache.go]. LWS Pods get it from the shared write site, `getPodSetsInfoFromStatus`, when the Pod integration ungates them. Since [PR #15412](https://github.com/kubernetes-sigs/kueue/pull/15412) (`main` only, merged 2026-10-19) that write is unconditional; before, it required `TopologyAwareScheduling`, `SchedulerLibraryIntegration` or `WaitForPodsReadyUnscheduledTimeout`[^pkg-controller-jobframework-reconciler.go][^pr-15412]. See [job-framework-interface: `kueue.x-k8s.io/workload` is always set on the PodTemplate](job-framework-interface.md#kueuex-k8sioworkload-is-always-set-on-the-podtemplate).

**Correction (2026-10-21)**: this section said [PR #15142](https://github.com/kubernetes-sigs/kueue/pull/15142) writes the annotation in LWS `setDefault` in two places. That is what the PR description proposed, but the merged commit (98e61efd7, +341/-0) only adds integration and e2e tests that assert the annotation. `leaderworkerset_reconciler.go` does not reference `WorkloadAnnotation` at the snapshot[^pr-15142][^pkg-controller-jobs-leaderworkerset-leaderworkerset_reconciler.go].

## Empty PodGroups and quota

An evicted LWS Workload with no Pods (e.g. scaled to zero) used to keep its quota reserved; fixed together with StatefulSet, see [pod-group: Empty PodGroups of StatefulSet / LeaderWorkerSet](pod-group.md#empty-podgroups-of-statefulset--leaderworkerset)[^pr-14578]. Open issues that reveal current limits: the LWS webhook can be blind to an object created before it is ready ([issue #15835](https://github.com/kubernetes-sigs/kueue/issues/15835)); TAS support for LWS affinity/anti-affinity ([issue #15057](https://github.com/kubernetes-sigs/kueue/issues/15057)). The issue about pod-template shape immutability for non-quota fields is closed ([issue #15570](https://github.com/kubernetes-sigs/kueue/issues/15570)). See [Container changes are allowed when effective requests stay the same](#container-changes-are-allowed-when-effective-requests-stay-the-same-pr-17903)[^issue-15570].

## Rolling update with a percentage `maxSurge`

`isRollingUpdateWithSurge` used to read `rolloutStrategy.rollingUpdateConfiguration.maxSurge` with `IntOrString.IntValue()`, which discards the `strconv.Atoi` error, so **every percentage read as 0**, `100%` included. `filterWorkloads` is meant to keep Workloads "for all groups including surge replicas" by raising `replicas` to `status.replicas` while a surge rollout is in progress. With the surge read as 0, that never happened, and the Workloads of surge groups that were still running went into `toDelete`. Example: spec 2 replicas, status 3. `maxSurge: 1` gives `toDelete=[]`, but `maxSurge: 50%` gave `toDelete=[group-2]`[^pr-14405].

The reconciler now uses `intstr.GetScaledValueFromIntOrPercent(maxSurge, replicas, true)`, which rounds up as the LWS API documents, and **returns** a parse error instead of folding it to 0. A string that is not a percentage, such as `"3"`, is an error[^pkg-controller-jobs-leaderworkerset-leaderworkerset_reconciler.go]. The Kueue LWS webhook does not validate `maxSurge`. The PR review says that the webhook of the LWS project rejects such values with the same helper. The Kueue code does not confirm this[^pr-14405]. Shipped in **v0.20.0, v0.19.7 ([PR #16402](https://github.com/kubernetes-sigs/kueue/pull/16402)) and v0.18.11 ([PR #16423](https://github.com/kubernetes-sigs/kueue/pull/16423))**[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md][^CHANGELOG-CHANGELOG-0.18.md].

## Rollouts: current-revision Pods stay gated until admission

Shared with StatefulSet. During a rolling update, current-revision Pods were ungated before the Workload was admitted. Now they are ungated only after admission. On `main` the LWS StatefulSet watch is removed, and on release-0.19 current-revision LWS Pods also get their default labels, so a Pod recreated mid-rollout joins its pod group. Shipped in v0.20.0, v0.19.7 and v0.18.11. Details: [integration-statefulset: Rollouts: current-revision Pods stay gated until admission](integration-statefulset.md#rollouts-current-revision-pods-stay-gated-until-admission)[^pr-16401].

## Legacy finalizer cleanup removed (v0.20)

The migration code that removed the legacy `kueue.x-k8s.io/managed` finalizer from parent-suspended Pods is gone from the LWS reconciler, together with the `SkipFinalizersForPodsSuspendedByParent` gate. See [integration-statefulset: Legacy parent-suspended Pod finalizer cleanup removed (v0.20)](integration-statefulset.md#legacy-parent-suspended-pod-finalizer-cleanup-removed-v020) ([PR #13316](https://github.com/kubernetes-sigs/kueue/pull/13316)).

## Default WorkloadPriorityClass is not added on update to a running LWS

The LWS mutating webhook also runs on update. With `WorkloadPriorityClassDefaulting` it used to add `kueue.x-k8s.io/priority-class: default` to an LWS created before the `default` class existed, and the validating webhook then rejected every update to a Ready LWS, even one Kueue does not manage. `Default` now reads the old object and applies the default class only if `CanSetWorkloadPriorityClassName(old.status.readyReplicas == 0, old)` is true ([PR #16474](https://github.com/kubernetes-sigs/kueue/pull/16474)). See [workload-priority: Default WorkloadPriorityClass is skipped on updates to running serving workloads](workload-priority.md#default-workloadpriorityclass-is-skipped-on-updates-to-running-serving-workloads)[^pkg-controller-jobs-leaderworkerset-leaderworkerset_webhook.go].

## LWS v1.0.0

History: [PR #17504](https://github.com/kubernetes-sigs/kueue/pull/17504) updated `sigs.k8s.io/lws` to **v1.0.0**, the first stable LWS release (was v0.11.1). The e2e operator install and the integration-test CRDs follow the `go.mod` version. Kueue code did not change: the new API is additive and opt-in. It adds `spec.podTerminationPolicy` (`Sequential` default, or `Parallel`), `leaderWorkerTemplate.maxGroupRestarts` and `restartBackoff`, a `Degraded` condition, and annotations plus a Pod finalizer used only when `maxGroupRestarts` is set. The CRD now defaults `spec.rolloutStrategy` to `{type: RollingUpdate}`. Kueue does not read any of the new fields[^pr-17504]. On main (commit `48134195`), `go.mod` has **v1.1.0**[^go.mod].

## Missing WorkloadPriorityClass

When LWS creates group Workloads, it resolves `kueue.x-k8s.io/priority-class` **once per new group Workload** (`PrepareWorkloadPriority` in `createWorkload`). A label naming a missing class therefore emits one `WorkloadPriorityClassNotFound` Warning for each new group Workload. The events are identical on the same object, so they fold into one event with a count[^pr-13775]. On the update path, one `UpdateWorkloadPriority` call resolves the class once for all existing group Workloads. [PR #13904](https://github.com/kubernetes-sigs/kueue/pull/13904) made this change for issue #13820[^pr-13904][^pkg-controller-jobs-leaderworkerset-leaderworkerset_reconciler.go]. See [workload-priority: Missing WorkloadPriorityClass: Warning event](workload-priority.md#missing-workloadpriorityclass-warning-event).

## MultiKueue

The LWS adapter (`leaderworkerset_multikueue_adapter.go`) implements `MultiKueueAdapter`, `MultiKueueWatcher`, `MultiKueueMultiWorkloadAdapter` and `MultiKueueLocalJobWatcher`. `NewEmptyLocalJob` returns an LWS only when the `AllowMutatingContainersWhenEffectiveRequestsDontChange` gate is on. Every group Workload dispatches to the **same** remote LWS. `SyncJob` creates it with `IgnoreAlreadyExists`, because several group Workloads may try to create it at the same time. It carries the `MultiKueueOriginLabel` and the `MultiKueueOriginUIDAnnotation`, and `WorkloadKeysFor` uses that UID to map a remote LWS back to its `replicas` group Workload names. Status is not synced back: LWS has no `managedBy`, so the local LWS controller would overwrite it[^pkg-controller-jobs-leaderworkerset-leaderworkerset_multikueue_adapter.go].

**The shared remote LWS outlives individual groups ([PR #16612](https://github.com/kubernetes-sigs/kueue/pull/16612)).** Removing the remote objects of one group used to delete the shared remote LWS. Finishing, preempting or scaling down one group therefore stopped every other group on that worker until the LWS was recreated. Now the MultiKueue Workload reconciler deletes only that group's remote Workload while another group Workload of the same LWS is still on the cluster. That means a Workload that is not deleting, not finished, holds quota, and has the cluster as `status.clusterName` or in `status.nominatedClusterNames`. The remote LWS is deleted with the last group. The check reads manager Workloads only. Details: [multikueue: Remote cleanup for jobs with several Workloads (LeaderWorkerSet)](multikueue.md#remote-cleanup-for-jobs-with-several-workloads-leaderworkerset)[^pr-16612][^pkg-controller-admissionchecks-multikueue-workload.go].

**Scale-down shrinks the remote LWS.** The remote LWS is no longer recreated on a scale-down, so `SyncJob` now patches the remote `spec.replicas` to the local value when the local count (default 1 if unset) is **lower**. It never raises the remote count. When a group Workload is deleted, the reconciler enqueues the LWS's other group Workloads so this sync runs right away. Releases: `main` (merged 2026-10-22), release-0.20 ([PR #17644](https://github.com/kubernetes-sigs/kueue/pull/17644)) and release-0.19 ([PR #17647](https://github.com/kubernetes-sigs/kueue/pull/17647)). The fix shipped in v0.20.4 and v0.19.11[^pr-16612][^pr-17644][^pr-17647][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md].

## Container changes are allowed when effective requests stay the same (pr-17903)

The webhook used to compare containers and init containers as positional lists of resource requests and ports, so adding or removing a container (even one without requests) or moving requests between containers was rejected and users had to recreate the LeaderWorkerSet. Now the update is accepted when the **effective** Pod requests are unchanged and no host port is added, so admitted Workloads stay valid. Effective requests are computed as for Workload quota: limits fill missing requests, then LimitRange defaults apply. With `hostNetwork: true`, a port without `hostPort` counts as host port `containerPort`. Everything the earlier validation accepted is still accepted. The `AllowMutatingContainersWhenEffectiveRequestsDontChange` gate (Beta, on by default since v0.21) controls this behaviour. With MultiKueue and the `MultiKueueRemoteSpecSync` gate (Beta, on by default since v0.20) also on, the containers, init containers and the rolling update partition are copied to the remote LeaderWorkerSet; the partition is patched together with containers so the worker never sees new containers with the old, lower partition[^pr-17903][^pkg-features-kube_features.go][^pkg-controller-jobs-leaderworkerset-leaderworkerset_multikueue_adapter.go]. This partly reverses the "strict equality restored" note under *v0.18.0 behaviour changes* above (part of #15570).

## `spec.groupIdentity: Hash` is rejected on managed LWS (pr-18250, pr-18591)

With LWS v1.0.0 `groupIdentity: Hash`, LWS manages leader Pods through a Deployment and names groups by hash. Kueue's reconciler creates Workloads per ordinal group index and ungates any Pod without a StatefulSet, so leader Pods ran **without admission** while worker Pods stayed gated forever waiting for a Workload that is never created. The LWS webhook now rejects `Hash` when a LeaderWorkerSet is created under Kueue management or an update brings it under management (for example by adding `queue-name`, through a default LocalQueue, or via `manageJobsWithoutQueueName`). Details[^pr-18250][^pr-18591]:

- A LeaderWorkerSet already managed with `Hash` stays updatable, because `groupIdentity` is immutable and rejecting would block scaling and finalizer removal; its updates return a **warning** (its ordinal Workloads can reserve quota no Pod uses). Remedy: delete and recreate with `Ordinal`.
- On update the default LocalQueue is not applied to a Hash LWS without a queue name, so an unmanaged one stays unmanaged. A Hash LWS that already has a queue name gets the default LocalQueue as usual, so a dropped `default` queue-name label is restored ([`canApplyDefaultLocalQueue`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobs/leaderworkerset/leaderworkerset_webhook.go#L93)).
- Gate `LeaderWorkerSetRejectGroupIdentityHash` (Beta, on, v0.21). With it off the webhook neither rejects nor warns and applies the default LocalQueue as before. Modelled on the DisaggregatedSet integration (#17675).

## `AlreadyExists` when creating a Workload is treated as created (pr-18783)

If a reconcile runs before the Workload cache sees a Workload an earlier reconcile created, the reconciler attempted to create it again, logged `Failed to create Workload` and returned the error, requeuing with backoff. `AlreadyExists` is now treated as created (as in the StatefulSet reconciler)[^pr-18783]. On main, the shared `workload.Create` helper handles `AlreadyExists`: it logs the case and returns no error[^pkg-workload-create.go]. Known limitation: a Workload with the generated name that the LWS does not own is never reconciled ([issue #18805](https://github.com/kubernetes-sigs/kueue/issues/18805)).

## Default size constant (pr-18434)

The reconciler used a literal `1` for an unset `spec.leaderWorkerTemplate.size` in `podSets()` and for the pod-group-total-count annotation; it now uses `defaultLeaderWorkerSetSize`, as the webhook does (no behaviour change)[^pr-18434].

## Workload creation errors surface as events (pr-19974)

Workload creation errors are reported as `FailedCreateWorkload` Warning events on the owning LeaderWorkerSet. On main, `workload.Create` records the event for each error except `AlreadyExists`[^pkg-workload-create.go]. Picks: pr-20333 (0.21), pr-20510 (0.20)[^pr-20333][^pr-20510].

Known limitations on main:

- A failed Workload create or update for one group keeps the Pods of all groups gated ([issue #20401](https://github.com/kubernetes-sigs/kueue/issues/20401)). PR #20450 proposes a fix.
- The deactivation-retention path deletes member Pods instead of the owner ([issue #20423](https://github.com/kubernetes-sigs/kueue/issues/20423)). PR #20449 proposes a fix.

## Related pages

- [multikueue](multikueue.md)

- [integrations](integrations.md) — integration mechanics.
- [workload](workload.md) — leader + workers PodSet shape.
- [topology-aware-scheduling](topology-aware-scheduling.md) — co-scheduling leaders and workers.
- [integration-statefulset](integration-statefulset.md)
- [integration-plain-pod](integration-plain-pod.md)
- [pod-group](pod-group.md) — how the Pod integration admits the Pods of each group.
- [workload-priority](workload-priority.md)

[^pr-17255]: [PR #17255](https://github.com/kubernetes-sigs/kueue/pull/17255)
[^pkg-controller-jobs-leaderworkerset-leaderworkerset_webhook.go]: [`pkg/controller/jobs/leaderworkerset/leaderworkerset_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobs/leaderworkerset/leaderworkerset_webhook.go)
[^pr-17310]: [PR #17310](https://github.com/kubernetes-sigs/kueue/pull/17310)
[^pr-16401]: [PR #16401](https://github.com/kubernetes-sigs/kueue/pull/16401)
[^pkg-controller-jobframework-reconciler.go]: [`pkg/controller/jobframework/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/reconciler.go)
[^pr-15412]: [PR #15412](https://github.com/kubernetes-sigs/kueue/pull/15412)
[^pr-15142]: [PR #15142](https://github.com/kubernetes-sigs/kueue/pull/15142)
[^pkg-controller-jobs-leaderworkerset-leaderworkerset_reconciler.go]: [`pkg/controller/jobs/leaderworkerset/leaderworkerset_reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobs/leaderworkerset/leaderworkerset_reconciler.go)
[^pr-14578]: [PR #14578](https://github.com/kubernetes-sigs/kueue/pull/14578)
[^pr-14405]: [PR #14405](https://github.com/kubernetes-sigs/kueue/pull/14405)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/CHANGELOG/CHANGELOG-0.19.md)
[^CHANGELOG-CHANGELOG-0.18.md]: [`CHANGELOG/CHANGELOG-0.18.md`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/CHANGELOG/CHANGELOG-0.18.md)
[^pr-17504]: [PR #17504](https://github.com/kubernetes-sigs/kueue/pull/17504)
[^pr-13775]: [PR #13775](https://github.com/kubernetes-sigs/kueue/pull/13775)
[^pkg-controller-jobs-leaderworkerset-leaderworkerset_multikueue_adapter.go]: [`pkg/controller/jobs/leaderworkerset/leaderworkerset_multikueue_adapter.go`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobs/leaderworkerset/leaderworkerset_multikueue_adapter.go)
[^pr-16612]: [PR #16612](https://github.com/kubernetes-sigs/kueue/pull/16612)
[^pkg-controller-admissionchecks-multikueue-workload.go]: [`pkg/controller/admissionchecks/multikueue/workload.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/admissionchecks/multikueue/workload.go)
[^pr-17644]: [PR #17644](https://github.com/kubernetes-sigs/kueue/pull/17644)
[^pr-17647]: [PR #17647](https://github.com/kubernetes-sigs/kueue/pull/17647)
[^pr-17903]: [PR #17903](https://github.com/kubernetes-sigs/kueue/pull/17903)
[^pr-18250]: [PR #18250](https://github.com/kubernetes-sigs/kueue/pull/18250)
[^pr-18591]: [PR #18591](https://github.com/kubernetes-sigs/kueue/pull/18591)
[^pr-18783]: [PR #18783](https://github.com/kubernetes-sigs/kueue/pull/18783)
[^pr-18434]: [PR #18434](https://github.com/kubernetes-sigs/kueue/pull/18434)
[^pr-20333]: [PR #20333](https://github.com/kubernetes-sigs/kueue/pull/20333)
[^pr-20510]: [PR #20510](https://github.com/kubernetes-sigs/kueue/pull/20510)
[^pkg-controller-jobs-leaderworkerset-leaderworkerset_controller.go]: [`pkg/controller/jobs/leaderworkerset/leaderworkerset_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobs/leaderworkerset/leaderworkerset_controller.go)
[^pkg-workload-create.go]: [`pkg/workload/create.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/workload/create.go#L48)
[^pkg-cache-scheduler-cache.go]: [`pkg/cache/scheduler/cache.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/scheduler/cache.go#L279)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go#L1666)
[^pr-13904]: [PR #13904](https://github.com/kubernetes-sigs/kueue/pull/13904)
[^issue-15570]: [Issue #15570](https://github.com/kubernetes-sigs/kueue/issues/15570)
[^go.mod]: [`go.mod`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/go.mod)
[^issue-10178]: [Issue #10178](https://github.com/kubernetes-sigs/kueue/issues/10178)
[^pkg-util-pod-pod.go]: [`pkg/util/pod/pod.go`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/util/pod/pod.go#L165)
