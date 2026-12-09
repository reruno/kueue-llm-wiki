# ProvisioningRequest

**Summary**: ProvisioningRequest is the canonical [[admission-check]] that gates admission on node availability. Kueue creates a `ProvisioningRequest` (Cluster Autoscaler API) per Workload; when the autoscaler reports `Provisioned=True`, the check passes and the Workload can be admitted. It is how Kueue interoperates with cluster autoscalers to acquire GPU-class (or otherwise scarce) capacity just-in-time instead of forcing those nodes to sit idle.

**Sources**: `raw/github/kubernetes-sigs__kueue/` (cited inline; this update: pr-16514.md, pr-16543.md, pr-17119.md, pr-17359.md), `raw/kueue/pkg/controller/elasticjobs/elastic_job_ungater.go`, `raw/kueue/pkg/controller/admissionchecks/provisioning/controller.go`., pr-17855.md, pr-20068.md, pr-20070.md, issue-20045.md, issue-18241.md, pr-17859.md, issue-18243.md, pr-18803.md; pr-19633.md; 2026-12-09 batch: pr-20685.md

**Last updated**: 2026-12-09

---

## Controller and API object

Kueue ships a ProvisioningRequest admission-check controller. When a [[cluster-queue]] declares an [[admission-check]] of controller name `kueue.x-k8s.io/provisioning-request`, the controller creates a `ProvisioningRequest` object (from the `autoscaling.x-k8s.io` API group provided by cluster-autoscaler) for each Workload that reaches that check ([[issue-2213]] — illustrates the generated PR shape). The object references a `PodTemplate` built from the Workload's PodSet(s) and names a `provisioningClassName` (e.g. `queued-provisioning.gke.io` for GKE DWS).

The check reads the PR's status and reflects it back into the Workload's `status.admissionChecks[]` entry: `Ready` once `Provisioned=True`, `Retry` on transient failures.

## ProvisioningRequestConfig

`ProvisioningRequestConfig` (a Kueue CRD) is pointed to by the AdmissionCheck's `spec.parameters`. It carries the `provisioningClassName` and the set of `managedResources` the PR should be created for ([[issue-2260]]):

```yaml
apiVersion: kueue.x-k8s.io/v1beta2
kind: ProvisioningRequestConfig
metadata:
  name: dws-config
spec:
  provisioningClassName: queued-provisioning.gke.io
  managedResources:
  - nvidia.com/gpu
```

`managedResources` narrows which resources trigger a PR — e.g. for an MPIJob, this avoids creating a PR for the non-GPU launcher replica while still requesting capacity for the GPU workers ([[issue-2260]]).

## Per-flavor gating via `admissionChecksStrategy`

A CQ that mixes pre-provisioned and autoscaled flavors should only gate admission on a PR for the autoscaled flavor. `admissionChecksStrategy` on the [[cluster-queue]] expresses this: it lets an admin say "only run the ProvisioningRequest check when this Workload is assigned to flavor X." Without this, on-demand flavors would incur a pointless autoscaler round-trip.

## Tolerations and nodeSelectors flow-through

Tolerations and nodeSelectors declared on a [[resource-flavor]] must flow into the PR's `PodTemplate`. Otherwise the autoscaler provisions nodes that the resulting Pods cannot schedule onto, and the Job fails ([[issue-2572]]).

More broadly, a check can populate `status.admissionChecks[].podSetUpdates` (correction 2026-10-21: earlier text said `Workload.spec.podSetUpdates`; the field is on `AdmissionCheckState` in the status, source: apis/kueue/v1beta2/workload_types.go) with labels, annotations, tolerations, or node selectors that are merged into the Job's PodTemplate at unsuspend time; ProvisioningRequest uses this mechanism to inject node-affinity pointing at the specific provisioned capacity block.

## DWS (Dynamic Workload Scheduler) mode

DWS is a GKE mode (`provisioningClassName: queued-provisioning.gke.io`) that reserves GPU capacity ahead of execution. It interacts with Kueue in subtle ways:

- **Plain Pod deletion edge case** — after the PR is provisioned and Kueue ungates the Pod with the provisioning-specific node selectors/annotations, equivalence checks treated the mutated Pod as "no matching Workload" and deleted it ([[issue-2213]]). The fix was to ignore tolerations and nodeSelector changes in the equivalence check once the Workload is admitted.
- **MPIJob launcher vs workers** — DWS only needs capacity for the GPU worker replicas, not the launcher; `managedResources` in ProvisioningRequestConfig is how this is expressed ([[issue-2260]]).

See [[integration-plain-pod]] and [[integration-kubeflow]] for integration-specific notes.

## Interaction with Retry

If the PR cannot be provisioned, the check sets state `Retry`, which evicts and requeues the Workload so it can try a different flavor or wait. The interaction of `Retry` with `PodsReadyTimeout` is delicate — an admitted workload with `Retry` may not be evicted promptly, leaving it admitted longer than intended ([[issue-10660]]). See the `Retry` state on [[admission-check]].

## PodTemplate contents are enforced by Kueue

The controller computes a deterministic PodTemplate name (`ppt-<workload>-<check>-<attempt>-<podset>`) in the tenant's namespace. It used to reference an already existing PodTemplate at that name **verbatim** in the generated `ProvisioningRequest`, so a user able to write PodTemplates could pre-create one with unrelated resource requests and decouple what Cluster Autoscaler provisions from what Kueue quota-checked. Now the controller is the sole authority on contents (source: pr-13015.md; backports pr-16070.md, pr-16072.md):

- `createPodTemplate` is split into a pure `buildPodTemplate` (deep-copies the PodSet template because `podset.Merge` mutates in place).
- On reconcile: **create** when absent; **skip** when equivalent to the Kueue-derived contents (shared `equality.ComparePodTemplate`, same strategy as Job to Workload); **replace** (delete then create) when a pre-existing object differs. Replace rather than Retry avoids blocking re-admission after preemption when attempt 1 collides with a leftover template from a prior flavor. A recreate racing the still-finalizing delete returns the error and controller-runtime retries with backoff; no admission-check Retry is involved.
- Ownership/label checks are deliberately not the trust boundary, because a tenant who can write PodTemplates can forge them.
- Gated by `EnforceProvisioningPodTemplateContents` (renamed from `RetryProvisioningDueInconsistentPodTemplate` before release). Out of scope: ProvisioningRequest name squatting and post-creation tampering.

## Name truncation and the attempt suffix

`ProvisioningRequestName` hashed the full name including the attempt number while `getAttemptRegex` hashed only the workload+check prefix, so a long name produced two hashes. `matchesWorkloadAndCheck` missed the object, `deleteUnusedProvisioningRequests` deleted it and `syncOwnedProvisionRequest` recreated it in an endless loop. The stable prefix is now truncated first (reserving room for an int32 attempt) and the attempt appended afterwards, keeping the final name within 253 characters; short names like `wl-check-1` are unchanged. Objects named under the old scheme will not match after upgrade (they were already looping) (source: pr-14916.md, backports pr-15466.md, pr-15467.md).

## Elastic jobs

Elastic Jobs with a ProvisioningRequest check rely on per-pod (not per-template) lifetime of the `consume-provisioning-request` / `provisioning-class-name` identity annotations, so GKE's node-selector injection for `queued-provisioning.gke.io` stays scoped to the current request across scale-ups; this is currently implicit in `podset.go` and `elastic_job_ungater.go` ([[issue-14615]], documentation request; source: issue-14615.md).

**Both annotations travel together** (source: pr-16514.md; backport pr-16543, shipped v0.20.1; gate `ElasticJobsViaWorkloadSlicesForProvisioningRequests`, Alpha). Pods created before the job template was stamped, such as those of the first ProvisioningRequest-backed slice in a chain, used to be ungated with `consume-provisioning-request` but **without** `provisioning-class-name`. GKE's provisioning-request mutator warns (`"autoscaling.x-k8s.io/provisioning-class-name" annotation should be populated`) and then applies queued-provisioning semantics anyway. It injects the node selector `autoscaling.gke.io/provisioning-request=<id>`, which is immutable, plus the `cloud.google.com/gke-queued` toleration. With `best-effort-atomic-scale-up.autoscaling.x-k8s.io` and existing capacity (`Provisioned=True`, reason `CapacityIsFound`), no node carries that label. The cluster autoscaler also ignores consume-annotated Pods for normal scale-up, so the Pod stays Unschedulable forever while Kueue reports the Workload admitted. When the class annotation is present, the mutator is class-aware and leaves atomic and check-capacity Pods alone. The elastic ungater's `admissionUpdateForPodSet` now copies **all** `PodSetUpdates` annotations (and node selectors) for the PodSet onto each gated Pod. Only the consume annotation is checked as the Pod's immutable identity. See [[elastic-jobs]].

**A replaced admitted slice keeps requests with a live booking** (source: pr-17119.md; backport pr-17359/0.20; not in the v0.20.2 CHANGELOG at kueue@3bbb8cce4; same gate). Because Pods stay bound to their slice's request, deleting the request when a scale-up replaced the slice left Pods whose nodes were still booting `Pending` (the autoscaler reports `MissingProvisioningRequest` / `IgnoredInScaleUp`). The controller now keeps, for a Workload finished as `WorkloadSliceReplaced` that was `Admitted`, the requests that are `Provisioned` and not `Failed`/`BookingExpired`/`CapacityRevoked` (`determineProvisioningRequestsToKeep`, `hasLiveBooking` in `pkg/controller/admissionchecks/provisioning/controller.go`). The status change that ends the booking re-triggers reconcile through the owner watch, which then deletes the request. A slice replaced before admission, or any slice with the gate off, still loses its requests at once, because the next request is sized as an increment over the last admitted slice and keeping them would double-book capacity. Details: [[elastic-jobs#A replaced slice keeps ProvisioningRequests whose booking is still live]].

## PodTemplate sanitising: ephemeral containers and missing images

`buildPodTemplate` (works on a deep copy; the Workload is unchanged; neither fix is feature gated because they only affect templates the API server would reject; stuck Workloads recover on the next reconcile, no Workload is recreated, including elastic slices):

- **Ephemeral containers are dropped (pr-17855).** The Pod integration copies the whole Pod spec, including `ephemeralContainers`, into the PodSet (a group member gets one via `kubectl debug` before the Workload is created, or a gated single Pod without quota reservation gets one and a later change rebuilds the Workload). The API server rejected the PodTemplate (`template.spec.ephemeralContainers: Forbidden`), no ProvisioningRequest was created and the Workload stayed pending. Ephemeral containers cannot set resources, so provisioned capacity is unchanged. Not fixed by changing the Pod integration, since `ComparePodTemplate` ignores ephemeral containers and existing Workloads would never be rebuilt (source: pr-17855.md, issue-18241.md).
- **Missing container images get a placeholder (pr-17859).** A container or init container with no image (KubeRay head autoscaler sidecar, RayJob `SidecarMode` submitter; the Ray integration mirrors sidecars KubeRay injects) made the API server reject the template (`template.spec.containers[N].image: Required value`) and the admission check stayed `Pending`. Every empty image is now set to `kueue.x-k8s.io/placeholder-image:placeholder` in the template copy (the tag keeps `imagePullPolicy` from defaulting to `Always`). The placeholder is never pulled: Cluster Autoscaler `check-capacity` and `best-effort-atomic-scale-up` evaluate Pods in memory and KubeRay creates the real Pod. Quota was never affected since sidecar resources were already counted. Backported to release-0.19 and release-0.20 (pr-18879, pr-18839). Residual risk: an admission policy that matches PodTemplates (source: pr-17859.md, issue-18243.md).

## Name truncation must not end in a dot (pr-18803)

`limitObjectNameWithReservedSuffix` (ProvisioningRequest and PodTemplate names) now cuts with `utilstrings.TruncateNamePrefix`, which drops a trailing `.` after truncation; a cut ending in `.` produced `.-<hash>`, which is not a valid DNS subdomain and failed with HTTP 422 (source: pr-18803.md).

## RBAC: `provisioningrequests/finalizers` (pr-19633)

After quota reservation the provisioning controller creates a ProvisioningRequest and its companion PodTemplate, then **moves the controller owner reference of the PodTemplate from the Workload to the ProvisioningRequest** (`controllerutil.SetControllerReference`, which sets `blockOwnerDeletion: true`) so old PodTemplates are garbage-collected on retry or deletion. With `OwnerReferencesPermissionEnforcement` enabled (OpenShift default), kube-apiserver demands `update` on `provisioningrequests/finalizers` and rejected the PodTemplate update with 403. The manager role (kubebuilder markers, `config/` and Helm) now grants `get`, `update` on `provisioningrequests/finalizers` in `autoscaling.x-k8s.io`; an integration test runs the manager with that plugin enabled. Backports: pr-19650 (release-0.20), pr-19651 (release-0.19) (source: pr-19633.md).

## PodTemplate comparison ignores API defaults (pr-19694, fixes issue-19757)

`syncPodTemplate` (CapacityBuffer) compared the PodTemplate built from the Workload with the stored object. The API server defaults container fields such as `imagePullPolicy`, so a template Kueue had just created looked divergent and was deleted and recreated on the next reconcile. CapacityBuffer and ProvisioningRequest now share `CompareProvisioningPodTemplates`: it checks node selector and affinity, then applies the PodTemplate API defaults to a copy of the desired template before comparing containers. An owned template that differs only by defaults is kept (same UID); a template left over from another flavor is still replaced. **Known gap (open, issue-19799):** the comparison can keep a PodTemplate whose `volumes` differ (source: pr-19694.md, issue-19799.md).

## PodTemplate ownership transfer survives informer-cache lag (pr-19803, fixes issue-19774; v0.20 pick pr-20157 merged, v0.21 pick pr-20155 still open; a second v0.21 pick, pr-20213, was merged 2026-12-01)

After creating the ProvisioningRequest, `syncProvisionRequestsPodTemplates` moves the PodTemplate's controller owner from the Workload to the ProvisioningRequest. It used to look the PodTemplate up in the informer cache and ignore NotFound, and nothing re-triggered a reconcile because PodTemplates were not watched, so the template could stay owned by the Workload and outlive its ProvisioningRequest. Now `ensurePodTemplate` and `createProvisioningRequest` **return** the PodTemplates they create or select and the transfer uses those objects, and the controller watches PodTemplates with `.Owns(&corev1.PodTemplate{})` so a later event retries a failed ownership update. The existing get/list/watch RBAC suffices (source: pr-19803.md, pr-19712.md).

## `IdenticalWorkloadSchedulingRequirements` merge compares limits-derived requests (pr-18627)

With `ProvisioningRequestConfig.spec.podSetMergePolicy: IdenticalWorkloadSchedulingRequirements`, PodSets with identical scheduling requirements are merged into one ProvisioningRequest PodSet. The merge compared only explicit container requests. A resource set **only in container limits** (typically a GPU, where Kubernetes derives the request from the limit) was ignored, so two PodSets with equal explicit requests but a GPU in only one PodSet's limits were wrongly merged and the autoscaler was asked for the wrong capacity. The controller now takes requests from limits (via `utilresource`) before comparing, so such PodSets stay separate and the ProvisioningRequest gets one PodTemplate each. This matters because some cluster autoscalers accept only one PodTemplate per ProvisioningRequest. Backported to release-0.21 (pr-20068) and release-0.20 (pr-20070); the release-0.20 pick differs only in imports (source: pr-20068.md, pr-20070.md).

**Known gap (open, issue-20045):** the fix only affects requests created after it. A *pending* ProvisioningRequest created by an older Kueue is reused on reconcile and keeps the incorrectly merged PodSets after upgrade. Detecting and repairing those, while leaving live bookings undisturbed, has been requested but is not shipped (source: issue-20045.md).

## Merge policy also compares overhead and sidecars; block-mode volumes (pr-20406, pr-19828, pr-17853)

Under `podSetMergePolicy: IdenticalWorkloadSchedulingRequirements`, PodSets merge only when their containers and init containers have equal requests and the other scheduling fields match. Two more fields now take part (in addition to limits-derived requests above):

- **`spec.overhead`.** A Pod's RuntimeClass overhead adds to its requests but was not compared. Repro (issue-20317): a pod group with two Pods requesting 1 CPU each under RuntimeClasses with 100m and 500m overhead reserved 2.6 CPU of quota, but the ProvisioningRequest asked for two Pods of the first PodTemplate (2.2 CPU). PodSets with different overhead now get separate PodTemplates. The RuntimeClass **name** is not compared: pod-group Pods already carry the overhead, node selector and tolerations (all compared), and other integrations build PodSets from a job template that normally has no overhead (the RuntimeClass admission controller sets it only on Pods). `IdenticalPodTemplates` compares whole templates and is unchanged. Picks: pr-20484 (0.21), pr-20483 (0.20) (source: pr-20406.md, pr-20483.md, pr-20484.md).
- **Sidecar-ness of init containers.** Init containers with equal requests but different `restartPolicy: Always` (sidecar) were merged, so one PodSet's Pods got the wrong capacity. Such PodSets now stay separate. Picks: pr-20490 (0.21), pr-20489 (0.20) (source: pr-20489.md, pr-20490.md).
- **Trade-off.** The GKE cluster autoscaler supports only one PodTemplate per ProvisioningRequest, so a Workload whose PodSets now differ gets a request GKE does not support. A ProvisioningRequest created before the fix keeps its PodTemplates; a new one (including a retry) uses the new comparison.
- **Block-mode `volumeClaimTemplates`** (pr-17853, picks pr-20550 (0.21), pr-20552 (0.20)): PodTemplates for workloads using block-mode volume claim templates could fail to be created because `volumeDevices` referenced volumes that are not in the template; the unbacked `volumeDevices` are now dropped from the PodTemplate (source: pr-20550.md, pr-20552.md).

**Still open**: the Job's ProvisioningRequest PodTemplate itself carries no RuntimeClass overhead (issue-20407, pr-20425).

## CapacityBuffer shares the PodTemplate sanitising (pr-20256 pick pr-20685)

The CapacityBuffer admission check builds its PodTemplate with the same fixes as the ProvisioningRequest controller. Before, the template could not be created, so the Workload was not admitted, when a PodSet had a `volumeMount` with no matching volume, an ephemeral container, a container without an image, or a `volumeDevice` not backed by a PersistentVolumeClaim or Ephemeral volume (source: pr-20685.md).

## Parameter sync with what a new request would get (pr-14416; picks pr-20743 / release-0.21, pr-20742 / release-0.20, merged 2026-12-08)

Kueue compares an existing ProvisioningRequest's `spec.parameters` with the parameters a newly created request would carry, and replaces the request when they differ. Two bugs fixed together (source: pr-20742.md, pr-20743.md):

- **Annotation overrides caused a delete/recreate loop.** A Job annotation with the `provreq.kueue.x-k8s.io/` prefix overrides a [[admission-check]] `ProvisioningRequestConfig` parameter. The comparison ignored the override, saw a mismatch on every reconcile, and kept deleting and recreating the request, so the check stayed `Pending`. The comparison now uses the same merged parameters (config plus annotation overrides) a new request is built from.
- **Parameters removed from the config are detected.** If the existing request still carries a parameter that was removed from `ProvisioningRequestConfig`, a **Pending** check gets its request replaced. If the check is already **Ready**, the request is **deleted and not replaced**, so an admitted Workload keeps its admission and no new capacity is requested.

## Related pages

- [[admission-check]] — the general admission-check framework this check plugs into.
- [[cluster-queue]] — declares the check and (via `admissionChecksStrategy`) per-flavor gating.
- [[resource-flavor]] — source of tolerations/nodeSelectors that must flow into the PR.
- [[integration-plain-pod]] — DWS deletion edge case.
- [[integration-kubeflow]] — MPIJob launcher/workers and ProvisioningRequestConfig.
- [[elastic-jobs]] — ProvisioningRequest-backed workload slices.
- [[feature-gates]] — gate lifecycle (AdmissionCheck retries are configuration-controlled, not gated).
