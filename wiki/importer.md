---
type: Concept
title: Importer
description: "`kueue-importer` is a one-shot tool for onboarding existing workloads into Kueue. Run it against a cluster that has jobs/Pods already running and it creates the corresponding workloads, wiring them up to the right local-queues, so the state is consistent without re-creating jobs."
tags: [operator-tooling]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: cmd-importer-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/cmd/importer/README.md
  - id: cmd-importer-pod-import.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/cmd/importer/pod/import.go
  - id: pr-15573
    resource: https://github.com/kubernetes-sigs/kueue/pull/15573
  - id: pr-15596
    resource: https://github.com/kubernetes-sigs/kueue/pull/15596
  - id: pr-15597
    resource: https://github.com/kubernetes-sigs/kueue/pull/15597
  - id: pr-19711
    resource: https://github.com/kubernetes-sigs/kueue/pull/19711
  - id: pr-19699
    resource: https://github.com/kubernetes-sigs/kueue/pull/19699
  - id: pr-20293
    resource: https://github.com/kubernetes-sigs/kueue/pull/20293
  - id: pr-20614
    resource: https://github.com/kubernetes-sigs/kueue/pull/20614
  - id: pr-20639
    resource: https://github.com/kubernetes-sigs/kueue/pull/20639
  - id: pr-20640
    resource: https://github.com/kubernetes-sigs/kueue/pull/20640
generated: { by: kueue-llm-wiki/claude, at: "2026-12-09T17:52:37Z" }
---

# Importer

## Why it exists

If you install Kueue on a cluster that already has batch jobs running, the integration controllers will not retroactively create Workloads for jobs that pre-existed. Without a Workload, Kueue can't account for their quota use — so subsequent admissions may over-commit. The importer solves this by reading existing Pods in the given namespaces, mapping each to a LocalQueue by label rules (`--queuelabel`/`--queuemapping` or `--queuemapping-file`), and creating matching Workloads in the right state.

## When to use

- **First install** on a populated cluster.
- **Migration** from a pre-Kueue queueing solution (e.g. Volcano, Coscheduling) where you want to hand over admission control without disrupting running jobs.
- **Disaster recovery** if Workload objects were mass-deleted and the underlying jobs still exist.

## Scope

The importer does not re-create Pods. With `--dry-run=false` it adds Kueue's queue-name and `kueue.x-k8s.io/managed` labels (plus `--add-labels`) to each Pod, creates a Workload for it and marks the Workload admitted[^cmd-importer-README.md][^cmd-importer-pod-import.go]. The running jobs appear to Kueue as "admitted" from that point on, contributing to quota usage.

## Caveats

- **Priority inference.** A Pod's `priorityClassName` is resolved to its PriorityClass (which must exist); otherwise priority is 0. WorkloadPriorityClass is not read.
- **Missing LocalQueue.** If a namespace has no LocalQueue, the importer can't decide which CQ owns the workload. Operators need to create LocalQueues first.
- **Integration coverage.** The importer handles plain Pods only (`cmd/importer/pod`).

## Mapping rules can match on resource requests

The importer selects Pods by `--namespace` and by queue-mapping rules. Rules matched only on `labels` and `priorityClassName`, so a label covering both GPU and CPU-only Pods could not be split. The rule `match` block now accepts a **`resources`** list: a rule matches when the Pod's total requests contain a **non-zero** amount of **all** listed resources, AND-ed with the `labels`/`priorityClassName` conditions; an absent or empty list matches everything (old mapping files behave as before). Details[^pr-15573] (backports [PR #15662](https://github.com/kubernetes-sigs/kueue/pull/15662), [PR #15663](https://github.com/kubernetes-sigs/kueue/pull/15663)):

```yaml
- match:
    labels: {src.lbl: src-val}
    resources: [nvidia.com/gpu]
  toLocalQueue: gpu-queue
- match:
    labels: {src.lbl: src-val}
  skip: true
```

- Rules are evaluated in order, so exclusion uses the existing `skip: true`. Filtered-out Pods count in the `skipped` counter of the check and import summaries.
- Requests are totalled with `resources.NewRequestsFromPodSpec` (init and sidecar containers, pod-level resources and overhead included).
- Only available through `--queuemapping-file`, not the simple `--queuelabel`/`--queuemapping` pair. To match any-of several resources use one rule per resource.
- `Rules.QueueFor` now takes the `*corev1.Pod` so requests are computed once per Pod (`cache.ImportCache.LocalQueue` is the only production caller).

## Other fixes

Flavor assignment in the Pod importer was corrected (backports pr-14579.md, pr-14582.md of #12924), and the importer returns an error when listing Pods fails instead of continuing[^pr-15596][^pr-15597].

All of these shipped in v0.20.0[^CHANGELOG-CHANGELOG-0.20.md]:

- the `match.resources` rule above (#15573);
- ResourceFlavors are resolved **per requested resource**, not one flavor for the whole Pod, so Pods whose resources map to different flavors get the right assignment (#12924);
- a failed Pod list (missing RBAC, wrong namespace) is an error with a non-zero exit, not a silent success (#15484);
- the Pod importer no longer assigns the first ResourceFlavor of a resource group blindly: it keeps every flavor of each resource group in ClusterQueue order and assigns the **first that fits the Pod's PodSet** — the flavor's `nodeLabels` match the Pod's `nodeSelector` and required node affinity, and the Pod (with the flavor's tolerations) tolerates the flavor's `nodeTaints`. It calls the same helper the scheduler uses outside TAS (`checkFlavorForPodSets`). Before, with `rf-gpu` (`accelerator: gpu`) listed before `rf-cpu` (`accelerator: cpu`), a Pod with `nodeSelector: {accelerator: cpu}` was imported with `cpu` on `rf-gpu` and its Workload marked admitted (pr-18977, fixes issue-14611; backports pr-19000, pr-19002, v0.20.7/v0.19.14);
- `importer import --concurrent-workers=0` is rejected and asks for at least 1 worker. Before, it reported success without checking or importing any Pod (#15490).

## In-cluster RBAC and update conflicts (pr-19711, pr-19699, pr-19700)

- **`pods/finalizers` (pr-19711; backports pr-19714 to 0.20, pr-19717 to 0.19).** In-cluster with `--dry-run=false` the importer labels each Pod, creates a Workload whose controller owner is that Pod and marks it admitted. With the `OwnerReferencesPermissionEnforcement` admission plugin, an ownerReference with `blockOwnerDeletion: true` needs `update` on `<owner>/finalizers`, so the `kueue-importer` ClusterRole now grants `update` on `pods/finalizers`; before, Workload creation failed with 403. Same class as the manager RBAC in [integration-spark](integration-spark.md) and [provisioning-request](provisioning-request.md).
- **Revalidate after a conflict (pr-19302, backports pr-19699 / pr-19700).** After a Pod label update conflicts, the importer rechecks the Pod UID and LocalQueue label before retrying. It stops if the Pod was replaced under the same name or assigned to a different LocalQueue; an unrelated concurrent label change is preserved by the retry[^pr-19711][^pr-19699].

## Logging: `End pods list` per namespace (pr-18183; release-0.21 pick pr-20293, release-0.20 pick pr-20295)

The `End pods list` log line used to appear only after all namespaces had been listed, and in reverse order, so it could not be used to follow progress. The importer now logs it as each namespace's Pod listing finishes[^pr-20293].

## A replaced Pod has its own conflict error (pr-20614; picks pr-20639 / pr-20640)

A Pod can be deleted and created again with the same name between the listing and the labelling. In that case, the UID check in `addLabels` returns a conflict wrapped as `errPodReplaced`. The message contains "pod was replaced during import". The error is still an API conflict, so callers of `apierrors.IsConflict` see no change. Use `errors.Is(err, errPodReplaced)` to tell it apart from an ordinary update conflict. The earlier test checked only `IsConflict`. It passed also when the importer did not retry conflicts[^pr-20614][^pr-20639][^pr-20640].

## Related pages

- [workload](workload.md) — what gets created.
- [local-queue](local-queue.md) — what the importer resolves against.
- [integrations](integrations.md) — the types the importer knows how to wrap.

[^cmd-importer-README.md]: [`cmd/importer/README.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/cmd/importer/README.md)
[^cmd-importer-pod-import.go]: [`cmd/importer/pod/import.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/cmd/importer/pod/import.go)
[^pr-15573]: [PR #15573](https://github.com/kubernetes-sigs/kueue/pull/15573)
[^pr-15596]: [PR #15596](https://github.com/kubernetes-sigs/kueue/pull/15596)
[^pr-15597]: [PR #15597](https://github.com/kubernetes-sigs/kueue/pull/15597)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^pr-19711]: [PR #19711](https://github.com/kubernetes-sigs/kueue/pull/19711)
[^pr-19699]: [PR #19699](https://github.com/kubernetes-sigs/kueue/pull/19699)
[^pr-20293]: [PR #20293](https://github.com/kubernetes-sigs/kueue/pull/20293)
[^pr-20614]: [PR #20614](https://github.com/kubernetes-sigs/kueue/pull/20614)
[^pr-20639]: [PR #20639](https://github.com/kubernetes-sigs/kueue/pull/20639)
[^pr-20640]: [PR #20640](https://github.com/kubernetes-sigs/kueue/pull/20640)
