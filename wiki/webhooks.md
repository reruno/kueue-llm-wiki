---
type: Concept
title: Webhooks
description: "The validating and mutating admission webhooks of Kueue: the webhooks of the Kueue CRDs, the shared defaulting and validation of the job integrations, how disabled integrations get a no-op webhook, and the validation history."
tags: [operator-tooling]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-13375
    resource: https://github.com/kubernetes-sigs/kueue/pull/13375
  - id: pr-16972
    resource: https://github.com/kubernetes-sigs/kueue/pull/16972
  - id: pr-16973
    resource: https://github.com/kubernetes-sigs/kueue/pull/16973
  - id: pr-16705
    resource: https://github.com/kubernetes-sigs/kueue/pull/16705
  - id: pr-16710
    resource: https://github.com/kubernetes-sigs/kueue/pull/16710
  - id: pr-17060
    resource: https://github.com/kubernetes-sigs/kueue/pull/17060
  - id: pr-13996
    resource: https://github.com/kubernetes-sigs/kueue/pull/13996
  - id: pr-16779
    resource: https://github.com/kubernetes-sigs/kueue/pull/16779
  - id: pkg-controller-jobframework-defaults.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/defaults.go
  - id: pr-17090
    resource: https://github.com/kubernetes-sigs/kueue/pull/17090
  - id: pr-17201
    resource: https://github.com/kubernetes-sigs/kueue/pull/17201
  - id: pr-17202
    resource: https://github.com/kubernetes-sigs/kueue/pull/17202
  - id: issue-13991
    resource: https://github.com/kubernetes-sigs/kueue/issues/13991
  - id: pr-17147
    resource: https://github.com/kubernetes-sigs/kueue/pull/17147
  - id: pkg-webhooks-workload_webhook.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/webhooks/workload_webhook.go
  - id: pr-18021
    resource: https://github.com/kubernetes-sigs/kueue/pull/18021
  - id: pr-18218
    resource: https://github.com/kubernetes-sigs/kueue/pull/18218
  - id: pr-18250
    resource: https://github.com/kubernetes-sigs/kueue/pull/18250
  - id: pr-18591
    resource: https://github.com/kubernetes-sigs/kueue/pull/18591
  - id: pr-18287
    resource: https://github.com/kubernetes-sigs/kueue/pull/18287
  - id: pr-18568
    resource: https://github.com/kubernetes-sigs/kueue/pull/18568
  - id: pr-18569
    resource: https://github.com/kubernetes-sigs/kueue/pull/18569
  - id: pr-18613
    resource: https://github.com/kubernetes-sigs/kueue/pull/18613
  - id: pr-18038
    resource: https://github.com/kubernetes-sigs/kueue/pull/18038
  - id: pr-18803
    resource: https://github.com/kubernetes-sigs/kueue/pull/18803
  - id: pkg-webhooks-webhooks.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/webhooks/webhooks.go
  - id: pkg-controller-jobs-job-job_webhook.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/job/job_webhook.go
  - id: pkg-controller-jobframework-tas-tas_validation.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/tas/tas_validation.go
  - id: pkg-controller-jobframework-setup.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/setup.go
  - id: issue-21086
    resource: https://github.com/kubernetes-sigs/kueue/issues/21086
  - id: pkg-webhooks-workload_webhook.go-tolerations-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/webhooks/workload_webhook.go#L335-L376
  - id: pkg-controller-jobframework-defaults.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/defaults.go#L35-L58
  - id: pkg-controller-jobframework-base_webhook.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/base_webhook.go#L79-L117
  - id: pkg-controller-jobs-trainjob-trainjob_webhook.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/trainjob/trainjob_webhook.go#L82-L93
  - id: pkg-controller-jobs-pod-pod_webhook.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/pod/pod_webhook.go#L110-L209
  - id: pkg-controller-jobs-deployment-deployment_webhook.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/deployment/deployment_webhook.go#L75-L158
  - id: pkg-controller-jobframework-validation.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/validation.go#L481-L489
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T16:07:29Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Webhooks

## Scope

Webhooks run on:

- **Kueue CRDs**. `webhooks.Setup` (`pkg/webhooks/webhooks.go`) registers webhooks for Workload, ResourceFlavor, ClusterQueue, Cohort and LocalQueue. The LocalQueue registration has no defaulter and no validator. AdmissionCheck and Topology have no webhook at this commit; their CRDs use CEL rules (for example, `spec.controllerName` of an AdmissionCheck is immutable).[^pkg-webhooks-webhooks.go] The original request was [issue #171](https://github.com/kubernetes-sigs/kueue/issues/171) ("Add webhook for APIs defaulting and validation"). [Issue #1218](https://github.com/kubernetes-sigs/kueue/issues/1218) asked for an AdmissionCheck webhook and is closed.
- **Integration types**: batch/v1 Job, JobSet, RayJob, the Kubeflow jobs and the other job types in [integrations](integrations.md). Each integration's mutating webhook:
  - Suspends the job on create when Kueue manages it: the job has a queue-name label, or `manageJobsWithoutQueueName` is true. The namespace must also match `managedJobsNamespaceSelector`.[^pkg-controller-jobframework-defaults.go-0d9e] The serving types (Deployment, StatefulSet, LeaderWorkerSet, DisaggregatedSet) do not suspend the object. They mark the Pod template, and the Pod webhook gates each Pod.
  - Defaults the queue-name (from a `default` LocalQueue), WorkloadPriorityClass and `managedBy`. (The Workload itself, and [resource-flavor](resource-flavor.md) node labels/tolerations at un-suspend, come from the job reconciler; see [job-framework-interface](job-framework-interface.md).)
- **Plain Pods**: the mutating webhook stamps the `kueue.x-k8s.io/admission` scheduling gate (and the `kueue.x-k8s.io/managed` label) (see [integration-plain-pod](integration-plain-pod.md)).

### Kueue CRD webhooks

All have `failurePolicy: Fail` and serve `v1beta2`.[^pkg-webhooks-workload_webhook.go]

| Object | Mutating webhook (verbs) | Validating webhook (verbs) | What the mutating webhook does |
|---|---|---|---|
| Workload | `mworkload.kb.io` (create) | `vworkload.kb.io` (create, update; also `workloads/status`) | Drops `minCount` from the PodSets unless partial admission or elastic partial scale-up can use it (`workload.MinCountsUsable`). |
| ResourceFlavor | `mresourceflavor.kb.io` (create) | `vresourceflavor.kb.io` (create, update) | Adds the `kueue.x-k8s.io/resource-in-use` finalizer. |
| ClusterQueue | `mclusterqueue.kb.io` (create) | `vclusterqueue.kb.io` (create, update) | Adds the `kueue.x-k8s.io/resource-in-use` finalizer. |
| Cohort | none | `vcohort.kb.io` (create, update) | none |

The Workload validating webhook also runs on `workloads/status`, so it checks the writes of the Kueue controllers: `status.admission`, `status.reclaimablePods` and the AdmissionCheck states. The paths follow the pattern `/mutate-kueue-x-k8s-io-v1beta2-<kind>` and `/validate-kueue-x-k8s-io-v1beta2-<kind>`.

### Job integration webhooks

Each integration registers one mutating webhook `m<kind>.kb.io` and one validating webhook `v<kind>.kb.io`, for example `mjob.kb.io` and `vjob.kb.io` for batch/v1 Job.[^pkg-controller-jobs-job-job_webhook.go]

- The validating webhooks run on `create` and `update` for every job type.
- The mutating webhooks run on `create` only, except for the serving types: Deployment, StatefulSet, LeaderWorkerSet and DisaggregatedSet run on `create` and `update`.
- The Pod mutating webhook runs on `create` only.

The defaulting and validation logic is shared. `BaseWebhook` and most per-integration webhooks call the same `jobframework` helpers in this order: `ApplyDefaultLocalQueue`, `ApplyDefaultWorkloadPriorityClass`, `ApplyDefaultForSuspend`, `ApplyDefaultForManagedBy`, then `ValidateJobOnCreate` or `ValidateJobOnUpdate`.[^pkg-controller-jobframework-base_webhook.go-0d9e] There are exceptions:

- The TrainJob webhook calls `ApplyDefaultForManagedBy` before `ApplyDefaultForSuspend`.[^pkg-controller-jobs-trainjob-trainjob_webhook.go-0d9e]
- The Pod webhook does not call `ApplyDefaultLocalQueue` or `ApplyDefaultForSuspend`. It sets the default queue-name and the scheduling gate in its own code.[^pkg-controller-jobs-pod-pod_webhook.go-0d9e]
- The Deployment, StatefulSet, LeaderWorkerSet and DisaggregatedSet webhooks call only `ApplyDefaultLocalQueue` and `ApplyDefaultWorkloadPriorityClass`. Their validation calls single helpers, for example `ValidateQueueName`, not `ValidateJobOnCreate`.[^pkg-controller-jobs-deployment-deployment_webhook.go-0d9e] [job-framework-interface: Webhook scaffolding](job-framework-interface.md#webhook-scaffolding) lists each rule with code links. Integrations add their own rules after the shared ones, for example the TAS annotation checks in `pkg/controller/jobframework/tas/tas_validation.go` (`ValidateTASPodSetRequest`, `ValidateSliceSizeAnnotationUpperBound`, `ValidatePodSetGroupingTopology`, `ValidateElasticJobTopologyRequest`).[^pkg-controller-jobframework-tas-tas_validation.go]

## Defaulting

Defaulting happens on create and on spec mutation where allowed:

- ResourceFlavor and ClusterQueue get the `kueue.x-k8s.io/resource-in-use` finalizer, so that they cannot be deleted while Workloads use them ([issue #283](https://github.com/kubernetes-sigs/kueue/issues/283) — Add the finalizer via webhook when creating resourceFlavor).
- Jobs (and Pods) get the default `kueue.x-k8s.io/queue-name` when a `default` LocalQueue exists (formerly the `LocalQueueDefaulting` gate; now unconditional; [PR #3652](https://github.com/kubernetes-sigs/kueue/pull/3652) — KEP-2936: LocalQueue defaulting).

## Validation

Validation enforces:

- Flavor references are well-formed (a ClusterQueue naming a missing flavor is admitted but becomes inactive with `FlavorNotFound`).
- `queueingStrategy` and some policy fields are immutable under circumstances (see [queueing-strategy](queueing-strategy.md)).
- PriorityClassSource is one of the known values.
- CEL validation for upgrade paths: "v1beta1 CEL validation fails on v1beta2-stored workloads: no such key: priorityClassSource" ([issue #10593](https://github.com/kubernetes-sigs/kueue/issues/10593)) — a cross-version CEL gotcha.

## Helm and webhook config sync

"Automatically sync webhookConfigurations to helm charts" ([issue #1461](https://github.com/kubernetes-sigs/kueue/issues/1461)) addresses a maintenance pain — hand-edited Helm charts drifted from generated webhook configs. "Helm chart: setting `integrations.podOptions.namespaceSelector` results in webhook selector being erased" ([issue #1903](https://github.com/kubernetes-sigs/kueue/issues/1903)) is a downstream symptom of that drift.

## Integration enablement

A webhook that runs unconditionally even when its integration is disabled is a bug — "batch/job webhook runs even when the integration is disabled" ([issue #10314](https://github.com/kubernetes-sigs/kueue/issues/10314)) addresses it. "Missing create verb for job webhook" ([issue #1034](https://github.com/kubernetes-sigs/kueue/issues/1034)) is the mirror: a webhook registered without enough verbs.

At this commit, `IntegrationManager.SetupControllers` handles the webhooks as follows:[^pkg-controller-jobframework-setup.go]

- For a disabled integration, it registers a no-op webhook (`pkg/util/webhook/noop_webhook.go`). The installed webhook configuration names every job type with `failurePolicy: Fail`, and the no-op handler accepts these requests without a change.
- For an enabled integration whose CRD is not installed yet, it registers the real webhook at once and starts the controller later, when the CRD appears. controller-runtime ignores a second registration on the same path, so the webhook must be the real one from the start.

## Namespace exclusion: `kube-system` and the install namespace (v0.18, action-required)

Before v0.18 only the Pod, Deployment, and StatefulSet integration webhooks excluded `kube-system` and Kueue's own install namespace; **all other** workload integration webhooks (Job, JobSet, RayJob, the Kubeflow jobs, AppWrapper, LeaderWorkerSet, SparkApplication, etc.) ran in those namespaces. At this commit, `config/components/webhook/kustomization.yaml` copies the `vpod.kb.io` selector to every job webhook, DisaggregatedSet included. [PR #11192](https://github.com/kubernetes-sigs/kueue/pull/11192) (fixes [issue #11006](https://github.com/kubernetes-sigs/kueue/issues/11006)) makes the exclusion **consistent across every workload integration webhook** (both mutating `m*.kb.io` and validating `v*.kb.io`). Kueue's own CRD webhooks (ClusterQueue, etc.) are intentionally **not** changed — those objects aren't created by system components.

The mechanism is a `namespaceSelector` on each webhook:

```yaml
matchExpressions:
- key: kubernetes.io/metadata.name
  operator: NotIn
  values: [kube-system, kueue-system]   # Helm installs: kube-system + .Release.Namespace
```

For manifest installs the second value is `kueue-system`; for Helm it is the release namespace. The point is to stop Kueue suspending critical system components (e.g. kubeadm-run jobs) and to avoid a circular dependency during cluster upgrades. **Action required**: move any Kueue-managed workloads out of `kube-system` / the install namespace before upgrading, or widen `managedJobsNamespaceSelector` and the webhook `namespaceSelector`s to re-include them. See [manage-jobs-selectively](manage-jobs-selectively.md).

## MutatingAdmissionPolicy (MAP), not just webhooks

Since [PR #13749](https://github.com/kubernetes-sigs/kueue/pull/13749) Kueue also ships a **static `MutatingAdmissionPolicy` (MAP v1)** alongside its webhooks. It clears `status.nominatedClusterNames` on a [workload](workload.md) inside kube-apiserver — using CEL `matchConditions` that fire when `status.clusterName` is newly set or an `Evicted: True` condition is newly added — rather than through an UPDATE mutating webhook, deliberately, to avoid the extra API-server latency and out-of-process call.

- Kustomize: `config/components/map/`
- Helm: `charts/kueue/templates/map/`, enabled by `enableMutatingAdmissionPolicy: true` in `values.yaml`

The `mworkload.kb.io` mutating webhook keeps `verbs=create`; an earlier attempt to extend it to UPDATE was reverted. Full context in [multikueue: Clearing `status.nominatedClusterNames` via MutatingAdmissionPolicy](multikueue.md#clearing-statusnominatedclusternames-via-mutatingadmissionpolicy). Rendering the MAP templates with `helm template` in GitOps CI is still a gap ([issue #14592](https://github.com/kubernetes-sigs/kueue/issues/14592)).

## Validation additions in v0.20

- **Partial admission bounds** (pr-15499, backports pr-16001/0.18, pr-16002/0.19): the Job webhook rejects `kueue.x-k8s.io/job-min-parallelism` values outside the `int32` range. Previously `"2147483648"` passed after narrowing on 64-bit platforms, the job controller propagated a negative `minCount` into the Workload PodSet, the Workload API rejected it and the job could never create a Workload.
- **Per-workload PodsReady annotation** (Alpha gate `WorkloadLevelWaitForPodsReady`): `kueue.x-k8s.io/wait-for-pods-ready` must be valid JSON with positive `timeoutSeconds`/`recoveryTimeoutSeconds` not above `waitForPodsReady.maxTimeoutOnWorkload` (default 2h). On update, the webhook checks the annotation again only when the annotation changed or when the object becomes managed by Kueue[^pkg-controller-jobframework-validation.go-0d9e] ([wait-for-pods-ready](wait-for-pods-ready.md)).
- **ConcurrentAdmission flavor limit**: at most 32 flavors in the single ResourceGroup ([concurrent-admission](concurrent-admission.md)).
- **`PreemptionConfig`** is validated by CRD/CEL only (for example `minValue <= maxValue`), not by a webhook (pr-16124).
- **Workload `resourceUsage` divisibility message** now prints the pod count instead of a pointer address (pr-15736).
- **`ResourceTransformations`**: no overlap check with `excludeResourcePrefixes` ships; pr-15926 was reverted ([resource-transformer](resource-transformer.md)).
- **Negative Pod overhead** (pr-17090, fixes issue-13991; v0.20.2 #17201, v0.19.9 #17202): under `WorkloadValidateResourcesAreNonNegative` (Beta, on by default) the Workload webhook's `validatePodSetOverhead` rejects negative `podSets[].template.spec.overhead` quantities, which are part of the quota charge; on update only new or changed negative values are rejected, so existing objects stay updatable ([workload: Negative Pod overhead is rejected (pr-17090, fixes issue-13991)](workload.md#negative-pod-overhead-is-rejected-pr-17090-fixes-issue-13991)).
- **Lowering `status.reclaimablePods` while quota is reserved** is rejected by the Workload webhook; since pr-17147 the job reconciler no longer attempts it for an evicted Workload that still holds quota, which had blocked eviction (v0.20.2 / v0.19.9; [workload: `reclaimablePods` must not block eviction (pr-17147, fixes issue-14811)](workload.md#reclaimablepods-must-not-block-eviction-pr-17147-fixes-issue-14811)).
- **`DynamicQuotaOrchestrator`/`CapacityProvider`** use CEL (for example `resources` at most 64 entries; `orchestratedFlavors` 1-64, `controllerName` immutable) ([dynamic-quota-orchestration](dynamic-quota-orchestration.md)).

## Update-rejection webhooks added in v0.19/v0.20

- Removing `kueue.x-k8s.io/queue-name` from a RayJob / RayCluster / RayService / SparkApplication is rejected — see [integration-rayjob: Removing the `queue-name` label is rejected](integration-rayjob.md#removing-the-queue-name-label-is-rejected) ([PR #13293](https://github.com/kubernetes-sigs/kueue/pull/13293), gate `ValidateRayAndSparkJobUpdates`, Beta/on then; GA and locked on since pr-18038).
- A quota-reserved Workload's `priorityClassRef` is frozen by CRD CEL; Kueue skips writes the API server would refuse rather than retrying them forever ([PR #14565](https://github.com/kubernetes-sigs/kueue/pull/14565)). See [workload: `priorityClassRef` is frozen once quota is reserved](workload.md#priorityclassref-is-frozen-once-quota-is-reserved).
- Admission webhooks should return **no warnings** on the valid paths; [PR #14688](https://github.com/kubernetes-sigs/kueue/pull/14688) / [PR #14715](https://github.com/kubernetes-sigs/kueue/pull/14715) ([issue #14665](https://github.com/kubernetes-sigs/kueue/issues/14665), [issue #14713](https://github.com/kubernetes-sigs/kueue/issues/14713)) added assertions across the Ray, Spark and remaining webhook validation tests to keep it that way.

## Defaulting and validation fixes in the v0.20 line (job integrations)

- **The default `queue-name` is not injected in excluded namespaces** (#13375, v0.20.0). `ApplyDefaultLocalQueue` now checks `managedJobsNamespaceSelector` itself, for every integration. Before, Jobs in excluded namespaces got `queue-name: default` and were suspended. See [job-framework-interface: Defaulting must respect `managedJobsNamespaceSelector`](job-framework-interface.md#defaulting-must-respect-managedjobsnamespaceselector)[^pr-13375].
- **A queue-name change is validated on update** (#16221; pr-16972 / pr-16973). A changed, non-empty value must be a valid LocalQueue name. This matters for Pod, AppWrapper and Kubeflow (`BaseWebhook`), whose update path did not re-run create validation. See [job-framework-interface: Queue-name format is validated on update](job-framework-interface.md#queue-name-format-is-validated-on-update).
- **StatefulSet queue changes are rejected while the Workload holds quota**, even with zero ready replicas (#16320; v0.20.1 pr-16705, v0.19.8 pr-16710). See [integration-statefulset: Queue changes are rejected while the Workload holds quota](integration-statefulset.md#queue-changes-are-rejected-while-the-workload-holds-quota).
- **RayService error paths** now use `spec.rayClusterConfig` ([PR #17060](https://github.com/kubernetes-sigs/kueue/pull/17060)). The **RayCluster autoscaling error** names the gate and annotation that make it valid ([PR #13996](https://github.com/kubernetes-sigs/kueue/pull/13996)). See [integration-rayjob](integration-rayjob.md).
- **`integrations.labelKeysToCopy` naming internal labels** is accepted but logged at startup ([PR #16779](https://github.com/kubernetes-sigs/kueue/pull/16779)); see [job-framework-interface: Internal labels and annotations are never inherited](job-framework-interface.md#internal-labels-and-annotations-are-never-inherited).
- **The Pod webhook does not rewrite `kueue.x-k8s.io/role-hash`.** Forged role hashes are caught at ungate time, not in the webhook (#13382); see [pod-group: Role-hash forgery: requests are verified before ungating](pod-group.md#role-hash-forgery-requests-are-verified-before-ungating).

## Additional validation (late v0.21 main)

- **`podSetUpdates` uniqueness (pr-18021).** The Workload webhook rejects two entries for the same PodSet in one admission check (gate `WorkloadValidateUniquePodSetUpdates`, Beta, on); an unchanged list is still accepted on update. See [admission-check: Repeated `podSetUpdates` for one PodSet are rejected (pr-18021)](admission-check.md#repeated-podsetupdates-for-one-podset-are-rejected-pr-18021).
- **`podSetUpdates` toleration values are not checked (known limitation, issue-21086).** `validatePodSetUpdates` calls `validateTolerations`, which checks only the toleration key. Since [PR #18874](https://github.com/kubernetes-sigs/kueue/pull/18874), the ResourceFlavor webhook also calls `validateTolerationValues`, but the Workload webhook does not. Thus, an `Equal` toleration in `status.admissionChecks[*].podSetUpdates` with a value that is not a label value passes. Kueue merges it into the Pod template at start, kube-apiserver rejects the Job update, and the Job cannot start while its Workload holds quota[^issue-21086][^pkg-webhooks-workload_webhook.go-tolerations-a3b8]. [PR #21102](https://github.com/kubernetes-sigs/kueue/pull/21102) proposes a fix.
- **`max-exec-time-seconds` (pr-18218).** Job-integration creation validation rejects label values above 2147483647 (int32); see [workload-max-execution-time](workload-max-execution-time.md).
- **LeaderWorkerSet `groupIdentity: Hash` (pr-18250, pr-18591).** Rejected on create/under-management updates, warning on update of already-managed ones; gate `LeaderWorkerSetRejectGroupIdentityHash` (Beta, on). See [integration-leaderworkerset](integration-leaderworkerset.md).
- **Deployment priority class (pr-18287).** The Deployment validating webhook now allows **adding** `kueue.x-k8s.io/priority-class` to a Deployment that already has ready replicas (it used to fail with "WorkloadPriorityClass cannot be added to a non-suspended workload"). Reason: a Deployment has no Deployment-level Workload; each Pod has its own Workload from its template labels, so adding the label just triggers a rolling update where new Pods are admitted with the priority and running Pods keep theirs. Only **removal** is rejected (helper `ValidateWorkloadPriorityClassNameNotRemoved`), except when a `default` WorkloadPriorityClass exists and `WorkloadPriorityClassDefaulting` is on, where the label is reset to `default`. The default class is still not applied when a running Deployment without the label is updated. Validation for Jobs, StatefulSets and LeaderWorkerSets is unchanged. Rolling-update caveat: while new Pods wait for admission the Deployment controller may terminate old Pods up to `maxUnavailable` (25% default); `maxUnavailable: 0` keeps them and the new Pods then need extra quota[^pr-18287].
- **Ray/Spark elastic topology (pr-18568, pr-18569, pr-18613).** Create-time rejection of required/preferred topology on elastic KubeRay and SparkApplication jobs with `ElasticJobsViaWorkloadSlicesWithTAS`; see [integration-rayjob](integration-rayjob.md), [integration-spark](integration-spark.md).
- **`ValidateRayAndSparkJobUpdates` is GA (pr-18038)**, locked on.
- **Generated names (pr-18803).** Truncated generated names never end in `.` before the hash suffix; see [job-framework-interface](job-framework-interface.md).

## Related pages

- [architecture](architecture.md) — where webhooks sit in the control plane.
- [integrations](integrations.md) — integrations ship their own webhooks.
- [resource-flavor](resource-flavor.md) — finalizer is webhook-added.
- [feature-gates](feature-gates.md) — feature-gated webhook behaviour.
- [job-framework-interface](job-framework-interface.md)
- [integration-statefulset](integration-statefulset.md)

[^pr-13375]: [PR #13375](https://github.com/kubernetes-sigs/kueue/pull/13375)
[^pr-18287]: [PR #18287](https://github.com/kubernetes-sigs/kueue/pull/18287)
[^pkg-webhooks-webhooks.go]: [`pkg/webhooks/webhooks.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/webhooks/webhooks.go)
[^pkg-controller-jobs-job-job_webhook.go]: [`pkg/controller/jobs/job/job_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/job/job_webhook.go)
[^pkg-controller-jobframework-tas-tas_validation.go]: [`pkg/controller/jobframework/tas/tas_validation.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/tas/tas_validation.go)
[^pkg-controller-jobframework-setup.go]: [`pkg/controller/jobframework/setup.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/setup.go)
[^pkg-webhooks-workload_webhook.go]: [`pkg/webhooks/workload_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/webhooks/workload_webhook.go)
[^issue-21086]: [Issue #21086](https://github.com/kubernetes-sigs/kueue/issues/21086)
[^pkg-webhooks-workload_webhook.go-tolerations-a3b8]: [`pkg/webhooks/workload_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/webhooks/workload_webhook.go#L335-L376)
[^pkg-controller-jobframework-defaults.go-0d9e]: [`ApplyDefaultForSuspend` in `pkg/controller/jobframework/defaults.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/defaults.go#L35-L58)
[^pkg-controller-jobframework-base_webhook.go-0d9e]: [`pkg/controller/jobframework/base_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/base_webhook.go#L79-L117)
[^pkg-controller-jobs-trainjob-trainjob_webhook.go-0d9e]: [`pkg/controller/jobs/trainjob/trainjob_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/trainjob/trainjob_webhook.go#L82-L93)
[^pkg-controller-jobs-pod-pod_webhook.go-0d9e]: [`PodWebhook.Default` in `pkg/controller/jobs/pod/pod_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/pod/pod_webhook.go#L110-L209)
[^pkg-controller-jobs-deployment-deployment_webhook.go-0d9e]: [`pkg/controller/jobs/deployment/deployment_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/deployment/deployment_webhook.go#L75-L158)
[^pkg-controller-jobframework-validation.go-0d9e]: [`ValidateWaitForPodsReadyAnnotationOnUpdate` in `pkg/controller/jobframework/validation.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/validation.go#L481-L489)
