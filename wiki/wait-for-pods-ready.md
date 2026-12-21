---
type: Feature
title: "WaitForPodsReady: timeouts, per-workload overrides, unscheduled timeout, max not-ready"
description: "Reference for the `waitForPodsReady` Configuration block and the four v0.19/v0.20 knobs around it: enabled-by-default with a 30 minute timeout, per-Workload overrides, a separate unscheduled-Pods timeout, and a not-ready Pod budget for Pod groups. Complements the conceptual description in gang-scheduling."
tags: [admission-and-scheduling]
sources:
  - id: pr-19992
    resource: https://github.com/kubernetes-sigs/kueue/pull/19992
  - id: pr-15503
    resource: https://github.com/kubernetes-sigs/kueue/pull/15503
  - id: pr-15672
    resource: https://github.com/kubernetes-sigs/kueue/pull/15672
  - id: pr-15734
    resource: https://github.com/kubernetes-sigs/kueue/pull/15734
  - id: pr-16059
    resource: https://github.com/kubernetes-sigs/kueue/pull/16059
  - id: pr-15531
    resource: https://github.com/kubernetes-sigs/kueue/pull/15531
  - id: pr-15627
    resource: https://github.com/kubernetes-sigs/kueue/pull/15627
  - id: pr-16217
    resource: https://github.com/kubernetes-sigs/kueue/pull/16217
  - id: issue-13502
    resource: https://github.com/kubernetes-sigs/kueue/issues/13502
  - id: apis-config-v1beta2-configuration_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/config/v1beta2/configuration_types.go
  - id: apis-config-v1beta2-defaults.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/config/v1beta2/defaults.go
  - id: pkg-util-waitforpodsready-waitforpodsready.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/util/waitforpodsready/waitforpodsready.go
  - id: pkg-controller-core-workload_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/workload_controller.go
  - id: pkg-controller-jobframework-validation.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/validation.go
  - id: pkg-config-validation.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/config/validation.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go
  - id: pr-15372
    resource: https://github.com/kubernetes-sigs/kueue/pull/15372
  - id: pr-15402
    resource: https://github.com/kubernetes-sigs/kueue/pull/15402
  - id: issue-16366
    resource: https://github.com/kubernetes-sigs/kueue/issues/16366
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: issue-14811
    resource: https://github.com/kubernetes-sigs/kueue/issues/14811
  - id: pr-17147
    resource: https://github.com/kubernetes-sigs/kueue/pull/17147
  - id: pr-17643
    resource: https://github.com/kubernetes-sigs/kueue/pull/17643
  - id: pr-17765
    resource: https://github.com/kubernetes-sigs/kueue/pull/17765
  - id: pr-17772
    resource: https://github.com/kubernetes-sigs/kueue/pull/17772
  - id: pr-16754
    resource: https://github.com/kubernetes-sigs/kueue/pull/16754
  - id: pr-17816
    resource: https://github.com/kubernetes-sigs/kueue/pull/17816
  - id: pr-17874
    resource: https://github.com/kubernetes-sigs/kueue/pull/17874
  - id: pr-17591
    resource: https://github.com/kubernetes-sigs/kueue/pull/17591
  - id: pr-17603
    resource: https://github.com/kubernetes-sigs/kueue/pull/17603
  - id: pr-17604
    resource: https://github.com/kubernetes-sigs/kueue/pull/17604
  - id: pr-17451
    resource: https://github.com/kubernetes-sigs/kueue/pull/17451
  - id: pr-17576
    resource: https://github.com/kubernetes-sigs/kueue/pull/17576
  - id: pr-17610
    resource: https://github.com/kubernetes-sigs/kueue/pull/17610
  - id: pr-17618
    resource: https://github.com/kubernetes-sigs/kueue/pull/17618
  - id: pkg-controller-jobframework-reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/reconciler.go
  - id: pkg-controller-jobframework-interface.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/interface.go
  - id: pkg-controller-jobs-job-job_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/job/job_controller.go
  - id: pkg-controller-jobs-raycluster-raycluster_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/raycluster/raycluster_controller.go
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: pr-18446
    resource: https://github.com/kubernetes-sigs/kueue/pull/18446
  - id: pr-18547
    resource: https://github.com/kubernetes-sigs/kueue/pull/18547
  - id: pr-18772
    resource: https://github.com/kubernetes-sigs/kueue/pull/18772
  - id: pr-19965
    resource: https://github.com/kubernetes-sigs/kueue/pull/19965
  - id: pr-20284
    resource: https://github.com/kubernetes-sigs/kueue/pull/20284
  - id: pr-17526
    resource: https://github.com/kubernetes-sigs/kueue/pull/17526
  - id: pr-16971
    resource: https://github.com/kubernetes-sigs/kueue/pull/16971
  - id: pr-20327
    resource: https://github.com/kubernetes-sigs/kueue/pull/20327
  - id: pkg-controller-core-workload_controller.go-272f3f31
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/workload_controller.go
  - id: apis-kueue-v1beta2-workload_types.go-272f3f31
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go
  - id: pkg-controller-jobframework-utils.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/utils.go
  - id: pkg-workload-workload.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/workload.go
  - id: pkg-cache-scheduler-cache.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/cache.go
  - id: pkg-util-waitforpodsready-waitforpodsready.go-parse-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/util/waitforpodsready/waitforpodsready.go#L65-L120
  - id: pkg-controller-jobframework-utils.go-newworkload-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobframework/utils.go#L258-L272
  - id: issue-19937
    resource: https://github.com/kubernetes-sigs/kueue/issues/19937
  - id: pr-19938
    resource: https://github.com/kubernetes-sigs/kueue/pull/19938
  - id: pr-21441
    resource: https://github.com/kubernetes-sigs/kueue/pull/21441
  - id: pkg-controller-jobframework-validation.go-228b-wfpr
    resource: https://github.com/kubernetes-sigs/kueue/blob/228b26ad08dacbf52323bf1e0847acd7a78bf6e7/pkg/controller/jobframework/validation.go#L491-L504
  - id: pkg-util-waitforpodsready-waitforpodsready.go-228b-parse
    resource: https://github.com/kubernetes-sigs/kueue/blob/228b26ad08dacbf52323bf1e0847acd7a78bf6e7/pkg/util/waitforpodsready/waitforpodsready.go#L108-L158
  - id: pkg-controller-jobframework-utils.go-228b-newworkload
    resource: https://github.com/kubernetes-sigs/kueue/blob/228b26ad08dacbf52323bf1e0847acd7a78bf6e7/pkg/controller/jobframework/utils.go#L258-L287
  - id: pkg-controller-jobframework-reconciler.go-228b-sync
    resource: https://github.com/kubernetes-sigs/kueue/blob/228b26ad08dacbf52323bf1e0847acd7a78bf6e7/pkg/controller/jobframework/reconciler.go#L1695-L1782
  - id: pkg-features-kube_features.go-0d9e-disable
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go#L1208-L1211
  - id: pkg-scheduler-scheduler.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/scheduler.go#L890-L904
  - id: pkg-workload-workload.go-0d9e-fallback
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/workload/workload.go#L1858-L1863
  - id: pkg-controller-jobframework-reconciler.go-0d9e-sync
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/reconciler.go#L1603-L1618
  - id: pkg-controller-jobs-leaderworkerset-leaderworkerset_reconciler.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/leaderworkerset/leaderworkerset_reconciler.go#L520
  - id: pkg-controller-jobs-statefulset-statefulset_reconciler.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/statefulset/statefulset_reconciler.go#L369
  - id: pkg-controller-jobs-disaggregatedset-disaggregatedset_reconciler.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/disaggregatedset/disaggregatedset_reconciler.go#L333
  - id: pkg-controller-jobframework-validation.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/validation.go#L481-L519
  - id: pkg-controller-jobframework-reconciler.go-0d9e-podsready
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/reconciler.go#L2761-L2771
  - id: pkg-controller-jobs-job-job_controller.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/job/job_controller.go#L441-L460
  - id: pkg-controller-jobs-sparkapplication-sparkapplication_controller.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/sparkapplication/sparkapplication_controller.go#L460-L482
  - id: pkg-controller-jobs-pod-pod_controller.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/pod/pod_controller.go#L567-L571
  - id: CHANGELOG-CHANGELOG-0.20.md-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.20.md#L401-L402
  - id: CHANGELOG-CHANGELOG-0.19.md-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.19.md#L279-L280
  - id: CHANGELOG-CHANGELOG-0.19.md-0d9e-pod
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.19.md#L541
generated: { by: kueue-llm-wiki/claude, at: "2026-12-21T09:44:51Z" }
x-code-commit: "228b26ad08dacbf52323bf1e0847acd7a78bf6e7"
---

# WaitForPodsReady: timeouts, per-workload overrides, unscheduled timeout, max not-ready

## Baseline behaviour (Configuration `waitForPodsReady`)

- Docs (pr-19992): the v1beta2 API comments, generated config reference and setup page now state that the block is enabled with defaults when omitted and that `DisableWaitForPodsReady` turns it off. The generated reference still marks `timeout` as `[Required]`, but defaulting sets it to 30 minutes when it is 0.
- The block is **defaulted even when omitted**: `Timeout` defaults to `30m` (`DefaultWaitForPodsReadyTimeout`), `BlockAdmission=false`, `RecoveryTimeout` defaults to the value of `timeout` (`0s` disables recovery checking), `requeuingStrategy` gets `timestamp`, `backoffBaseSeconds=60`, `backoffMaxSeconds=3600`, and `maxTimeoutOnWorkload=2h`[^apis-config-v1beta2-defaults.go].
- `DisableWaitForPodsReady` (**Alpha, off by default, in 0.19 and 0.20; Deprecated, off by default, since 0.21; the code comment says "remove in 0.23"**) is the migration escape hatch that turns the whole feature off again; `waitforpodsready.Enabled(cfg)` returns false when it is on[^pkg-features-kube_features.go-0d9e-disable]. The deprecation had never been announced, so pr-19965 (merged 2026-11-30, release note **ACTION REQUIRED**) marked the gate deprecated in 0.21 and pushed the removal version to 0.23: anyone setting it must drop it from their configuration before then[^pr-19965].
- Timer start: `Admitted=True` transition time. Not-ready reasons on `PodsReady=False`: `WaitForStart`, `WaitForRecovery` (after a Pod failed post-start; measured from the last `PodsReady` transition against `recoveryTimeout`), and, with the unscheduled gate, `WaitForScheduling`. Expiry evicts with reason `PodsReadyTimeout` and requeues per `requeuingStrategy` (see [gang-scheduling](gang-scheduling.md), [workload](workload.md)).
- Doc defaults for `timeout`/`recoveryTimeout` examples were refined in pr-15672 (docs only).
- `blockAdmission: true` turns on `podsReadyTracking` in the scheduler cache. The scheduler then calls `Cache.WaitForPodsReady` and admits nothing new while any ClusterQueue has an admitted Workload that is not `PodsReady`. A Workload that waits for this gets `QuotaReserved=False` with reason `WaitingForPodsReady`[^pkg-cache-scheduler-cache.go]. This reason needs the `UnadmittedWorkloadsObservability` gate (Beta, on by default, since 0.20). When the gate is off, the reason is the deprecated `Waiting`[^pkg-scheduler-scheduler.go-0d9e][^pkg-workload-workload.go-0d9e-fallback].

## Where the Workload reconciler enforces the timeout

The Workload reconciler runs the timeout in `reconcileQuotaReserved`, so only for a Workload with a quota reservation ([workload-lifecycle](workload-lifecycle.md))[^pkg-controller-core-workload_controller.go-272f3f31]:

1. `determineTimeouts` ([`pkg/controller/core/workload_controller.go:2235`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/workload_controller.go#L2235)) takes `timeoutSeconds` and `recoveryTimeoutSeconds` from `spec.waitForPodsReady`, else from the legacy annotation, else from the Configuration. A per-Workload value is used only when it is above 0.
2. `admittedNotReadyWorkload` ([`pkg/controller/core/workload_controller.go:2266`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/workload_controller.go#L2266)) returns nothing for a Workload that is not `Admitted` or already `PodsReady`. For `WaitForStart` (or no `PodsReady` condition), the deadline is `Admitted.lastTransitionTime + timeout`. For `WaitForRecovery`, it is `PodsReady.lastTransitionTime + recoveryTimeout`. For `WaitForScheduling`, see the unscheduled timeout below.
3. `reconcileNotReadyTimeout` ([`pkg/controller/core/workload_controller.go:1568`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/workload_controller.go#L1568)) returns the remaining time as a recheck. It skips inactive and evicted Workloads, and ConcurrentAdmission Variants (the Parent owns `PodsReady`).
4. At the deadline, `triggerDeactivation` checks `requeuingStrategy.backoffLimitCount`. If `requeueState.count + 1` is above the limit, it sets `DeactivationTarget` with reason `RequeuingLimitExceeded`, and the Workload is deactivated, not requeued.
5. Else the reconciler evicts with reason `PodsReadyTimeout` and the phase as the underlying cause. In the same patch, `UpdateRequeueState` increments `requeueState.count` and sets `requeueAt` to now plus `backoffBaseSeconds * 2^(count-1)`, capped at `backoffMaxSeconds`, with a small jitter[^pkg-workload-workload.go].
6. The job reconciler releases the quota with `Requeued=False`. After `requeueAt`, `reconcileActive` sets `Requeued=True` with reason `BackoffFinished`, and the queue manager moves the Workload back to the active heap.

## Succeeded Pods count as ready (pr-15734)

The kubelet flips a Pod's `PodReady` to `False` once it completes, so the Pod integration reported `PodsReady=False` as soon as one member of a Pod group finished; with `recoveryTimeout` the Workload went to `WaitForRecovery` and was evicted, deleting the still-running Pods. `PodsReady` now treats a `Succeeded` Pod as ready, like the batch/Job integration. This does not apply to a serving Pod group (`kueue.x-k8s.io/pod-group-serving: "true"`)[^pkg-controller-jobs-pod-pod_controller.go-0d9e]. Gate `PodIntegrationCountSucceededPodsAsReady`: **Beta, default on, since 0.20**; disable it to restore the old behaviour. Cherry-picked to release-0.19 and 0.18 (pr-15910, pr-15912). On those branches, the gate is Alpha and off by default[^CHANGELOG-CHANGELOG-0.19.md-0d9e-pod]. See [integration-plain-pod](integration-plain-pod.md).

## Per-Workload timeout: `WorkloadLevelWaitForPodsReady` (pr-15503)

**Alpha, off by default, since 0.20** (KEP-4803). Set annotation `kueue.x-k8s.io/wait-for-pods-ready` on any Kueue-managed object to a JSON value:

```json
{"timeoutSeconds": 3600, "recoveryTimeoutSeconds": 600}
```

Rules[^pkg-util-waitforpodsready-waitforpodsready.go][^pkg-controller-jobframework-validation.go][^pkg-controller-core-workload_controller.go]:

- **Stored in `spec.waitForPodsReady` since pr-17526 (merged 2026-10-30, v0.21).** The Workload API has the alpha field `spec.waitForPodsReady` with `timeoutSeconds` and `recoveryTimeoutSeconds` (each `int64`, minimum 1; the object needs at least one field). With the gate on, `NewWorkload` ([`pkg/controller/jobframework/utils.go:260`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/utils.go#L260)) parses the job annotation into this field. Before, Kueue copied the annotation onto the Workload. The Workload reconciler reads the spec field first and falls back to an annotation on the Workload, for Workloads that are not migrated yet. The generic job reconciler (`syncMatchingWorkload`, so all integrations that use it, for example batch Job) and the LeaderWorkerSet, StatefulSet and DisaggregatedSet reconcilers migrate existing Workloads: they set the spec field and remove the old annotation[^pr-17526][^apis-kueue-v1beta2-workload_types.go-272f3f31][^pkg-controller-jobframework-utils.go][^pkg-controller-jobframework-reconciler.go-0d9e-sync][^pkg-controller-jobs-leaderworkerset-leaderworkerset_reconciler.go-0d9e][^pkg-controller-jobs-statefulset-statefulset_reconciler.go-0d9e][^pkg-controller-jobs-disaggregatedset-disaggregatedset_reconciler.go-0d9e]. On v0.20 the annotation on the Workload is the only store.
- `NewWorkload` fills the field only when the gate is enabled and the feature is not disabled. For Deployments the webhook mirrors the annotation into the Pod template (and deletes it there when removed from the Deployment). Unit tests added by pr-17451 (backport pr-17576/0.20; tests only) check that with the gate **off** the annotation is not propagated to the Workload on create or update, for batch Job, elastic Jobs, LeaderWorkerSet and StatefulSet[^pr-17451].
- Webhook validation (on create; on update only when the parsed annotation changed or the object gets a queue-name label): must be valid JSON; at least one of `timeoutSeconds` and `recoveryTimeoutSeconds` must be set; each field that is present must be `> 0` and `<= waitForPodsReady.maxTimeoutOnWorkload` (default 2h)[^pkg-controller-jobframework-validation.go-0d9e]. An unparsable annotation on the Workload at reconcile time is logged and the cluster-level values are used.
- `determineTimeouts`: an annotation replaces the cluster `timeout`; `recoveryTimeoutSeconds` present and >0 replaces `recoveryTimeout`; absent falls back to the cluster value. (An explicit `0` cannot arrive through the webhook.)
- Config validation refuses enabling the gate together with `DisableWaitForPodsReady`.
- `maxTimeoutOnWorkload` has no effect on Workloads without an override.
- The Configuration never lacks a `waitForPodsReady` block: v1beta2 defaulting always creates it (`cmp.Or(cfg.WaitForPodsReady, &WaitForPodsReady{})`) and defaults `timeout` to 30m. So `determineTimeouts` cannot hit a nil config when the annotation omits `recoveryTimeoutSeconds`. [issue #16366](https://github.com/kubernetes-sigs/kueue/issues/16366) (a feared nil-config panic) was closed for this reason[^issue-16366][^apis-config-v1beta2-defaults.go].
- **Adding a queue-name to an existing object re-validates the annotation (pr-19178; released in v0.21.1 by pr-20284 and in v0.20.10 by pr-20327).** Validation runs on update only when the annotation changed, so an object that was unmanaged (no `kueue.x-k8s.io/queue-name`) could carry an over-limit `kueue.x-k8s.io/wait-for-pods-ready` annotation and become managed when the label was added, bypassing `maxTimeoutOnWorkload`. The check now also runs when the queue-name label is added, even with an unchanged annotation. Affects unmanaged RayJob, RayCluster, RayService and SparkApplication that are later given a queue. Release note is **ACTION REQUIRED**: before adding the label to an object whose annotation exceeds the maximum, lower `timeoutSeconds` / `recoveryTimeoutSeconds` or raise `maxTimeoutOnWorkload`. An unchanged annotation on an object that already has the label is still accepted. Only relevant with `WorkloadLevelWaitForPodsReady` enabled[^pr-20284][^pr-20327].
- **Huge values no longer wrap (pr-16971, merged 2026-11-02, v0.21; fixes issue-16970).** A very large `timeoutSeconds` or `recoveryTimeoutSeconds` used to overflow into a small duration and pass validation. Now the value saturates, and validation rejects it because it exceeds `maxTimeoutOnWorkload`[^pr-16971].

### A well-formed but invalid annotation is ignored (PR #19938, fixes issue-19937)

The job webhook rejects invalid values, but `ValidateWaitForPodsReadyAnnotation` returns nil while the gate is off[^pkg-controller-jobframework-validation.go-228b-wfpr]. Thus, a job that was made while the gate was off can keep an invalid annotation after the gate is turned on.

On main, `ParseWaitForPodsReady` parses the annotation and then checks it with `ValidateWorkloadLevelConfig`, without the `maxTimeoutOnWorkload` check. It returns an error for `{}`, for an object with only unknown keys, and for a timeout of 0 or less[^pkg-util-waitforpodsready-waitforpodsready.go-228b-parse]. When it returns an error:

- `NewWorkload` logs the error and does not set `spec.waitForPodsReady`. The Workload uses the cluster-level configuration[^pkg-controller-jobframework-utils.go-228b-newworkload].
- `SyncWaitForPodsReady` does not change the existing Workload. `UpdateWaitForPodsReady` records a `Warning` event with reason `InvalidWaitForPodsReady` on the job object ("Ignored invalid WaitForPodsReady annotation: ...")[^pkg-controller-jobframework-reconciler.go-228b-sync].

History: before PR #19938 (merged 2026-12-18), `ParseAnnotation` rejected only JSON that did not parse. `NewWorkload` and `SyncWaitForPodsReady` copied any well-formed config into `spec.waitForPodsReady`[^pkg-util-waitforpodsready-waitforpodsready.go-parse-a3b8][^pkg-controller-jobframework-utils.go-newworkload-a3b8]. The Workload CRD then rejected it (`minProperties=1`, `minimum=1`). Thus, each reconcile failed, and Kueue did not process the finish or the eviction of the job[^issue-19937][^pr-19938]. PR #21441 backported the fix to release-0.21[^pr-21441].

## Separate timeout for unscheduled Pods: `WaitForPodsReadyUnscheduledTimeout` (KEP-13502)

**Alpha, off by default, since 0.20** (owner @tenzen-y; issue-13502.md). Config field `waitForPodsReady.unscheduledTimeout` bounds the time from `Admitted=True` until all Pods required by the admission are scheduled or succeeded, so that Pods stuck unscheduled (stale scheduler state) are recovered faster than the long readiness `timeout` needed for image pulls.

- Validation: non-negative, must not exceed `timeout`, and setting the field (even `0s`) **requires the gate**. `nil`/`0s` disables scheduling tracking entirely (`PodsScheduledTrackingEnabled`).
- New condition `PodsScheduled` (`WaitForScheduling` / `AllRequiredPodsScheduled`); the deadline never exceeds `timeout` since admission; eviction needs a **current-admission** `PodsScheduled=False` observation, so a late observation does not restart the timer. Eviction reason stays `PodsReadyTimeout` with a `WaitForScheduling` underlying cause.
- For elastic jobs the workload-slice tracker only tracks the *active* slice (pr-15531).
- How the pieces landed: [PR #15372](https://github.com/kubernetes-sigs/kueue/pull/15372) added the config field `waitForPodsReady.unscheduledTimeout` to v1beta2. The v1beta1 Configuration type also got it, for the API reference docs. [PR #15402](https://github.com/kubernetes-sigs/kueue/pull/15402) added the `PodsScheduled` condition (`AllRequiredPodsScheduled` | `WaitForScheduling`) and `WaitForScheduling` as a `PodsReady` reason, and made that reason trigger eviction. In `admittedNotReadyWorkload`, a `PodsReady` reason of `WaitForScheduling` (with tracking enabled) uses `schedulingDeadline`. Otherwise the normal `WaitForStart` deadline (`admittedAt + timeout`) applies. The `WaitForScheduling` cause also appears in eviction events, metrics and scheduling statistics. The evicted Workload is requeued after the usual backoff. Release note: "Requires a positive timeout and the WaitForPodsReadyUnscheduledTimeout feature gate" (v0.20.0)[^pr-15372][^pr-15402][^pkg-controller-core-workload_controller.go][^CHANGELOG-CHANGELOG-0.20.md].
- Enabling it with `DisableWaitForPodsReady` is rejected at startup.

## Not-ready budget for Pod groups: `WaitForPodsReadyMaxNotReady` (pr-16059)

**Alpha, off by default, since 0.20** (KEP-15423, owner @j-skiba). Annotation `kueue.x-k8s.io/pod-group-max-not-ready-count: "M"` on the Pods of a plain Pod group lets `PodsReady` be satisfied once `notReady = pod-group-total-count - readyCount <= M`; it applies to both startup `timeout` and `recoveryTimeout`[^pr-16059].

- Valid `M` is an integer in `[0, total-count - 1]`; missing/invalid on any Pod falls back to `0` (all-or-nothing) for the group.
- The group uses the **lowest** value across its Pods, so tightening takes effect when any Pod carries it, relaxing only when all do.
- Pods not yet created or deleted count as not ready; all Pods count regardless of role (leader vs worker).
- Admission and quota reservation still use the full `pod-group-total-count`.
- Works for StatefulSet and LeaderWorkerSet only if the annotation is in their Pod template(s); Kueue does not copy it from the parent object. Other integrations, MultiKueue and a descriptive `PodsReady=False` message are out of scope for Alpha; the generic message `Not all pods are ready or succeeded` is kept.

## Where the job reconciler writes `PodsReady`

The `PodsReady` block of `JobReconciler.Reconcile` (`pkg/controller/jobframework/reconciler.go`) is the helper `reconcilePodsReadyCondition(ctx, job, wl) (updated bool, err error)`. It was extracted by pr-17610 (cleanup, release note NONE; backport pr-17618/0.20)[^pr-17610]. The helper:

1. picks the target Workload with `podsReadyWorkload` (see next section; added by pr-17643);
2. builds the condition with `generatePodsReadyCondition`, which calls `job.PodsReady(ctx, c, WithWorkload(target))` (option added by pr-16754);
3. returns without writing when the condition already has the same type and reason (V(5) `No update for PodsReady condition`)[^pkg-controller-jobframework-reconciler.go-0d9e-podsready];
4. writes with `workload.SetConditionAndUpdate` (manager prefix `constants.JobControllerName`);
5. records ready-wait metrics only on `PodsReady=True`. Reason `Started` records `ReadyWaitTime` and `AdmittedUntilReadyWaitTime`, plus their LocalQueue variants when LocalQueue metrics are exposed for the Workload. Reason `Recovered` records `WorkloadRecoveryWaitTime`, only when the previous reason was `WaitForRecovery`.

## Elastic jobs: PodsReady stays on the admitted slice

Applies with `ElasticJobsViaWorkloadSlices` and the `kueue.x-k8s.io/elastic-job` annotation. During a scale-up the replacement slice may wait for quota while the new Pods stay scheduling-gated. The job reconciler's selected Workload is then the pending replacement, but the workload controller runs the `PodsReady` timeout on the **admitted** slice. Before these fixes, the admitted slice could be evicted with `PodsReadyTimeout` even after its Pods became ready. The job was suspended; for a RayCluster used as a devbox, the head the user was working on was deleted[^pr-17643][^pr-17591].

- **Target slice (pr-17643; backports pr-17765/0.20, pr-17772/0.19).** `podsReadyWorkload(ctx, job, wl)` returns `wl` unchanged when slicing is not enabled for the job or `wl` is admitted. Otherwise it returns `workloadslicing.FindLatestAdmittedWorkload(ctx, c, wl, true)`: the newest admitted, non-finished, non-evicted slice of the chain, excluding ConcurrentAdmission variants. If there is none, it falls back to `wl`. A lookup error is returned as `finding the admitted workload slice for PodsReady: ...`. The timeout is **not** suspended during a scale-up: if the Pods never become ready, the admitted slice is evicted as before. An earlier revision of the PR skipped the timeout while a replacement was pending; review reverted it because that removed PodsReady protection during scale-up[^pr-17643][^pkg-controller-jobframework-reconciler.go].
- **Contract for integrations.** The `GenericJob.PodsReady` doc comment now says that, for an elastic job, it should consider only the Pods admitted by the latest admitted slice and ignore the Pods of a pending scale-up, such as scheduling-gated Pods. An integration whose `PodsReady` waits for gated Pods still reports `PodsReady=False` on the admitted slice and can be evicted[^pkg-controller-jobframework-interface.go].
- **batch/v1 Job (pr-16754; backports pr-17816/0.20, pr-17874/0.19).** The interface method is now `PodsReady(ctx, c, options ...PodsReadyOption) bool`, with `WithWorkload(wl)` and the reader `PodsReadyWorkload(options...)` (the last option wins). When slicing is enabled and the passed Workload is admitted, `Job.PodsReady` uses `min(podsCount(), granted)` as its target, where `granted` is the `main` PodSet count from `workload.ExtractGrantedPodSetCounts` and `podsCount()` is `min(parallelism, completions)`. With the `PartialPreemption` gate (Alpha, off by default, since 0.21), the target is also capped at the `main` PodSet count that partial preemption retains (`workload.PreemptionRetainedCount`). Ready means `succeeded + ready + len(uncountedTerminatedPods.succeeded) >= target`. On main, the Job and SparkApplication integrations read the option; the others accept it and ignore it[^pr-16754][^pkg-controller-jobs-job-job_controller.go-0d9e][^pkg-controller-jobs-sparkapplication-sparkapplication_controller.go-0d9e]. Out-of-tree `GenericJob` implementations must adopt the new variadic signature.
- **RayCluster (pr-17591).** `RayCluster.PodsReady` uses the `HeadPodReady` condition behind `RayClusterHeadPodReady` (Beta, on, on main; Alpha, off, on release-0.20 and release-0.19). See [integration-rayjob: RayCluster PodsReady uses the head Pod (`RayClusterHeadPodReady`)](integration-rayjob.md#raycluster-podsready-uses-the-head-pod-rayclusterheadpodready). pr-17591 alone did not cover the case where the pending replacement is the reconciler's target; pr-17643 covers it.

Release history: the slice-target fix (pr-17643) and the batch/v1 Job fix (pr-16754) are in v0.21.0. Their backports are in v0.20.4 (pr-17765, pr-17816) and v0.19.11 (pr-17772, pr-17874)[^CHANGELOG-CHANGELOG-0.20.md-0d9e][^CHANGELOG-CHANGELOG-0.19.md-0d9e]. See also [elastic-jobs: PodsReady while a scale-up slice is pending](elastic-jobs.md#podsready-while-a-scale-up-slice-is-pending).

## Interactions found in the v0.20 line

- **Pod groups with an oversized Pod.** With `PodIntegrationVerifyRoleRequests`, a group member that requests more than its role's PodSet stays gated. The group can then never become `PodsReady`, and `waitForPodsReady` evicts and requeues the Workload up to the requeue limit. See [pod-group: Role-hash forgery: requests are verified before ungating](pod-group.md#role-hash-forgery-requests-are-verified-before-ungating).
- **SparkApplication `SUBMISSION_FAILED`** no longer finishes the Workload, so an application the operator resubmits stays under `waitForPodsReady` (see [integration-spark](integration-spark.md)).
- **Recovery-timeout eviction left quota reserved (issue-14811, fixed by pr-17147; v0.20.2 / v0.19.9).** A JobSet `Recreate` restart recreated already-succeeded child Jobs, lowering the reclaimable count; a `PodsReadyTimeout` eviction with `underlyingCause: WaitForRecovery` then suspended the JobSet, but the job reconciler kept failing on the webhook-rejected `reclaimablePods` decrease before it reached the eviction step, so `Admitted`, `QuotaReserved` and `Evicted` stayed `True` and the Workload was never requeued. Details on [workload: `reclaimablePods` must not block eviction (pr-17147, fixes issue-14811)](workload.md#reclaimablepods-must-not-block-eviction-pr-17147-fixes-issue-14811).
- Known gap, open as of this snapshot: controller-manager memory grows during repeated JobSet `PodsReadyTimeout` / requeue cycles (issue-16629, reopened).

## `timeoutSeconds` is optional in the per-Workload annotation (pr-18446)

In the `kueue.x-k8s.io/wait-for-pods-ready` annotation (`WorkloadLevelWaitForPodsReady`) the field `timeoutSeconds` became optional, so an object can override only `recoveryTimeoutSeconds` and keep the cluster-level startup `timeout`. This continues the alpha2 plan of KEP-4803[^pr-18446]. The validation rules above ("`timeoutSeconds > 0`") now apply when the field is present. When the field is absent, `determineTimeouts` uses the cluster `timeout`[^pkg-controller-core-workload_controller.go-272f3f31].

## SparkApplication PodsReady

SparkApplication counts ready executor Pods of the current submission (not `status.executorState`), and with dynamic allocation waits for the starting executors before falling back to `minExecutors`; see [integration-spark: Elastic SparkApplication (v0.21.0)](integration-spark.md#elastic-sparkapplication-v0210)[^pr-18547][^pr-18772].

## Related pages

- [gang-scheduling](gang-scheduling.md) — why all-or-nothing matters and the eviction flow.
- [failure-recovery](failure-recovery.md) — zombie Pod handling that interacts with `WaitForRecovery`.
- [integration-plain-pod](integration-plain-pod.md) — Pod-group readiness rules.
- [feature-gates](feature-gates.md)
- [workload](workload.md)
- [integration-spark](integration-spark.md)
- [elastic-jobs](elastic-jobs.md) — slice selection for `PodsReady` during a scale-up.
- [integration-rayjob](integration-rayjob.md) — `RayClusterHeadPodReady`.
- [job-framework-interface](job-framework-interface.md) — `GenericJob.PodsReady` signature.
- [workload-lifecycle](workload-lifecycle.md) — eviction, `Requeued` and deactivation.

[^apis-config-v1beta2-defaults.go]: [`apis/config/v1beta2/defaults.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/config/v1beta2/defaults.go)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go)
[^pr-19965]: [PR #19965](https://github.com/kubernetes-sigs/kueue/pull/19965)
[^pkg-util-waitforpodsready-waitforpodsready.go]: [`pkg/util/waitforpodsready/waitforpodsready.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/util/waitforpodsready/waitforpodsready.go)
[^pkg-controller-jobframework-validation.go]: [`pkg/controller/jobframework/validation.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/validation.go)
[^pkg-controller-core-workload_controller.go]: [`pkg/controller/core/workload_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/workload_controller.go)
[^pr-17451]: [PR #17451](https://github.com/kubernetes-sigs/kueue/pull/17451)
[^issue-16366]: [issue #16366](https://github.com/kubernetes-sigs/kueue/issues/16366)
[^pr-20284]: [PR #20284](https://github.com/kubernetes-sigs/kueue/pull/20284)
[^pr-15372]: [PR #15372](https://github.com/kubernetes-sigs/kueue/pull/15372)
[^pr-15402]: [PR #15402](https://github.com/kubernetes-sigs/kueue/pull/15402)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^pr-16059]: [PR #16059](https://github.com/kubernetes-sigs/kueue/pull/16059)
[^pr-17610]: [PR #17610](https://github.com/kubernetes-sigs/kueue/pull/17610)
[^pr-17643]: [PR #17643](https://github.com/kubernetes-sigs/kueue/pull/17643)
[^pr-17591]: [PR #17591](https://github.com/kubernetes-sigs/kueue/pull/17591)
[^pkg-controller-jobframework-reconciler.go]: [`pkg/controller/jobframework/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/reconciler.go)
[^pkg-controller-jobframework-interface.go]: [`pkg/controller/jobframework/interface.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/interface.go)
[^pr-16754]: [PR #16754](https://github.com/kubernetes-sigs/kueue/pull/16754)
[^pkg-controller-jobs-job-job_controller.go]: [`pkg/controller/jobs/job/job_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/job/job_controller.go)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^pr-18446]: [PR #18446](https://github.com/kubernetes-sigs/kueue/pull/18446)
[^pr-18547]: [PR #18547](https://github.com/kubernetes-sigs/kueue/pull/18547)
[^pr-18772]: [PR #18772](https://github.com/kubernetes-sigs/kueue/pull/18772)
[^pr-17526]: [PR #17526](https://github.com/kubernetes-sigs/kueue/pull/17526)
[^pr-16971]: [PR #16971](https://github.com/kubernetes-sigs/kueue/pull/16971)
[^pr-20327]: [PR #20327](https://github.com/kubernetes-sigs/kueue/pull/20327)
[^pkg-controller-core-workload_controller.go-272f3f31]: [`pkg/controller/core/workload_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/workload_controller.go)
[^apis-kueue-v1beta2-workload_types.go-272f3f31]: [`apis/kueue/v1beta2/workload_types.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go)
[^pkg-controller-jobframework-utils.go]: [`pkg/controller/jobframework/utils.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/utils.go)
[^pkg-workload-workload.go]: [`pkg/workload/workload.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/workload.go)
[^pkg-cache-scheduler-cache.go]: [`pkg/cache/scheduler/cache.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/cache.go)
[^pkg-util-waitforpodsready-waitforpodsready.go-parse-a3b8]: [`pkg/util/waitforpodsready/waitforpodsready.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/util/waitforpodsready/waitforpodsready.go#L65-L120)
[^pkg-controller-jobframework-utils.go-newworkload-a3b8]: [`pkg/controller/jobframework/utils.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobframework/utils.go#L258-L272)
[^issue-19937]: [Issue #19937](https://github.com/kubernetes-sigs/kueue/issues/19937)
[^pr-19938]: [PR #19938](https://github.com/kubernetes-sigs/kueue/pull/19938)
[^pr-21441]: [PR #21441](https://github.com/kubernetes-sigs/kueue/pull/21441)
[^pkg-controller-jobframework-validation.go-228b-wfpr]: [`pkg/controller/jobframework/validation.go#L491-L504`](https://github.com/kubernetes-sigs/kueue/blob/228b26ad08dacbf52323bf1e0847acd7a78bf6e7/pkg/controller/jobframework/validation.go#L491-L504)
[^pkg-util-waitforpodsready-waitforpodsready.go-228b-parse]: [`pkg/util/waitforpodsready/waitforpodsready.go#L108-L158`](https://github.com/kubernetes-sigs/kueue/blob/228b26ad08dacbf52323bf1e0847acd7a78bf6e7/pkg/util/waitforpodsready/waitforpodsready.go#L108-L158)
[^pkg-controller-jobframework-utils.go-228b-newworkload]: [`pkg/controller/jobframework/utils.go#L258-L287`](https://github.com/kubernetes-sigs/kueue/blob/228b26ad08dacbf52323bf1e0847acd7a78bf6e7/pkg/controller/jobframework/utils.go#L258-L287)
[^pkg-controller-jobframework-reconciler.go-228b-sync]: [`pkg/controller/jobframework/reconciler.go#L1695-L1782`](https://github.com/kubernetes-sigs/kueue/blob/228b26ad08dacbf52323bf1e0847acd7a78bf6e7/pkg/controller/jobframework/reconciler.go#L1695-L1782)
[^pkg-features-kube_features.go-0d9e-disable]: [`pkg/features/kube_features.go#L1208-L1211`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go#L1208-L1211)
[^pkg-scheduler-scheduler.go-0d9e]: [`pkg/scheduler/scheduler.go#L890-L904`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/scheduler.go#L890-L904)
[^pkg-workload-workload.go-0d9e-fallback]: [`pkg/workload/workload.go#L1858-L1863`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/workload/workload.go#L1858-L1863)
[^pkg-controller-jobframework-reconciler.go-0d9e-sync]: [`pkg/controller/jobframework/reconciler.go#L1603-L1618`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/reconciler.go#L1603-L1618)
[^pkg-controller-jobs-leaderworkerset-leaderworkerset_reconciler.go-0d9e]: [`pkg/controller/jobs/leaderworkerset/leaderworkerset_reconciler.go#L520`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/leaderworkerset/leaderworkerset_reconciler.go#L520)
[^pkg-controller-jobs-statefulset-statefulset_reconciler.go-0d9e]: [`pkg/controller/jobs/statefulset/statefulset_reconciler.go#L369`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/statefulset/statefulset_reconciler.go#L369)
[^pkg-controller-jobs-disaggregatedset-disaggregatedset_reconciler.go-0d9e]: [`pkg/controller/jobs/disaggregatedset/disaggregatedset_reconciler.go#L333`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/disaggregatedset/disaggregatedset_reconciler.go#L333)
[^pkg-controller-jobframework-validation.go-0d9e]: [`pkg/controller/jobframework/validation.go#L481-L519`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/validation.go#L481-L519)
[^pkg-controller-jobframework-reconciler.go-0d9e-podsready]: [`pkg/controller/jobframework/reconciler.go#L2761-L2771`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/reconciler.go#L2761-L2771)
[^pkg-controller-jobs-job-job_controller.go-0d9e]: [`pkg/controller/jobs/job/job_controller.go#L441-L460`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/job/job_controller.go#L441-L460)
[^pkg-controller-jobs-sparkapplication-sparkapplication_controller.go-0d9e]: [`pkg/controller/jobs/sparkapplication/sparkapplication_controller.go#L460-L482`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/sparkapplication/sparkapplication_controller.go#L460-L482)
[^pkg-controller-jobs-pod-pod_controller.go-0d9e]: [`pkg/controller/jobs/pod/pod_controller.go#L567-L571`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/pod/pod_controller.go#L567-L571)
[^CHANGELOG-CHANGELOG-0.20.md-0d9e]: [`CHANGELOG/CHANGELOG-0.20.md#L401-L402`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.20.md#L401-L402)
[^CHANGELOG-CHANGELOG-0.19.md-0d9e]: [`CHANGELOG/CHANGELOG-0.19.md#L279-L280`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.19.md#L279-L280)
[^CHANGELOG-CHANGELOG-0.19.md-0d9e-pod]: [`CHANGELOG/CHANGELOG-0.19.md#L541`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.19.md#L541)
