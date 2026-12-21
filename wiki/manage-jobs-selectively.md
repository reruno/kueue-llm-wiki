---
type: Feature
title: Managing Jobs Selectively
description: "Kueue provides two configuration knobs — `manageJobsWithoutQueueName` and `managedJobsNamespaceSelector` — that together let cluster admins precisely control which jobs Kueue manages, scoped to namespaces rather than individual jobs."
tags: [operator-tooling]
sources:
  - id: keps-3589-manage-jobs-selectively-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/3589-manage-jobs-selectively/README.md
  - id: keps-3589-manage-jobs-selectively-kep.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/3589-manage-jobs-selectively/kep.yaml
  - id: pr-13375
    resource: https://github.com/kubernetes-sigs/kueue/pull/13375
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: pr-16982
    resource: https://github.com/kubernetes-sigs/kueue/pull/16982
  - id: pr-17843
    resource: https://github.com/kubernetes-sigs/kueue/pull/17843
  - id: pr-17869
    resource: https://github.com/kubernetes-sigs/kueue/pull/17869
  - id: issue-16974
    resource: https://github.com/kubernetes-sigs/kueue/issues/16974
  - id: pkg-controller-jobframework-reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/reconciler.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: pr-17989
    resource: https://github.com/kubernetes-sigs/kueue/pull/17989
  - id: pr-18592
    resource: https://github.com/kubernetes-sigs/kueue/pull/18592
  - id: apis-config-v1beta2-defaults.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/config/v1beta2/defaults.go
  - id: apis-config-v1beta2-configuration_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/config/v1beta2/configuration_types.go
  - id: pkg-config-validation.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/config/validation.go
  - id: pkg-controller-jobframework-utils.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/utils.go
  - id: pr-19270
    resource: https://github.com/kubernetes-sigs/kueue/pull/19270
  - id: pr-19306
    resource: https://github.com/kubernetes-sigs/kueue/pull/19306
  - id: pkg-cache-queue-inadmissible_workloads.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/queue/inadmissible_workloads.go
  - id: pkg-cache-queue-cluster_queue.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/queue/cluster_queue.go
  - id: pr-21370
    resource: https://github.com/kubernetes-sigs/kueue/pull/21370
generated: { by: kueue-llm-wiki/claude, at: "2026-12-21T09:44:51Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Managing Jobs Selectively

> **Stage: Stable**.[^keps-3589-manage-jobs-selectively-kep.yaml]

## The two configuration knobs

### manageJobsWithoutQueueName (boolean, default `false`)

When `false` (default): Kueue only manages jobs that carry the `kueue.x-k8s.io/queue-name` label.

When `true`: Kueue manages **all** jobs, even those without the label — suspending them and holding them until they are assigned a queue and admitted.

### managedJobsNamespaceSelector (LabelSelector, optional)

A namespace label selector that decides which namespaces Kueue manages at all; with `manageJobsWithoutQueueName: true`, unlabeled jobs are also managed only in matching namespaces.

[^keps-3589-manage-jobs-selectively-README.md]

If you do not set it, `SetDefaults_Configuration` sets `kubernetes.io/metadata.name NotIn [kube-system, <Kueue namespace>]`.[^apis-config-v1beta2-defaults.go] Configuration validation rejects a selector that matches `kube-system` or the Kueue namespace (`validateManagedJobsNamespaceSelector`). When the `pod` integration is on, the selector is also required.[^pkg-config-validation.go] See [configuration-api](configuration-api.md).

## Behavior matrix

The `ManagedJobsNamespaceSelectorAlwaysRespected` gate is GA since v0.19 and removed in v0.21, so this matrix has no gate column.[^pr-17989]

| `manageJobsWithoutQueueName` | Namespace matches `managedJobsNamespaceSelector` | Job with `queue-name` | Job without `queue-name` |
|---|---|---|---|
| `false` | yes | managed | not managed |
| `false` | no | not managed | not managed |
| `true` | yes | managed | managed |
| `true` | no | not managed | not managed |

A nil selector matches all namespaces (`namespaceMatchesSelector`).[^pkg-controller-jobframework-utils.go]

**Stale API comment.** The Go doc comment of `ManagedJobsNamespaceSelector` (`apis/config/v1beta2/configuration_types.go:55`) still says that, for non-Pod integrations, a job with a `queue-name` label is always managed. That was the behaviour before the gate went GA. The reconciler code below wins. PR #19270 notes this and leaves the comment unchanged.[^apis-config-v1beta2-configuration_types.go][^pr-19270]

## Where the code checks the selector

| Place | Code | What it does |
|---|---|---|
| Job reconciler | [`reconcileNamespaceSelector`, `pkg/controller/jobframework/reconciler.go:559`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/reconciler.go#L559), called from `ReconcileGenericJob` at [line 438](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/reconciler.go#L438) | Skips every job in a namespace that does not match, with or without a `queue-name` label. A Namespace that is not in the cache yet makes the reconcile return an error and retry (pr-16982). |
| Job reconciler | `shouldIgnoreJobWithoutQueueName`, same file | With `manageJobsWithoutQueueName: true`, checks the selector again for a job without a `queue-name`. |
| Suspend default (webhooks) | [`ApplyDefaultForSuspend`, `pkg/controller/jobframework/defaults.go:38`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/defaults.go#L38) | Does not suspend a job in a namespace that does not match, so the job runs without Kueue (pr-19270, v0.21). Before, the webhook suspended it and nothing unsuspended it. |
| `managedBy` default (webhooks) | [`ApplyDefaultForManagedBy`, `pkg/controller/jobframework/defaults.go:156`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/defaults.go#L156) | Does not set `spec.managedBy: kueue.x-k8s.io/multikueue` for a job in a namespace that does not match (pr-19306, v0.21). |
| LocalQueue and priority defaults | `ApplyDefaultLocalQueue`, `ApplyDefaultWorkloadPriorityClass`, same file | Do not add the default `queue-name` or priority class in a namespace that does not match (pr-13375). The priority class default applies only when the [`WorkloadPriorityClassDefaulting`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go#L1440) gate is on (Alpha in v0.18, Beta and on by default since v0.20). |
| Suspend decision | [`WorkloadShouldBeSuspended`, `pkg/controller/jobframework/utils.go:128`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/utils.go#L128) | Returns `true` for any job with a `queue-name` (and no managed ancestor). It checks the selector only for jobs without a `queue-name`. The StatefulSet, Deployment, LeaderWorkerSet and DisaggregatedSet webhooks and reconcilers call it directly, so for them a queued object outside the selector is still handled (pr-19270 keeps this on purpose). |

[^pr-19270][^pr-19306]

## Common operator patterns

**Pattern 1 — exclude system namespaces**:
```yaml
managedJobsNamespaceSelector:
  matchExpressions:
  - key: kubernetes.io/metadata.name
    operator: NotIn
    values: [kube-system, kueue-system, monitoring]
```

**Pattern 2 — opt-in per namespace**:
```yaml
managedJobsNamespaceSelector:
  matchLabels:
    kueue.x-k8s.io/managed-namespace: "true"
```

Only namespaces explicitly labeled by the admin are subject to quota enforcement. Users cannot bypass quotas by moving workloads to an unlabeled namespace.[^keps-3589-manage-jobs-selectively-README.md]

## Deprecation: podOptions.namespaceSelector

The old `integrations.podOptions.namespaceSelector` field, which applied only to Pod/Deployment/StatefulSet integrations, is deprecated in favor of the global `managedJobsNamespaceSelector`. It was removed in the `v1beta2` API migration.[^keps-3589-manage-jobs-selectively-README.md]

## Integration webhooks default-exclude system namespaces (v0.18)

As of v0.18 the integration **webhooks** themselves carry a `namespaceSelector` that excludes `kube-system` and Kueue's install namespace by default, for *all* workload integrations (previously only Pod/Deployment/StatefulSet) — see [webhooks](webhooks.md) ([PR #11192](https://github.com/kubernetes-sigs/kueue/pull/11192)). For Helm installs the default webhook `namespaceSelector` is derived from `managedJobsNamespaceSelector` when set, otherwise it falls back to a `NotIn [kube-system, .Release.Namespace]` expression. This means the namespace selector now gates both *whether Kueue manages a job* (this page's knobs) and *whether the webhook even fires*.

## kueue-populator inherits `managedJobsNamespaceSelector`

The experimental `kueue-populator` component (`cmd/experimental/kueue-populator/`) used to take its own separate Helm value for the namespace selector. [PR #11218](https://github.com/kubernetes-sigs/kueue/pull/11218) (fixes [issue #7852](https://github.com/kubernetes-sigs/kueue/issues/7852)) makes its Helm chart read Kueue's manager config (`controllerManagerConfigYaml`) and copy `managedJobsNamespaceSelector` into the populator config, so the populator operates on the same namespaces as the controller by default. An explicit `kueuePopulator.config.managedJobsNamespaceSelector` override is still honored to restrict the populator independently.

History: [PR #21370](https://github.com/kubernetes-sigs/kueue/pull/21370) removed `cmd/experimental/kueue-populator` from the Kueue repository. The `kubernetes-sigs/kueue-addons` repository now has the populator and its chart. This wiki does not check that repository. The release note of the PR is "ACTION REQUIRED": a user who installs Kueue through the populator chart with `kueue.enabled: true` must install Kueue from the `kueue` chart before an upgrade past v0.21.[^pr-21370]

## Defaulting webhooks respect the selector (v0.20.0)

Before [PR #13375](https://github.com/kubernetes-sigs/kueue/pull/13375), LocalQueue defaulting ignored `managedJobsNamespaceSelector` for every integration except Pod. In an excluded namespace that had a `default` LocalQueue, a Job got `queue-name: default`, was suspended, and then was never reconciled. Since v0.20.0 both defaulting paths check the selector: `ApplyDefaultLocalQueue` (#13375) and `ApplyDefaultWorkloadPriorityClass` (#15851, also v0.18.10). Jobs in excluded namespaces are left unchanged. See [local-queue-defaulting](local-queue-defaulting.md) and [workload-priority: Defaulting respects the namespace selector](workload-priority.md#defaulting-respects-the-namespace-selector)[^pr-13375][^CHANGELOG-CHANGELOG-0.20.md].

## Common pitfall

A job is not managed by Kueue if:
1. It has no `kueue.x-k8s.io/queue-name` label, AND
2. `manageJobsWithoutQueueName` is `false` OR the namespace doesn't match the selector.

The job starts immediately without any quota check. A job with a `queue-name` label in a namespace that does not match is not managed either. `ManagedJobsNamespaceSelectorAlwaysRespected` made sure jobs in non-opted-in namespaces are never managed, even if someone labels them by hand. It was Alpha in 0.13 and Beta (on) in 0.15. It was **GA and locked on since v0.19.0** (#13021) and is removed in v0.21 (pr-17989), so the reconciler always checks the selector[^pkg-features-kube_features.go][^CHANGELOG-CHANGELOG-0.19.md]. **Correction (2026-10-28)**: this paragraph said the gate has to be enabled.

## The reconciler's Namespace read retries on a cache miss

To apply the selector, `ReconcileGenericJob` reads the job's Namespace from the informer cache. On `NotFound` it used to return without error, so a job seen before its Namespace reached the cache stayed suspended with no Workload until a later event or informer resync. Since [PR #16982](https://github.com/kubernetes-sigs/kueue/pull/16982) the error is returned and the job is requeued with backoff. Releases: `main`, release-0.20 (pr-17843) and release-0.19 (pr-17869). None is in the v0.20.3 / v0.19.10 notes. Details: [job-framework-interface: A Namespace missing from the cache requeues the job](job-framework-interface.md#a-namespace-missing-from-the-cache-requeues-the-job)[^pr-16982][^issue-16974][^pkg-controller-jobframework-reconciler.go].

## Interaction with LocalQueue defaulting

[local-queue-defaulting](local-queue-defaulting.md) injects the queue-name label into jobs before the webhook decides whether to manage them. If defaulting is active, `manageJobsWithoutQueueName` becomes less relevant for the namespaces that have a `default` LocalQueue.[^keps-3589-manage-jobs-selectively-README.md]

## The `ManagedJobsNamespaceSelectorAlwaysRespected` gate is removed (pr-17989)

The gate was GA and `LockToDefault` since v0.19 (#13021), and that PR already removed every `features.Enabled(...)` read, so the "disabled" row of the behaviour matrix above can no longer happen. The gate definition was deleted from main (v0.21) two releases later, following the normal feature-gate lifecycle; nothing in the code read it[^pr-17989]. The behaviour matrix above shows the only behaviour that is left: with a selector set, jobs in non-matching namespaces are never managed, even when labeled.

## Inadmissible-Workload requeue retries Namespace lookup failures (pr-18592)

This section is about the ClusterQueue `spec.namespaceSelector`, not about `managedJobsNamespaceSelector`. The worker that re-queues inadmissible Workloads reads the Namespace of each Workload. It moves a Workload back to the active heap only if the Namespace labels match the `spec.namespaceSelector` of its ClusterQueue.[^pkg-cache-queue-inadmissible_workloads.go][^pkg-cache-queue-cluster_queue.go] A lookup failure (including `NotFound`, which with informer-backed reads can be a transient cache miss) used to be skipped silently, consuming the notification and leaving an otherwise eligible Workload pending until another event. Now failures are retried while the worker context is live, with a per-request exponential delay from 5s capped at 2 minutes (state forgotten after a successful pass); the notification batch period is unchanged (default 1s; configurable when the `ConfigurableInadmissibleWorkloadRequeuer` gate is on, Beta and on by default since v0.21). Workload backoff is checked before the Namespace fetch, and eligible Workloads in other ClusterQueues or Cohort children still progress when one lookup fails[^pr-18592].

## Related pages

- [local-queue](local-queue.md)
- [local-queue-defaulting](local-queue-defaulting.md)
- [webhooks](webhooks.md)
- [cluster-queue](cluster-queue.md)
- [integrations](integrations.md)
- [integration-plain-pod](integration-plain-pod.md)
- [configuration-api](configuration-api.md) — where `manageJobsWithoutQueueName` and `managedJobsNamespaceSelector` sit in the Configuration.

[^keps-3589-manage-jobs-selectively-kep.yaml]: [`keps/3589-manage-jobs-selectively/kep.yaml`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/3589-manage-jobs-selectively/kep.yaml)
[^keps-3589-manage-jobs-selectively-README.md]: [`keps/3589-manage-jobs-selectively/README.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/3589-manage-jobs-selectively/README.md)
[^pr-13375]: [PR #13375](https://github.com/kubernetes-sigs/kueue/pull/13375)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^pr-16982]: [PR #16982](https://github.com/kubernetes-sigs/kueue/pull/16982)
[^issue-16974]: [issue #16974](https://github.com/kubernetes-sigs/kueue/issues/16974)
[^pkg-controller-jobframework-reconciler.go]: [`pkg/controller/jobframework/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/reconciler.go)
[^pr-17989]: [PR #17989](https://github.com/kubernetes-sigs/kueue/pull/17989)
[^pr-18592]: [PR #18592](https://github.com/kubernetes-sigs/kueue/pull/18592)
[^apis-config-v1beta2-defaults.go]: [`apis/config/v1beta2/defaults.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/config/v1beta2/defaults.go#L135)
[^apis-config-v1beta2-configuration_types.go]: [`apis/config/v1beta2/configuration_types.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/config/v1beta2/configuration_types.go#L55)
[^pkg-config-validation.go]: [`pkg/config/validation.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/config/validation.go#L841)
[^pkg-controller-jobframework-utils.go]: [`pkg/controller/jobframework/utils.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/utils.go#L157)
[^pr-19270]: [PR #19270](https://github.com/kubernetes-sigs/kueue/pull/19270)
[^pr-19306]: [PR #19306](https://github.com/kubernetes-sigs/kueue/pull/19306)
[^pkg-cache-queue-inadmissible_workloads.go]: [`pkg/cache/queue/inadmissible_workloads.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/queue/inadmissible_workloads.go#L183-L223)
[^pkg-cache-queue-cluster_queue.go]: [`pkg/cache/queue/cluster_queue.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/queue/cluster_queue.go#L338-L342)
[^pr-21370]: [PR #21370](https://github.com/kubernetes-sigs/kueue/pull/21370)
