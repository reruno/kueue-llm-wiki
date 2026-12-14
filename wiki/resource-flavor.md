---
type: API Object
title: ResourceFlavor
description: "A ResourceFlavor is a cluster-scoped label-and-toleration descriptor that distinguishes otherwise-equivalent resources — `a100` vs `h100` GPUs, `spot` vs `on-demand` CPU, `zone-a` vs `zone-b` memory. Flavors attach to cluster-queue quota slots so that a Workload asking for \"10 GPUs of flavor h100\" is counted against the right pool and its Pods are directed to the right nodes."
tags: [core-api-objects]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-13616
    resource: https://github.com/kubernetes-sigs/kueue/pull/13616
  - id: pr-13956
    resource: https://github.com/kubernetes-sigs/kueue/pull/13956
  - id: pr-16766
    resource: https://github.com/kubernetes-sigs/kueue/pull/16766
  - id: pr-16466
    resource: https://github.com/kubernetes-sigs/kueue/pull/16466
  - id: pr-16658
    resource: https://github.com/kubernetes-sigs/kueue/pull/16658
  - id: pr-13622
    resource: https://github.com/kubernetes-sigs/kueue/pull/13622
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: pr-17962
    resource: https://github.com/kubernetes-sigs/kueue/pull/17962
  - id: pr-18423
    resource: https://github.com/kubernetes-sigs/kueue/pull/18423
  - id: pr-18442
    resource: https://github.com/kubernetes-sigs/kueue/pull/18442
  - id: pr-18500
    resource: https://github.com/kubernetes-sigs/kueue/pull/18500
  - id: pr-20734
    resource: https://github.com/kubernetes-sigs/kueue/pull/20734
  - id: pr-20735
    resource: https://github.com/kubernetes-sigs/kueue/pull/20735
  - id: apis-kueue-v1beta2-resourceflavor_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/resourceflavor_types.go
  - id: pkg-webhooks-resourceflavor_webhook.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/webhooks/resourceflavor_webhook.go
  - id: pr-18874
    resource: https://github.com/kubernetes-sigs/kueue/pull/18874
  - id: pkg-util-tolerations-tolerations.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/tolerations/tolerations.go
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T15:50:12Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# ResourceFlavor

## What a flavor carries

A `ResourceFlavor` object has:

- `nodeLabels` — map of labels that Kueue injects as `nodeSelector` on admitted Pods, so `kube-scheduler` lands them on matching nodes ([issue #425](https://github.com/kubernetes-sigs/kueue/issues/425) — this is intentional injection, not a naming accident).
- `nodeTaints` — taints the flavor's nodes carry; a PodSet must tolerate them (NoSchedule/NoExecute) to be assigned this flavor, unless the flavor's own `tolerations` cover them.
- `tolerations` — Pod tolerations that Kueue mutates onto admitted Pods so they can run on tainted nodes. The tolerations also need to flow into any PodTemplate attached to a ProvisioningRequest ([admission-check](admission-check.md)) so that autoscaled nodes match ([issue #2572](https://github.com/kubernetes-sigs/kueue/issues/2572)).
- `topologyName` (with TAS) — a reference to a [topology-aware-scheduling](topology-aware-scheduling.md) Topology object. Only flavors that reference a Topology participate in topology-aware placement.

## Field reference (v1beta2)

The Go type is `ResourceFlavor` in `apis/kueue/v1beta2/resourceflavor_types.go`[^apis-kueue-v1beta2-resourceflavor_types.go]. The object is cluster-scoped and has the short names `flavor`, `flavors` and `rf`. It has only `spec`: there is no `status`.

| Field | Limit | Meaning |
| :--- | :--- | :--- |
| [`nodeLabels`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/resourceflavor_types.go#L64) | at most 8 | Labels of the nodes of this flavor. Kueue matches them against the `nodeSelector` and the required node affinity of the PodSet, and adds them to the Pods of an admitted Workload. |
| [`nodeTaints`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/resourceflavor_types.go#L84) | at most 8 | Taints of the nodes of this flavor. A PodSet must tolerate the `NoSchedule` and `NoExecute` taints to get this flavor. Kueue ignores `PreferNoSchedule`. |
| [`tolerations`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/resourceflavor_types.go#L102) | at most 8 | Tolerations that Kueue adds to the Pods of an admitted Workload. If they match a `nodeTaints` entry, Kueue does not check that taint during admission. |
| [`topologyName`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/resourceflavor_types.go#L109) | none | The Topology for TAS. It needs at least one `nodeLabels` entry. |

Validation rules:

- CEL: `topologyName` needs at least one node label. When `topologyName` is set, it cannot change or be removed. CEL allows adding it to a flavor that had none ([`resourceflavor_types.go:48`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/resourceflavor_types.go#L48)).
- CEL on `tolerations`: an empty `key` needs `operator: Exists`; `tolerationSeconds` needs `effect: NoExecute`; `operator` is `Equal` or `Exists`; `Exists` has no `value`.
- Webhook `validateResourceFlavor`[^pkg-webhooks-resourceflavor_webhook.go] ([`resourceflavor_webhook.go:89`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/webhooks/resourceflavor_webhook.go#L89)): `nodeLabels` must be valid labels, `nodeTaints` must be valid taints, and toleration values must be valid label values (see below). The value check applies only to a toleration with `operator: Equal` or an empty `operator`. On update, the webhook checks the values only when `tolerations` change ([`resourceflavor_webhook.go:100`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/webhooks/resourceflavor_webhook.go#L100), [`resourceflavor_webhook.go:114`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/webhooks/resourceflavor_webhook.go#L114)).
- The mutating webhook adds the `kueue.x-k8s.io/resource-in-use` finalizer ([`resourceflavor_webhook.go:52`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/webhooks/resourceflavor_webhook.go#L52)).

## Flavors inside ClusterQueue

ClusterQueue `spec.resourceGroups[].flavors[]` references flavors by name and assigns nominal quota per resource per flavor. A single resource group covers one set of resources that must be allocated from a single flavor (e.g. CPU+memory+GPU all from `h100-on-demand`). A Workload cannot split its request across flavors within a resource group.

## Fungibility

If a Workload's first-choice flavor is full, Kueue can try the next flavor in the ClusterQueue's list. The `flavorFungibility` policy on the CQ controls whether Kueue borrows from the cohort first, preempts within the current flavor first, or falls through to the next flavor first. Edge cases around preemption interacting with flavor fallback are common ([issue #1344](https://github.com/kubernetes-sigs/kueue/issues/1344), [issue #2560](https://github.com/kubernetes-sigs/kueue/issues/2560)).

Recent fixes to flavor selection (details on [scheduler-internals: FlavorAssigner](scheduler-internals.md#flavorassigner)):

- A flavor whose preemption simulation finds **no candidates** now always ranks below a flavor that fits or can preempt, before `flavorFungibility.preference` is applied; previously `PreemptionOverBorrowing` could pick it over a fitting flavor at a deeper borrowing level and leave the Workload pending (pr-13616, v0.20.0).
- The search **remembers which flavors it already tried** across scheduling cycles (`FlavorScanState`, gate `FlavorFungibilityPreserveScanProgress`, Beta/on in v0.20), so a Workload that fits quota on flavor A but cannot be placed there (typically TAS) moves on to flavor B instead of retrying A forever (pr-13956); since pr-16766 the progress is a set of tried flavors, which fixed `TryNextFlavor` skipping or looping when all flavors borrow or a later flavor fits nominal.
- Zero-count PodSets always restart their capacity probe at the first flavor, so an admission retry cannot hand an elastic Job a flavor without capacity for its future pods (pr-16466).
- Non-adjacent PodSet group members are matched by name, not position, during scan resume (pr-16658).

## Updating a flavor in place (v0.20.0)

- **TAS flavors (`spec.topologyName` set)**: `spec.tolerations` became mutable (pr-13622, part of #3733). The TAS ResourceFlavor controller updates the cached flavor *in place* before retrying inadmissible Workloads, so topology usage and per-Workload usage stay accounted across additions and removals. pr-13622 kept `nodeLabels` and `topologyName` immutable; a later v0.20.0 change (#13738) also allowed `spec.nodeLabels` updates: admitted Workloads keep their reservation and topology assignment, pending Workloads are requeued against the new node set, and usage on overlapping flavors is counted once. `topologyName` stays immutable once set[^pr-13622][^CHANGELOG-CHANGELOG-0.20.md].
- **Non-TAS flavors**: editing `nodeTaints` (#13670) or `tolerations`/`nodeLabels` (#13734) now retries Workloads that the previous spec left inadmissible, instead of waiting for an unrelated event[^CHANGELOG-CHANGELOG-0.20.md].

## Deletion safety

A ResourceFlavor cannot be deleted while any ClusterQueue still references it. The mutating webhook puts the `kueue.x-k8s.io/resource-in-use` finalizer on the RF, and the ResourceFlavor reconciler removes it only when no ClusterQueue uses the flavor ([issue #249](https://github.com/kubernetes-sigs/kueue/issues/249), [issue #283](https://github.com/kubernetes-sigs/kueue/issues/283)). This prevents silently breaking a CQ's quota definition.

## Tolerations in integrations

ResourceFlavor tolerations have to reach the Pods the underlying integration creates. For PyTorchJob this was a bug in early versions ([issue #1407](https://github.com/kubernetes-sigs/kueue/issues/1407) — nodeLabels from ResourceFlavor not added as node selectors to Kubeflow PyTorchJobs). The general pattern: the integration's mutating step must merge flavor labels/tolerations into the Pod template before the Pods become visible to `kube-scheduler`.

### Toleration dedup and the default `Operator` (v0.18)

When admitting a workload, `PodSetInfo.Merge` (`pkg/podset/podset.go`) appends the flavor's tolerations to the Pod template, **deduplicating** against the workload's existing tolerations. The dedup originally compared `corev1.Toleration` values with Go `==`, which treats `Operator: ""` and `Operator: "Equal"` as different — but the Kubernetes API **defaults an empty toleration `Operator` to `Equal`**, so the two forms are semantically identical. A flavor toleration written one way and a Pod toleration written the other both slipped past dedup and **both got appended**, injecting a duplicate ([PR #11147](https://github.com/kubernetes-sigs/kueue/pull/11147)).

The downstream symptom is nasty: on the next Pod/Job update, if a mutating webhook collapses the duplicate between Kueue's read and write, `validateOnlyAddedTolerations` rejects the update (`existing toleration can not be modified except its tolerationSeconds`) and the Pod is stuck `scheduleGated`. PR #11147 fixed this with a `tolerationsEqual` helper in `pkg/podset/podset.go` (history). On main, `PodSetInfo.Merge` calls `tolerations.Merge` in `pkg/util/tolerations`. Its `Equal` function changes an empty `Operator` to `Equal` before the comparison. It compares the key, the operator, the value and the effect, and ignores `tolerationSeconds`[^pkg-util-tolerations-tolerations.go].

## `nodeLabels` matching rules

- An entry matches a node only if the node has the label with exactly that value; `key: ""` no longer matches nodes lacking the label (shared `NodeMatchesFlavor` for the TAS cache, TAS controllers and local-capacity provider)[^pr-18500].
- For Pod `nodeSelector` / required `nodeAffinity`, a flavor is evaluated only against the label keys declared in its `.spec.nodeLabels` (non-contradiction matching), not all Pod keys, so sibling flavors in one resource group using disjoint label keys can both match; use shared keys with distinct values, or `nodeTaints` plus `tolerations`, to keep them mutually exclusive[^pr-18423][^pr-18442].

## Flavor tolerations and the Workload

Flavor assignment concatenates flavor tolerations with `slices.Concat` so it never writes into the Workload's slice[^pr-17962].

## Toleration values are validated against Pod rules (PR #18874)

The validating webhook of ResourceFlavor now rejects a `spec.tolerations` entry with a `value` that kube-apiserver would reject on a Pod. Before, the webhook accepted such a flavor. A Job admitted with that flavor got the toleration at un-suspend, and Kueue could not create the Pods. Thus, the Job never started. The webhook validates on ResourceFlavor create and on each change to `tolerations`[^pr-18874][^pkg-webhooks-resourceflavor_webhook.go]. The release-0.20 and release-0.21 branches have the same fix[^pr-20734][^pr-20735]. The flavor is the only place that can catch the error. Kueue merges the toleration into the Pod template only after admission (see [job-framework-interface](job-framework-interface.md)). Without the check, a bad value shows as a Job without Pods, not as a Kueue error. For the matching client-side check on `--tolerations`, see [kueuectl](kueuectl.md#list-workload-and-create-resourceflavor-fixes-pr-20624-pr-20629-2026-12).

## Related pages

- [cluster-queue](cluster-queue.md) — where flavors are assigned quota.
- [admission](admission.md) — when flavor labels and tolerations get injected.
- [topology-aware-scheduling](topology-aware-scheduling.md) — flavors that reference a Topology.
- [scheduler-internals](scheduler-internals.md) — flavor assignment and scan progress.

[^pr-13622]: [PR #13622](https://github.com/kubernetes-sigs/kueue/pull/13622)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^pr-18500]: [PR #18500](https://github.com/kubernetes-sigs/kueue/pull/18500)
[^pr-18423]: [PR #18423](https://github.com/kubernetes-sigs/kueue/pull/18423)
[^pr-18442]: [PR #18442](https://github.com/kubernetes-sigs/kueue/pull/18442)
[^pr-17962]: [PR #17962](https://github.com/kubernetes-sigs/kueue/pull/17962)
[^pr-20734]: [PR #20734](https://github.com/kubernetes-sigs/kueue/pull/20734)
[^pr-20735]: [PR #20735](https://github.com/kubernetes-sigs/kueue/pull/20735)
[^apis-kueue-v1beta2-resourceflavor_types.go]: [`apis/kueue/v1beta2/resourceflavor_types.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/resourceflavor_types.go)
[^pkg-webhooks-resourceflavor_webhook.go]: [`pkg/webhooks/resourceflavor_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/webhooks/resourceflavor_webhook.go)
[^pr-18874]: [PR #18874](https://github.com/kubernetes-sigs/kueue/pull/18874)
[^pkg-util-tolerations-tolerations.go]: [`pkg/util/tolerations/tolerations.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/tolerations/tolerations.go#L31)
