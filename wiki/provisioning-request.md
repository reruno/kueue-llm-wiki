---
type: Feature
title: ProvisioningRequest
description: "ProvisioningRequest is the canonical admission-check that gates admission on node availability. Kueue creates a `ProvisioningRequest` (Cluster Autoscaler API) per Workload; when the autoscaler reports `Provisioned=True`, the check passes and the Workload can be admitted. It is how Kueue interoperates with cluster autoscalers to acquire GPU-class (or otherwise scarce) capacity just-in-time instead of forcing those nodes to sit idle."
tags: [admission-and-scheduling]
sources:
  - id: pkg-controller-admissionchecks-provisioning-controller.go-272f
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/provisioning/controller.go
  - id: apis-kueue-v1beta2-provisioningrequestconfig_types.go-272f
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/provisioningrequestconfig_types.go
  - id: pkg-controller-admissionchecks-provisioning-provisioning.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/provisioning.go
  - id: pkg-controller-admissionchecks-provisioning-controller.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-16514
    resource: https://github.com/kubernetes-sigs/kueue/pull/16514
  - id: pr-16543
    resource: https://github.com/kubernetes-sigs/kueue/pull/16543
  - id: pr-17119
    resource: https://github.com/kubernetes-sigs/kueue/pull/17119
  - id: pr-17359
    resource: https://github.com/kubernetes-sigs/kueue/pull/17359
  - id: pkg-controller-elasticjobs-elastic_job_ungater.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/elasticjobs/elastic_job_ungater.go
  - id: pkg-controller-admissionchecks-provisioning-controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/admissionchecks/provisioning/controller.go
  - id: pr-17855
    resource: https://github.com/kubernetes-sigs/kueue/pull/17855
  - id: pr-20068
    resource: https://github.com/kubernetes-sigs/kueue/pull/20068
  - id: pr-20070
    resource: https://github.com/kubernetes-sigs/kueue/pull/20070
  - id: issue-20045
    resource: https://github.com/kubernetes-sigs/kueue/issues/20045
  - id: pr-21482
    resource: https://github.com/kubernetes-sigs/kueue/pull/21482
  - id: issue-18241
    resource: https://github.com/kubernetes-sigs/kueue/issues/18241
  - id: pr-17859
    resource: https://github.com/kubernetes-sigs/kueue/pull/17859
  - id: issue-18243
    resource: https://github.com/kubernetes-sigs/kueue/issues/18243
  - id: pr-18803
    resource: https://github.com/kubernetes-sigs/kueue/pull/18803
  - id: pr-19633
    resource: https://github.com/kubernetes-sigs/kueue/pull/19633
  - id: pr-13015
    resource: https://github.com/kubernetes-sigs/kueue/pull/13015
  - id: pr-14916
    resource: https://github.com/kubernetes-sigs/kueue/pull/14916
  - id: pr-19694
    resource: https://github.com/kubernetes-sigs/kueue/pull/19694
  - id: issue-19799
    resource: https://github.com/kubernetes-sigs/kueue/issues/19799
  - id: pr-19803
    resource: https://github.com/kubernetes-sigs/kueue/pull/19803
  - id: pr-19712
    resource: https://github.com/kubernetes-sigs/kueue/pull/19712
  - id: pr-20406
    resource: https://github.com/kubernetes-sigs/kueue/pull/20406
  - id: pr-20483
    resource: https://github.com/kubernetes-sigs/kueue/pull/20483
  - id: pr-20484
    resource: https://github.com/kubernetes-sigs/kueue/pull/20484
  - id: pr-20489
    resource: https://github.com/kubernetes-sigs/kueue/pull/20489
  - id: pr-20490
    resource: https://github.com/kubernetes-sigs/kueue/pull/20490
  - id: pr-20550
    resource: https://github.com/kubernetes-sigs/kueue/pull/20550
  - id: pr-20552
    resource: https://github.com/kubernetes-sigs/kueue/pull/20552
  - id: pr-20685
    resource: https://github.com/kubernetes-sigs/kueue/pull/20685
  - id: pr-20742
    resource: https://github.com/kubernetes-sigs/kueue/pull/20742
  - id: pr-20743
    resource: https://github.com/kubernetes-sigs/kueue/pull/20743
  - id: pkg-controller-admissionchecks-provisioning-controller.go-631b
    resource: https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/controller/admissionchecks/provisioning/controller.go
  - id: pkg-util-equality-podset.go-631b
    resource: https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/util/equality/podset.go
  - id: pkg-controller-core-workload_controller.go-631b
    resource: https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/controller/core/workload_controller.go
  - id: pr-10666
    resource: https://github.com/kubernetes-sigs/kueue/pull/10666
  - id: pr-14408
    resource: https://github.com/kubernetes-sigs/kueue/pull/14408
  - id: pkg-controller-admissionchecks-provisioning-controller.go-podsetupdates
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go#L955
  - id: issue-21053
    resource: https://github.com/kubernetes-sigs/kueue/issues/21053
  - id: pr-21054
    resource: https://github.com/kubernetes-sigs/kueue/pull/21054
  - id: pkg-controller-admissionchecks-capacitybuffer-controller.go-name-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/capacitybuffer/controller.go#L736-L744
  - id: pkg-controller-core-workload_controller.go-synccheck-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/core/workload_controller.go#L1340-L1360
  - id: issue-20802
    resource: https://github.com/kubernetes-sigs/kueue/issues/20802
  - id: pr-20980
    resource: https://github.com/kubernetes-sigs/kueue/pull/20980
  - id: pr-21133
    resource: https://github.com/kubernetes-sigs/kueue/pull/21133
  - id: issue-20719
    resource: https://github.com/kubernetes-sigs/kueue/issues/20719
  - id: pkg-controller-admissionchecks-provisioning-controller.go-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/admissionchecks/provisioning/controller.go#L695-L762
  - id: pkg-util-admissioncheck-admissioncheck.go-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/util/admissioncheck/admissioncheck.go#L246-L270
  - id: pr-18627
    resource: https://github.com/kubernetes-sigs/kueue/pull/18627
  - id: pr-19909
    resource: https://github.com/kubernetes-sigs/kueue/pull/19909
  - id: pr-20803
    resource: https://github.com/kubernetes-sigs/kueue/pull/20803
  - id: pkg-controller-admissionchecks-provisioning-controller.go-8b79-sync
    resource: https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/controller/admissionchecks/provisioning/controller.go#L218-L266
generated: { by: kueue-llm-wiki/claude, at: "2026-12-22T09:41:11Z" }
x-code-commit: "8b7997538b68123f0039f339fb33c8833a6cfacb"
---

# ProvisioningRequest

## Controller and API object

Kueue ships a ProvisioningRequest admission-check controller. When a [cluster-queue](cluster-queue.md) declares an [admission-check](admission-check.md) of controller name `kueue.x-k8s.io/provisioning-request`, the controller creates a `ProvisioningRequest` object (from the `autoscaling.x-k8s.io` API group provided by cluster-autoscaler) for each Workload that reaches that check ([issue #2213](https://github.com/kubernetes-sigs/kueue/issues/2213) — illustrates the generated PR shape). The object references a `PodTemplate` built from the Workload's PodSet(s) and names a `provisioningClassName` (e.g. `queued-provisioning.gke.io` for GKE DWS).

The controller names each request `<workload>-<check>-<attempt>` (`ProvisioningRequestName`, [`provisioning.go:64`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/provisioning.go#L64)). It reads the conditions of the newest request and sets the state of the check (`syncCheckStateFromPR`, [`controller.go:847`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go#L847)):

| Condition of the ProvisioningRequest | State of the check |
|---|---|
| `Failed` | `Retry` while the attempt is not more than `retryStrategy.backoffLimitCount`. Else `Rejected` (`retryOrReject`, [`controller.go:909`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go#L909)). |
| `CapacityRevoked` | `Rejected`, if the Workload is active and not finished. The rejection deactivates the Workload, because Cluster Autoscaler already deleted the nodes. |
| `BookingExpired` | The same as `Failed`, but only if the Workload is not admitted yet. An admitted Workload keeps its state. |
| `Provisioned` | `Ready`, with `podSetUpdates` (see below). |
| `Accepted` | `Pending`. The message shows the message of the `Provisioned` condition, for example an ETA. |
| No condition | `Pending`. |

A `Retry` state also sets the requeue time with exponential backoff from `backoffBaseSeconds` to `backoffMaxSeconds`. If the ProvisioningRequestConfig is missing, the check stays `Pending` with the message that the check is not active. If no PodSet requests a managed resource, the check becomes `Ready` without a request.[^pkg-controller-admissionchecks-provisioning-controller.go-272f] Admitted Workloads are an exception. A `Ready` or `Rejected` check of an admitted Workload keeps its state and its latest request when the config is missing or changed. A `CapacityRevoked` condition on that request still rejects the check.[^pkg-controller-admissionchecks-provisioning-controller.go-8b79-sync] See [The check and admitted Workloads](#the-check-and-admitted-workloads-issue-20802).

## ProvisioningRequestConfig

`ProvisioningRequestConfig` (a Kueue CRD) is pointed to by the AdmissionCheck's `spec.parameters`. It carries the `provisioningClassName` and the set of `managedResources` the PR should be created for ([issue #2260](https://github.com/kubernetes-sigs/kueue/issues/2260)):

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

The fields of `ProvisioningRequestConfigSpec` at `272f3f31d`:[^apis-kueue-v1beta2-provisioningrequestconfig_types.go-272f]

| Field | Meaning |
|---|---|
| `provisioningClassName` | The class of the ProvisioningRequest. Required. |
| `parameters` | Parameters for the class (at most 100). A Workload annotation with the prefix `provreq.kueue.x-k8s.io/` overrides a parameter of the same name. |
| `managedResources` | The resources that need provisioning (at most 100). Empty means all resources. |
| `retryStrategy` | `backoffLimitCount` (default 3), `backoffBaseSeconds` (default 60), `backoffMaxSeconds` (default 1800). |
| `podSetUpdates.nodeSelector` | At most 8 entries. Each entry copies a value from `status.provisioningClassDetails` of the request into a node selector of the PodSet. |
| `podSetMergePolicy` | `IdenticalPodTemplates` or `IdenticalWorkloadSchedulingRequirements`. It merges similar PodSets into one PodSet of the request. |

`managedResources` narrows which resources trigger a PR — e.g. for an MPIJob, this avoids creating a PR for the non-GPU launcher replica while still requesting capacity for the GPU workers ([issue #2260](https://github.com/kubernetes-sigs/kueue/issues/2260)).

**How a PodSet matches `managedResources`.** `hasManagedResources` and `requiredPodSets` call `managedPodSetAssignment` for each PodSet with `count > 0`. It uses `admissioncheck.PodUsesResources`. A PodSet matches when one of these names a managed resource: the Pod-level `resources`, a non-zero entry of `ResourceUsage` in the PodSet's `PodSetAssignment`, or the requests or limits of an init container or container.[^pkg-controller-admissionchecks-provisioning-controller.go-354e][^pkg-util-admissioncheck-admissioncheck.go-354e] The `ResourceUsage` check lets a DRA logical resource match. Example: a PodSet gets its device only from a ResourceClaimTemplate, and `deviceClassMappings` charges it as `example.com/gpu`. Before [PR #20829](https://github.com/kubernetes-sigs/kueue/pull/20829), `managedResources: [example.com/gpu]` did not select this PodSet. The check went to `Ready` with "the provisioning request is not needed", and Kueue admitted the Workload without provisioned capacity.[^issue-20719] Because `ResourceUsage` holds the resource names after `resourceTransformations`, a transformed output name also matches. The Pod-level check came first, in PR #19909 (issue #19907). Before it, a PodSet that set a managed `cpu` or `memory` only in the Pod-level `resources` did not match. The check went to `Ready` without a request, and Kueue admitted the Workload before provisioning.[^pr-19909] The CapacityBuffer check uses the same matcher (see [admission-check](admission-check.md)).

## Per-flavor gating via `admissionChecksStrategy`

A CQ that mixes pre-provisioned and autoscaled flavors should only gate admission on a PR for the autoscaled flavor. `admissionChecksStrategy` on the [cluster-queue](cluster-queue.md) expresses this: it lets an admin say "only run the ProvisioningRequest check when this Workload is assigned to flavor X." Without this, on-demand flavors would incur a pointless autoscaler round-trip.

## Tolerations and nodeSelectors flow-through

Tolerations and nodeSelectors declared on a [resource-flavor](resource-flavor.md) must flow into the PR's `PodTemplate`. Otherwise the autoscaler provisions nodes that the resulting Pods cannot schedule onto, and the Job fails ([issue #2572](https://github.com/kubernetes-sigs/kueue/issues/2572)).

More broadly, a check can populate `status.admissionChecks[].podSetUpdates` (correction 2026-10-21: earlier text said `Workload.spec.podSetUpdates`; the field is on `AdmissionCheckState` in the status, source: apis/kueue/v1beta2/workload_types.go) with labels, annotations, tolerations, or node selectors that are merged into the Job's PodTemplate at unsuspend time; ProvisioningRequest uses this mechanism when the request is `Provisioned`. Each PodSet gets the annotations `autoscaling.x-k8s.io/consume-provisioning-request` and `autoscaling.x-k8s.io/provisioning-class-name`. It also gets the node selectors of `podSetUpdates.nodeSelector` in the ProvisioningRequestConfig (`podSetUpdates`, [`controller.go:955`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go#L955)). Kueue does not add a node affinity.[^pkg-controller-admissionchecks-provisioning-controller.go-272f]

## DWS (Dynamic Workload Scheduler) mode

DWS is a GKE mode (`provisioningClassName: queued-provisioning.gke.io`) that reserves GPU capacity ahead of execution. It interacts with Kueue in subtle ways:

- **Plain Pod deletion edge case** — after the PR is provisioned and Kueue ungates the Pod with the provisioning-specific node selectors/annotations, equivalence checks treated the mutated Pod as "no matching Workload" and deleted it ([issue #2213](https://github.com/kubernetes-sigs/kueue/issues/2213)). The fix was to ignore tolerations and nodeSelector changes in the equivalence check once the Workload is admitted.
- **MPIJob launcher vs workers** — DWS only needs capacity for the GPU worker replicas, not the launcher; `managedResources` in ProvisioningRequestConfig is how this is expressed ([issue #2260](https://github.com/kubernetes-sigs/kueue/issues/2260)).

See [integration-plain-pod](integration-plain-pod.md) and [integration-kubeflow](integration-kubeflow.md) for integration-specific notes.

## Interaction with Retry

If the PR cannot be provisioned, the check sets state `Retry`, which evicts and requeues the Workload so it can try a different flavor or wait. The Workload controller evicts a Workload with a `Retry` check also when the Workload is admitted. It skips the eviction when an eviction is already in progress, and for a Parent Workload under Concurrent Admission. A `Rejected` check takes precedence and deactivates the Workload (`reconcileCheckBasedEviction`, [`workload_controller.go:1292`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/controller/core/workload_controller.go#L1292)).[^pkg-controller-core-workload_controller.go-631b] History: before [PR #10666](https://github.com/kubernetes-sigs/kueue/pull/10666), an early return kept an admitted TAS Workload with a `Retry` check and unhealthy nodes admitted for too long ([issue #10660](https://github.com/kubernetes-sigs/kueue/issues/10660)).[^pr-10666] See the `Retry` state on [admission-check](admission-check.md).

## PodTemplate contents are enforced by Kueue

The controller computes a deterministic PodTemplate name (`ppt-<workload>-<check>-<attempt>-<podset>`) in the tenant's namespace. It used to reference an already existing PodTemplate at that name **verbatim** in the generated `ProvisioningRequest`, so a user able to write PodTemplates could pre-create one with unrelated resource requests and decouple what Cluster Autoscaler provisions from what Kueue quota-checked. Now the controller is the sole authority on contents[^pr-13015] (backports [PR #16070](https://github.com/kubernetes-sigs/kueue/pull/16070), [PR #16072](https://github.com/kubernetes-sigs/kueue/pull/16072)):

- `createPodTemplate` is split into a pure `buildPodTemplate` (deep-copies the PodSet template because `podset.Merge` mutates in place).
- On reconcile: **create** when absent; **skip** when `podTemplateMatches` is true ([`controller.go:521`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/controller/admissionchecks/provisioning/controller.go#L521)); **replace** (delete then create) when a pre-existing object differs. Replace rather than Retry avoids blocking re-admission after preemption when attempt 1 collides with a leftover template from a prior flavor. A recreate racing the still-finalizing delete returns the error and controller-runtime retries with backoff; no admission-check Retry is involved.
- `podTemplateMatches` needs two conditions. First, `equality.CompareProvisioningPodTemplates` must be true: it compares the node selector and the affinity, then calls `ComparePodTemplate`, also with the API defaults applied to the desired template ([`podset.go:79`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/util/equality/podset.go#L79)). Second, the existing template must have no controller owner, or the Workload must control it. Thus, Kueue replaces a template that another controller owns, also when its contents match.[^pkg-controller-admissionchecks-provisioning-controller.go-631b][^pkg-util-equality-podset.go-631b]
- The content comparison is the trust boundary. A label check alone is not, because a tenant who can write PodTemplates can forge labels.
- Gated by `EnforceProvisioningPodTemplateContents` (Beta, on by default since v0.20; [`kube_features.go:1527`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/features/kube_features.go#L1527)); with the gate off, Kueue reuses the divergent PodTemplate. Renamed from `RetryProvisioningDueInconsistentPodTemplate` before release. Out of scope: ProvisioningRequest name squatting and post-creation tampering.

## Name truncation and the attempt suffix

`ProvisioningRequestName` hashed the full name including the attempt number while `getAttemptRegex` hashed only the workload+check prefix, so a long name produced two hashes. `matchesWorkloadAndCheck` missed the object, `deleteUnusedProvisioningRequests` deleted it and `syncOwnedProvisionRequest` recreated it in an endless loop. The stable prefix is now truncated first (reserving room for an int32 attempt) and the attempt appended afterwards, keeping the final name within 253 characters; short names like `wl-check-1` are unchanged. Objects named under the old scheme will not match after upgrade (they were already looping)[^pr-14916] (backports [PR #15466](https://github.com/kubernetes-sigs/kueue/pull/15466), [PR #15467](https://github.com/kubernetes-sigs/kueue/pull/15467)).

## Elastic jobs

Elastic Jobs with a ProvisioningRequest check rely on per-pod (not per-template) lifetime of the `consume-provisioning-request` / `provisioning-class-name` identity annotations, so GKE's node-selector injection for `queued-provisioning.gke.io` stays scoped to the current request across scale-ups; [KEP-14615](https://github.com/kubernetes-sigs/kueue/tree/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/keps/14615-elastic-jobs-provisioning-request-scope) documents this constraint. [PR #14616](https://github.com/kubernetes-sigs/kueue/pull/14616) added the KEP and closed [issue #14615](https://github.com/kubernetes-sigs/kueue/issues/14615).

**Both annotations travel together**[^pr-16514] (backport [PR #16543](https://github.com/kubernetes-sigs/kueue/pull/16543), shipped v0.20.1; gate `ElasticJobsViaWorkloadSlicesForProvisioningRequests`, Alpha). Pods created before the job template was stamped, such as those of the first ProvisioningRequest-backed slice in a chain, used to be ungated with `consume-provisioning-request` but **without** `provisioning-class-name`. GKE's provisioning-request mutator warns (`"autoscaling.x-k8s.io/provisioning-class-name" annotation should be populated`) and then applies queued-provisioning semantics anyway. It injects the node selector `autoscaling.gke.io/provisioning-request=<id>`, which is immutable, plus the `cloud.google.com/gke-queued` toleration. With `best-effort-atomic-scale-up.autoscaling.x-k8s.io` and existing capacity (`Provisioned=True`, reason `CapacityIsFound`), no node carries that label. The cluster autoscaler also ignores consume-annotated Pods for normal scale-up, so the Pod stays Unschedulable forever while Kueue reports the Workload admitted. When the class annotation is present, the mutator is class-aware and leaves atomic and check-capacity Pods alone. The elastic ungater's `admissionUpdateForPodSet` now copies **all** `PodSetUpdates` annotations (and node selectors) for the PodSet onto each gated Pod. Only the consume annotation is checked as the Pod's immutable identity. See [elastic-jobs](elastic-jobs.md).

**A replaced admitted slice keeps requests with a live booking**[^pr-17119] (backport [PR #17359](https://github.com/kubernetes-sigs/kueue/pull/17359)/0.20; shipped in v0.20.3 according to [`CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/CHANGELOG/CHANGELOG-0.20.md); same gate). Because Pods stay bound to their slice's request, deleting the request when a scale-up replaced the slice left Pods whose nodes were still booting `Pending` (the autoscaler reports `MissingProvisioningRequest` / `IgnoredInScaleUp`). The controller now keeps, for a Workload finished as `WorkloadSliceReplaced` that was `Admitted`, the requests that are `Provisioned` and not `Failed`/`BookingExpired`/`CapacityRevoked` (`determineProvisioningRequestsToKeep`, `hasLiveBooking` in `pkg/controller/admissionchecks/provisioning/controller.go`). The status change that ends the booking re-triggers reconcile through the owner watch, which then deletes the request. A slice replaced before admission, or any slice with the gate off, still loses its requests at once, because the next request is sized as an increment over the last admitted slice and keeping them would double-book capacity. Details: [elastic-jobs: A replaced slice keeps ProvisioningRequests whose booking is still live](elastic-jobs.md#a-replaced-slice-keeps-provisioningrequests-whose-booking-is-still-live).

## PodTemplate sanitising: ephemeral containers and missing images

`buildPodTemplate` (works on a deep copy; the Workload is unchanged; neither fix is feature gated because they only affect templates the API server would reject; stuck Workloads recover on the next reconcile, no Workload is recreated, including elastic slices):

- **Ephemeral containers are dropped (pr-17855).** The Pod integration copies the whole Pod spec, including `ephemeralContainers`, into the PodSet (a group member gets one via `kubectl debug` before the Workload is created, or a gated single Pod without quota reservation gets one and a later change rebuilds the Workload). The API server rejected the PodTemplate (`template.spec.ephemeralContainers: Forbidden`), no ProvisioningRequest was created and the Workload stayed pending. Ephemeral containers cannot set resources, so provisioned capacity is unchanged. Not fixed by changing the Pod integration, since `ComparePodTemplate` ignores ephemeral containers and existing Workloads would never be rebuilt[^pr-17855][^issue-18241].
- **Missing container images get a placeholder (pr-17859).** A container or init container with no image (KubeRay head autoscaler sidecar, RayJob `SidecarMode` submitter; the Ray integration mirrors sidecars KubeRay injects) made the API server reject the template (`template.spec.containers[N].image: Required value`) and the admission check stayed `Pending`. Every empty image is now set to `kueue.x-k8s.io/placeholder-image:placeholder` in the template copy (the tag keeps `imagePullPolicy` from defaulting to `Always`). The placeholder is never pulled: Cluster Autoscaler `check-capacity` and `best-effort-atomic-scale-up` evaluate Pods in memory and KubeRay creates the real Pod. Quota was never affected since sidecar resources were already counted. Backported to release-0.19 and release-0.20 (pr-18879, pr-18839). Residual risk: an admission policy that matches PodTemplates[^pr-17859][^issue-18243].

## Name truncation must not end in a dot (pr-18803)

`limitObjectNameWithReservedSuffix` (ProvisioningRequest and PodTemplate names) now cuts with `utilstrings.TruncateNamePrefix`, which drops a trailing `.` after truncation; a cut ending in `.` produced `.-<hash>`, which is not a valid DNS subdomain and failed with HTTP 422[^pr-18803].

## RBAC: `provisioningrequests/finalizers` (pr-19633)

After quota reservation the provisioning controller creates a ProvisioningRequest and its companion PodTemplate, then **moves the controller owner reference of the PodTemplate from the Workload to the ProvisioningRequest** (`controllerutil.SetControllerReference`, which sets `blockOwnerDeletion: true`) so old PodTemplates are garbage-collected on retry or deletion. With `OwnerReferencesPermissionEnforcement` enabled (OpenShift default), kube-apiserver demands `update` on `provisioningrequests/finalizers` and rejected the PodTemplate update with 403. The manager role (kubebuilder markers, `config/` and Helm) now grants `get`, `update` on `provisioningrequests/finalizers` in `autoscaling.x-k8s.io`; an integration test runs the manager with that plugin enabled. Backports: pr-19650 (release-0.20), pr-19651 (release-0.19)[^pr-19633].

## PodTemplate comparison ignores API defaults (pr-19694, fixes issue-19757)

`syncPodTemplate` (CapacityBuffer) compared the PodTemplate built from the Workload with the stored object. The API server defaults container fields such as `imagePullPolicy`, so a template Kueue had just created looked divergent and was deleted and recreated on the next reconcile. CapacityBuffer and ProvisioningRequest now share `CompareProvisioningPodTemplates`: it checks node selector and affinity, then applies the PodTemplate API defaults to a copy of the desired template before comparing containers. An owned template that differs only by defaults is kept (same UID); a template left over from another flavor is still replaced. **Known limitation ([issue #19799](https://github.com/kubernetes-sigs/kueue/issues/19799)):** the comparison can keep a PodTemplate whose `volumes` differ[^pr-19694][^issue-19799].

## PodTemplate ownership transfer survives informer-cache lag (pr-19803, fixes issue-19774)

After creating the ProvisioningRequest, `syncProvisionRequestsPodTemplates` moves the PodTemplate's controller owner from the Workload to the ProvisioningRequest. It used to look the PodTemplate up in the informer cache and ignore NotFound, and nothing re-triggered a reconcile because PodTemplates were not watched, so the template could stay owned by the Workload and outlive its ProvisioningRequest. Now `ensurePodTemplates` **returns** the PodTemplates that it creates or selects, and `createProvisioningRequest` returns the new request. `syncOwnedProvisionRequest` gives these objects to `transferPodTemplateOwnership` ([`controller.go:335-349`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go#L335-L349), [`controller.go:652`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go#L652)). (Correction 2026-12-14: earlier text said that `createProvisioningRequest` returns the PodTemplates.) An earlier revision of the PR also added `.Owns(&corev1.PodTemplate{})`. The merged code does not watch PodTemplates: `SetupWithManager` owns only `ProvisioningRequest` objects ([`controller.go:1206`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go#L1206)). (Correction 2026-12-09: earlier text said that the controller watches PodTemplates.)[^pr-19803][^pr-19712][^pkg-controller-admissionchecks-provisioning-controller.go-a3b8]

## `IdenticalWorkloadSchedulingRequirements` merge compares limits-derived requests (pr-18627)

With `ProvisioningRequestConfig.spec.podSetMergePolicy: IdenticalWorkloadSchedulingRequirements`, PodSets with identical scheduling requirements are merged into one ProvisioningRequest PodSet. The merge compared only explicit container requests. A resource set **only in container limits** (typically a GPU, where Kubernetes derives the request from the limit) was ignored, so two PodSets with equal explicit requests but a GPU in only one PodSet's limits were wrongly merged and the autoscaler was asked for the wrong capacity. The controller now takes requests from limits (via `utilresource`) before comparing, so such PodSets stay separate and the ProvisioningRequest gets one PodTemplate each. This matters because some cluster autoscalers accept only one PodTemplate per ProvisioningRequest. Backported to release-0.21 (pr-20068) and release-0.20 (pr-20070); the release-0.20 pick differs only in imports[^pr-18627][^pr-20068][^pr-20070].

**Known limitation ([issue #20045](https://github.com/kubernetes-sigs/kueue/issues/20045)):** the fix only affects requests created after it. A *pending* ProvisioningRequest created by an older Kueue is reused on reconcile and keeps the incorrectly merged PodSets after upgrade. The issue asks Kueue to find and repair these requests, and to keep live bookings[^issue-20045]. The same gap applies after the later merge changes for sidecars and Pod overhead (PR #19828, PR #20406), because the spec of a ProvisioningRequest is immutable. PR #21482 proposes a fix: when a `podSetMergePolicy` is set, recreate an in-progress request with the same name if its PodSets differ from a new merge[^pr-21482].

## Merge policy also compares overhead and sidecars; block-mode volumes (pr-20406, pr-19828, pr-17853)

Under `podSetMergePolicy: IdenticalWorkloadSchedulingRequirements`, PodSets merge only when their containers and init containers have equal requests and the other scheduling fields match. Two more fields now take part (in addition to limits-derived requests above):

- **`spec.overhead`.** A Pod's RuntimeClass overhead adds to its requests but was not compared. Repro (issue-20317): a pod group with two Pods requesting 1 CPU each under RuntimeClasses with 100m and 500m overhead reserved 2.6 CPU of quota, but the ProvisioningRequest asked for two Pods of the first PodTemplate (2.2 CPU). PodSets with different overhead now get separate PodTemplates. The RuntimeClass **name** is not compared: pod-group Pods already carry the overhead, node selector and tolerations (all compared), and other integrations build PodSets from a job template that normally has no overhead (the RuntimeClass admission controller sets it only on Pods). `IdenticalPodTemplates` compares whole templates and is unchanged. Picks: pr-20484 (0.21), pr-20483 (0.20)[^pr-20406][^pr-20483][^pr-20484].
- **Sidecar-ness of init containers.** Init containers with equal requests but different `restartPolicy: Always` (sidecar) were merged, so one PodSet's Pods got the wrong capacity. Such PodSets now stay separate. Picks: pr-20490 (0.21), pr-20489 (0.20)[^pr-20489][^pr-20490].
- **Trade-off.** The GKE cluster autoscaler supports only one PodTemplate per ProvisioningRequest, so a Workload whose PodSets now differ gets a request GKE does not support. A ProvisioningRequest created before the fix keeps its PodTemplates; a new one (including a retry) uses the new comparison.
- **Block-mode `volumeClaimTemplates`** (pr-17853, picks pr-20550 (0.21), pr-20552 (0.20)): PodTemplates for workloads using block-mode volume claim templates could fail to be created because `volumeDevices` referenced volumes that are not in the template; the unbacked `volumeDevices` are now dropped from the PodTemplate[^pr-20550][^pr-20552].

**Known limitation ([issue #20407](https://github.com/kubernetes-sigs/kueue/issues/20407)):** the ProvisioningRequest PodTemplate of a Job has no RuntimeClass overhead. [PR #20425](https://github.com/kubernetes-sigs/kueue/pull/20425) proposes a fix.

## CapacityBuffer shares the PodTemplate sanitising (pr-20256 pick pr-20685)

The CapacityBuffer admission check makes its PodTemplate with the same fixes as the ProvisioningRequest controller[^pr-20685]. Before, Kueue could not create the template in these cases, so it did not admit the Workload:

- A PodSet had a `volumeMount` with no matching volume.
- A PodSet had an ephemeral container.
- A PodSet had a container without an image.
- A PodSet had a `volumeDevice` that a PersistentVolumeClaim or an Ephemeral volume did not back.

## CapacityBuffer names drop a trailing dot (pr-21054, fixes issue-21053)

`CapacityBufferName` cuts a long `<workload>-<check>-<podset>` name to 247 bytes and adds `-<hash>`. The CapacityBuffer and its PodTemplate use this name. If the cut ended on a `.`, the name contained `.-`, which is not a valid DNS subdomain. The API server rejected both objects with HTTP 422, and the check stayed `Pending` until the config timeout[^issue-21053]. Now the function uses `utilstrings.TruncateNamePrefix`, which removes trailing `.` characters, as the ProvisioningRequest names do since PR #18803. It keeps a trailing `-`, because the name is valid and a trim would rename existing objects[^pr-21054][^pkg-controller-admissionchecks-capacitybuffer-controller.go-name-a3b8]. Backport: PR #21133 (release-0.21)[^pr-21133].

## The check and admitted Workloads (issue-20802)

When a ProvisioningRequest AdmissionCheck is added to a ClusterQueue, `reconcileSyncAdmissionChecks` adds the check as `Pending` to each Workload of the ClusterQueue, also to admitted Workloads[^pkg-controller-core-workload_controller.go-synccheck-a3b8]. The provisioning controller handles admitted Workloads in a different way:[^pkg-controller-admissionchecks-provisioning-controller.go-8b79-sync]

- A `Pending` check of an admitted Workload without a ProvisioningRequest becomes `Ready` with the message "the workload was admitted before the check was added". Kueue does not create a request. If the Workload uses no managed resource, the check becomes `Ready` with "the provisioning request is not needed".
- A `Ready` or `Rejected` check of an admitted Workload keeps its latest ProvisioningRequest when the ProvisioningRequestConfig is missing or changed (`isSettledCheckOfAdmittedWorkload`, `activeOrLastPRForChecks`). A `Ready` check stays `Ready`.
- The check still follows the kept request. `CapacityRevoked=True` on that request sets the check to `Rejected`, and the Workload controller deactivates the Workload.

The CapacityBuffer check handles admitted Workloads in the same way. History: before [PR #20803](https://github.com/kubernetes-sigs/kueue/pull/20803), the controller created a ProvisioningRequest for each admitted Workload when the check was added. A failed request then evicted or deactivated the running Workload. Also, a missing config set the `Ready` check back to `Pending` with "the check is not active", and the controller deleted the request.[^issue-20802][^pr-20803]

## Parameter sync with what a new request would get (pr-14416; picks pr-20743 / release-0.21, pr-20742 / release-0.20)

Kueue compares the `spec.parameters` of an existing ProvisioningRequest with the parameters that a new request would get. If they are different, Kueue replaces the request. The fix corrects two bugs[^pr-20742][^pr-20743]:

- **Annotation overrides caused a delete and recreate loop.** A Job annotation with the `provreq.kueue.x-k8s.io/` prefix overrides a parameter of the `ProvisioningRequestConfig` of the [AdmissionCheck](admission-check.md). The comparison ignored the override. Thus, it found a difference on each reconcile, and it deleted and created the request again and again. The check stayed `Pending`. Now the comparison uses the same merged parameters (config plus annotation overrides) that Kueue uses to make a new request.
- **Kueue finds parameters removed from the config.** The existing request can still have a parameter that was removed from `ProvisioningRequestConfig`. If the check is **Pending**, Kueue replaces the request. If the check is already **Ready** and the Workload is not admitted yet, Kueue **deletes the request and does not replace it**. Kueue does not ask for new capacity. If the check is **Ready** and the Workload is admitted, Kueue keeps the request (since PR #20803; see [The check and admitted Workloads](#the-check-and-admitted-workloads-issue-20802)).[^pkg-controller-admissionchecks-provisioning-controller.go-8b79-sync]

## Code map

All links are at commit `a3b839e52`.

| Type or function | What it does | Location |
|---|---|---|
| `Controller.Reconcile` | Entry point for each Workload. A Parent Workload under ConcurrentAdmission skips; its Variants own the requests. | [`controller.go:135`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go#L135) |
| `activeOrLastPRForChecks` | Finds the newest request for each check. | [`controller.go:216`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go#L216) |
| `deleteUnusedProvisioningRequests` | Deletes the requests that no check uses. | [`controller.go:251`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go#L251) |
| `syncOwnedProvisionRequest` | Creates the next request and its PodTemplates. | [`controller.go:310`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go#L310) |
| `ensurePodTemplate`, `buildPodTemplate` | Builds the PodTemplate `ppt-<request>-<podset>` from the PodSet. | [`controller.go:465`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go#L465), [`controller.go:555`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go#L555) |
| `syncProvisionRequestsPodTemplates` | Moves the PodTemplate owner from the Workload to the request. | [`controller.go:629`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go#L629) |
| `reqIsNeeded`, `hasManagedResources` | Decide if the Workload needs a request. | [`controller.go:682`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go#L682), [`controller.go:695`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go#L695) |
| `syncCheckStates`, `syncCheckStateFromPR`, `retryOrReject` | Write the check states. | [`controller.go:754`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go#L754), [`controller.go:847`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go#L847), [`controller.go:909`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go#L909) |
| `podSetUpdates`, `podTemplateUnchanged` | Builds the annotations and node selectors for `Ready`. | [`controller.go:955`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go#L955), [`controller.go:1037`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go#L1037) |
| `mergePodSets`, `canMergePodSets` | Apply `podSetMergePolicy`. | [`controller.go:1289`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go#L1289), [`controller.go:1426`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go#L1426) |
| `ProvisioningRequestName`, `getAttempt`, `provReqParameters` | Naming, attempt parsing, parameter overrides. | [`provisioning.go:64`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/provisioning.go#L64), [`provisioning.go:85`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/provisioning.go#L85), [`provisioning.go:125`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/provisioning.go#L125) |
| `acReconciler.Reconcile` | Sets the `Active` condition of the AdmissionCheck, or `BadParametersRef`. | [`admissioncheck_reconciler.go:38`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/admissioncheck_reconciler.go#L38) |
| Indexes | `RequestsOwnedByWorkloadKey`, `AdmissionCheckUsingConfigKey`. | [`indexer.go:34`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/indexer.go#L34) |

Sources of the code map.[^pkg-controller-admissionchecks-provisioning-controller.go-a3b8][^pkg-controller-admissionchecks-provisioning-provisioning.go-a3b8]

## Every merged PodSet gets the PodSetUpdate (pr-14408)

With `podSetMergePolicy` set, `mergePodSets` puts the equivalent PodSets in one PodTemplate of the ProvisioningRequest, under the name of the first PodSet. Before pr-14408, `podSetUpdates` gave an update only to the PodSet that each PodTemplate is named after. The job framework finds updates by exact PodSet name, so the Pods of the other merged PodSets started without the ProvisioningRequest annotations and without the configured node selector. They could run on nodes outside the provisioned capacity.[^pr-14408] Backport: PR #20980 (release-0.21)[^pr-20980].

Now `podSetUpdates` merges the PodSets again when the request is provisioned, because the request does not record the groups. Rules:[^pkg-controller-admissionchecks-provisioning-controller.go-podsetupdates]

1. Without `podSetMergePolicy`, it does not merge again. Each PodSet that a PodTemplate is named after gets the update, as before.
2. A group is trusted only when it has two or more PodSets, its count is the count in the request, and `podTemplateUnchanged` finds that the stored PodTemplate is still the one that the group gets. This catches a change of `podSetMergePolicy`, or of the node labels of a flavor. If the stored PodTemplate is gone, the group is not trusted.
3. If a group is not trusted, only the PodSet that the PodTemplate is named after gets the update.
4. A permanent merge error, for example a flavor that now conflicts with a PodSet, is logged, and Kueue falls back to rule 3. Other errors, for example a failed read of a flavor, a PodTemplate or the slices, return an error, and the check stays pending.
5. With `ElasticJobsViaWorkloadSlicesForProvisioningRequests` (Alpha, off), the request of an elastic slice covers only the increase over the latest admitted slice. If that slice is not the one in `kueue.x-k8s.io/workload-slice-replacement-for` (for example, `objectRetentionPolicies` deleted it), Kueue does not merge again.[^pr-14408]

The merge policy also keeps PodSets that need different capacity apart (limits-only GPUs, native sidecars, Pod overhead), so a PodSet cannot get the update of a request for smaller Pods. See the sections above.

## Related pages

- [admission-check](admission-check.md) — the general admission-check framework this check plugs into.
- [cluster-queue](cluster-queue.md) — declares the check and (via `admissionChecksStrategy`) per-flavor gating.
- [resource-flavor](resource-flavor.md) — source of tolerations/nodeSelectors that must flow into the PR.
- [integration-plain-pod](integration-plain-pod.md) — DWS deletion edge case.
- [integration-kubeflow](integration-kubeflow.md) — MPIJob launcher/workers and ProvisioningRequestConfig.
- [elastic-jobs](elastic-jobs.md) — ProvisioningRequest-backed workload slices.
- [feature-gates](feature-gates.md) — gate lifecycle (AdmissionCheck retries are configuration-controlled, not gated).

[^pr-13015]: [PR #13015](https://github.com/kubernetes-sigs/kueue/pull/13015)
[^issue-20719]: [issue #20719](https://github.com/kubernetes-sigs/kueue/issues/20719)
[^pr-19909]: [PR #19909](https://github.com/kubernetes-sigs/kueue/pull/19909)
[^pkg-controller-admissionchecks-provisioning-controller.go-354e]: [`pkg/controller/admissionchecks/provisioning/controller.go` L695-L762](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/admissionchecks/provisioning/controller.go#L695-L762)
[^pkg-util-admissioncheck-admissioncheck.go-354e]: [`pkg/util/admissioncheck/admissioncheck.go` L246-L270](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/util/admissioncheck/admissioncheck.go#L246-L270)
[^pr-14916]: [PR #14916](https://github.com/kubernetes-sigs/kueue/pull/14916)
[^pr-16514]: [PR #16514](https://github.com/kubernetes-sigs/kueue/pull/16514)
[^pr-17119]: [PR #17119](https://github.com/kubernetes-sigs/kueue/pull/17119)
[^pr-17855]: [PR #17855](https://github.com/kubernetes-sigs/kueue/pull/17855)
[^issue-18241]: [issue #18241](https://github.com/kubernetes-sigs/kueue/issues/18241)
[^pr-17859]: [PR #17859](https://github.com/kubernetes-sigs/kueue/pull/17859)
[^issue-18243]: [issue #18243](https://github.com/kubernetes-sigs/kueue/issues/18243)
[^pr-18803]: [PR #18803](https://github.com/kubernetes-sigs/kueue/pull/18803)
[^pr-19633]: [PR #19633](https://github.com/kubernetes-sigs/kueue/pull/19633)
[^pr-19694]: [PR #19694](https://github.com/kubernetes-sigs/kueue/pull/19694)
[^issue-19799]: [issue #19799](https://github.com/kubernetes-sigs/kueue/issues/19799)
[^pr-19803]: [PR #19803](https://github.com/kubernetes-sigs/kueue/pull/19803)
[^pr-19712]: [PR #19712](https://github.com/kubernetes-sigs/kueue/pull/19712)
[^pr-18627]: [PR #18627](https://github.com/kubernetes-sigs/kueue/pull/18627)
[^pr-20068]: [PR #20068](https://github.com/kubernetes-sigs/kueue/pull/20068)
[^pr-20070]: [PR #20070](https://github.com/kubernetes-sigs/kueue/pull/20070)
[^issue-20045]: [issue #20045](https://github.com/kubernetes-sigs/kueue/issues/20045)
[^pr-21482]: [PR #21482](https://github.com/kubernetes-sigs/kueue/pull/21482)
[^pr-20406]: [PR #20406](https://github.com/kubernetes-sigs/kueue/pull/20406)
[^pr-20483]: [PR #20483](https://github.com/kubernetes-sigs/kueue/pull/20483)
[^pr-20484]: [PR #20484](https://github.com/kubernetes-sigs/kueue/pull/20484)
[^pr-20489]: [PR #20489](https://github.com/kubernetes-sigs/kueue/pull/20489)
[^pr-20490]: [PR #20490](https://github.com/kubernetes-sigs/kueue/pull/20490)
[^pr-20550]: [PR #20550](https://github.com/kubernetes-sigs/kueue/pull/20550)
[^pr-20552]: [PR #20552](https://github.com/kubernetes-sigs/kueue/pull/20552)
[^pr-20685]: [PR #20685](https://github.com/kubernetes-sigs/kueue/pull/20685)
[^pr-20742]: [PR #20742](https://github.com/kubernetes-sigs/kueue/pull/20742)
[^pr-20743]: [PR #20743](https://github.com/kubernetes-sigs/kueue/pull/20743)
[^pkg-controller-admissionchecks-provisioning-controller.go-272f]: [`pkg/controller/admissionchecks/provisioning/controller.go` at `272f3f31d`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/provisioning/controller.go)
[^apis-kueue-v1beta2-provisioningrequestconfig_types.go-272f]: [`apis/kueue/v1beta2/provisioningrequestconfig_types.go` at `272f3f31d`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/provisioningrequestconfig_types.go)
[^pkg-controller-admissionchecks-provisioning-provisioning.go-a3b8]: [`pkg/controller/admissionchecks/provisioning/provisioning.go` at `a3b839e52`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/provisioning.go)
[^pkg-controller-admissionchecks-provisioning-controller.go-a3b8]: [`pkg/controller/admissionchecks/provisioning/controller.go` at `a3b839e52`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go)
[^pkg-controller-admissionchecks-provisioning-controller.go-631b]: [`pkg/controller/admissionchecks/provisioning/controller.go` at `631bb41e4`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/controller/admissionchecks/provisioning/controller.go)
[^pkg-util-equality-podset.go-631b]: [`pkg/util/equality/podset.go` at `631bb41e4`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/util/equality/podset.go)
[^pkg-controller-core-workload_controller.go-631b]: [`pkg/controller/core/workload_controller.go` at `631bb41e4`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/controller/core/workload_controller.go)
[^pr-10666]: [PR #10666](https://github.com/kubernetes-sigs/kueue/pull/10666)
[^pr-14408]: [PR #14408](https://github.com/kubernetes-sigs/kueue/pull/14408)
[^pkg-controller-admissionchecks-provisioning-controller.go-podsetupdates]: [`pkg/controller/admissionchecks/provisioning/controller.go#L955`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/provisioning/controller.go#L955)
[^issue-21053]: [Issue #21053](https://github.com/kubernetes-sigs/kueue/issues/21053)
[^pr-21054]: [PR #21054](https://github.com/kubernetes-sigs/kueue/pull/21054)
[^pkg-controller-admissionchecks-capacitybuffer-controller.go-name-a3b8]: [`pkg/controller/admissionchecks/capacitybuffer/controller.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/capacitybuffer/controller.go#L736-L744)
[^pkg-controller-core-workload_controller.go-synccheck-a3b8]: [`pkg/controller/core/workload_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/core/workload_controller.go#L1340-L1360)
[^issue-20802]: [Issue #20802](https://github.com/kubernetes-sigs/kueue/issues/20802)
[^pr-20980]: [PR #20980](https://github.com/kubernetes-sigs/kueue/pull/20980)
[^pr-21133]: [PR #21133](https://github.com/kubernetes-sigs/kueue/pull/21133)
[^pr-20803]: [PR #20803](https://github.com/kubernetes-sigs/kueue/pull/20803)
[^pkg-controller-admissionchecks-provisioning-controller.go-8b79-sync]: [`pkg/controller/admissionchecks/provisioning/controller.go` L218-L266](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/controller/admissionchecks/provisioning/controller.go#L218-L266) and [L866-L915](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/controller/admissionchecks/provisioning/controller.go#L866-L915)
