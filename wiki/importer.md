# Importer

**Summary**: `kueue-importer` is a one-shot tool for onboarding existing workloads into Kueue. Run it against a cluster that has jobs/Pods already running and it creates the corresponding [[workload]]s, wiring them up to the right [[local-queue]]s, so the state is consistent without re-creating jobs.

**Sources**: `raw/github/kubernetes-sigs__kueue/`; `raw/kueue/CHANGELOG/CHANGELOG-0.20.md`.; 2026-12-09 batch: pr-20614.md, pr-20639.md, pr-20640.md

**Last updated**: 2026-12-09

---

## Why it exists

If you install Kueue on a cluster that already has batch jobs running, the integration controllers will not retroactively create Workloads for jobs that pre-existed. Without a Workload, Kueue can't account for their quota use — so subsequent admissions may over-commit. The importer solves this by reading existing Pods in the given namespaces, mapping each to a LocalQueue by label rules (`--queuelabel`/`--queuemapping` or `--queuemapping-file`), and creating matching Workloads in the right state.

## When to use

- **First install** on a populated cluster.
- **Migration** from a pre-Kueue queueing solution (e.g. Volcano, Coscheduling) where you want to hand over admission control without disrupting running jobs.
- **Disaster recovery** if Workload objects were mass-deleted and the underlying jobs still exist.

## Scope

The importer does not re-create Pods. With `--dry-run=false` it adds Kueue's queue-name and `kueue.x-k8s.io/managed` labels (plus `--add-labels`) to each Pod, creates a Workload for it and marks the Workload admitted (source: `raw/kueue/cmd/importer/README.md`, `cmd/importer/pod/import.go`). The running jobs appear to Kueue as "admitted" from that point on, contributing to quota usage.

## Caveats

- **Priority inference.** A Pod's `priorityClassName` is resolved to its PriorityClass (which must exist); otherwise priority is 0. WorkloadPriorityClass is not read.
- **Missing LocalQueue.** If a namespace has no LocalQueue, the importer can't decide which CQ owns the workload. Operators need to create LocalQueues first.
- **Integration coverage.** The importer handles plain Pods only (`cmd/importer/pod`).

## Mapping rules can match on resource requests

The importer selects Pods by `--namespace` and by queue-mapping rules. Rules matched only on `labels` and `priorityClassName`, so a label covering both GPU and CPU-only Pods could not be split. The rule `match` block now accepts a **`resources`** list: a rule matches when the Pod's total requests contain a **non-zero** amount of **all** listed resources, AND-ed with the `labels`/`priorityClassName` conditions; an absent or empty list matches everything (old mapping files behave as before). Details (source: pr-15573.md; backports pr-15662.md, pr-15663.md):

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

Flavor assignment in the Pod importer was corrected (backports pr-14579.md, pr-14582.md of #12924), and the importer returns an error when listing Pods fails instead of continuing (source: pr-15596.md, pr-15597.md).

All of these shipped in v0.20.0 (source: CHANGELOG-0.20.md):

- the `match.resources` rule above (#15573);
- ResourceFlavors are resolved **per requested resource**, not one flavor for the whole Pod, so Pods whose resources map to different flavors get the right assignment (#12924);
- a failed Pod list (missing RBAC, wrong namespace) is an error with a non-zero exit, not a silent success (#15484);
- the Pod importer no longer assigns the first ResourceFlavor of a resource group blindly: it keeps every flavor of each resource group in ClusterQueue order and assigns the **first that fits the Pod's PodSet** — the flavor's `nodeLabels` match the Pod's `nodeSelector` and required node affinity, and the Pod (with the flavor's tolerations) tolerates the flavor's `nodeTaints`. It calls the same helper the scheduler uses outside TAS (`checkFlavorForPodSets`). Before, with `rf-gpu` (`accelerator: gpu`) listed before `rf-cpu` (`accelerator: cpu`), a Pod with `nodeSelector: {accelerator: cpu}` was imported with `cpu` on `rf-gpu` and its Workload marked admitted (pr-18977, fixes issue-14611; backports pr-19000, pr-19002, v0.20.7/v0.19.14);
- `importer import --concurrent-workers=0` is rejected and asks for at least 1 worker. Before, it reported success without checking or importing any Pod (#15490).

## In-cluster RBAC and update conflicts (pr-19711, pr-19699, pr-19700)

- **`pods/finalizers` (pr-19711; backports pr-19714 to 0.20, pr-19717 to 0.19).** In-cluster with `--dry-run=false` the importer labels each Pod, creates a Workload whose controller owner is that Pod and marks it admitted. With the `OwnerReferencesPermissionEnforcement` admission plugin, an ownerReference with `blockOwnerDeletion: true` needs `update` on `<owner>/finalizers`, so the `kueue-importer` ClusterRole now grants `update` on `pods/finalizers`; before, Workload creation failed with 403. Same class as the manager RBAC in [[integration-spark]] and [[provisioning-request]].
- **Revalidate after a conflict (pr-19302, backports pr-19699 / pr-19700).** After a Pod label update conflicts, the importer rechecks the Pod UID and LocalQueue label before retrying. It stops if the Pod was replaced under the same name or assigned to a different LocalQueue; an unrelated concurrent label change is preserved by the retry (source: pr-19711.md, pr-19699.md).

## Logging: `End pods list` per namespace (pr-18183; release-0.21 pick pr-20293, release-0.20 pick pr-20295)

The `End pods list` log line used to appear only after all namespaces had been listed, and in reverse order, so it could not be used to follow progress. The importer now logs it as each namespace's Pod listing finishes (source: pr-20293.md).

## Replaced-Pod conflict has its own error (pr-20614; picks pr-20639 / pr-20640)

If a Pod is deleted and recreated with the same name between listing and labelling, the UID check in `addLabels` returns a conflict wrapped as `errPodReplaced` (message contains "pod was replaced during import"). It is still an API conflict, so `apierrors.IsConflict` callers are unaffected, and `errors.Is(err, errPodReplaced)` distinguishes it from an ordinary update conflict. The earlier test only checked `IsConflict` and passed even when conflicts were not retried (source: pr-20614.md, pr-20639.md, pr-20640.md).

## Related pages

- [[workload]] — what gets created.
- [[local-queue]] — what the importer resolves against.
- [[integrations]] — the types the importer knows how to wrap.
