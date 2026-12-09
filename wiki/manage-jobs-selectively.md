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
generated: { by: kueue-llm-wiki/agent, at: "2026-11-24T00:00:00Z" }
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

## Behavior matrix

| `manageJobsWithoutQueueName` | `managedJobsNamespaceSelector` | `ManagedJobsNamespaceSelectorAlwaysRespected` gate | Result |
|---|---|---|---|
| `false` | not set / set | any | Only labeled jobs managed (only in matching namespaces when the selector is set) |
| `true` | not set | any | All jobs managed in all namespaces |
| `true` | set | disabled | All labeled jobs managed everywhere; unlabeled jobs managed only in matching namespaces |
| `true` | set | **enabled** | Jobs in non-matching namespaces not managed at all (even if labeled); jobs in matching namespaces managed per `manageJobsWithoutQueueName` |

[^keps-3589-manage-jobs-selectively-README.md]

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

## Defaulting webhooks respect the selector (v0.20.0)

Before [PR #13375](https://github.com/kubernetes-sigs/kueue/pull/13375), LocalQueue defaulting ignored `managedJobsNamespaceSelector` for every integration except Pod. In an excluded namespace that had a `default` LocalQueue, a Job got `queue-name: default`, was suspended, and then was never reconciled. Since v0.20.0 both defaulting paths check the selector: `ApplyDefaultLocalQueue` (#13375) and `ApplyDefaultWorkloadPriorityClass` (#15851, also v0.18.10). Jobs in excluded namespaces are left unchanged. See [local-queue-defaulting](local-queue-defaulting.md) and [workload-priority: Defaulting respects the namespace selector](workload-priority.md#defaulting-respects-the-namespace-selector)[^pr-13375][^CHANGELOG-CHANGELOG-0.20.md].

## Common pitfall

A job is not managed by Kueue if:
1. It has no `kueue.x-k8s.io/queue-name` label, AND
2. `manageJobsWithoutQueueName` is `false` OR the namespace doesn't match the selector.

The job starts immediately without any quota check. `ManagedJobsNamespaceSelectorAlwaysRespected` makes sure jobs in non-opted-in namespaces are never managed, even if someone labels them by hand. It was Alpha in 0.13 and Beta (on) in 0.15. It is **GA and locked on since v0.19.0** (#13021), so the reconciler always checks the selector[^pkg-features-kube_features.go][^CHANGELOG-CHANGELOG-0.19.md]. **Correction (2026-10-28)**: this paragraph said the gate has to be enabled.

## The reconciler's Namespace read retries on a cache miss

To apply the selector, `ReconcileGenericJob` reads the job's Namespace from the informer cache. On `NotFound` it used to return without error, so a job seen before its Namespace reached the cache stayed suspended with no Workload until a later event or informer resync. Since [PR #16982](https://github.com/kubernetes-sigs/kueue/pull/16982) the error is returned and the job is requeued with backoff. Releases: `main`, release-0.20 (pr-17843) and release-0.19 (pr-17869). None is in the v0.20.3 / v0.19.10 notes. Details: [job-framework-interface: A Namespace missing from the cache requeues the job](job-framework-interface.md#a-namespace-missing-from-the-cache-requeues-the-job)[^pr-16982][^issue-16974][^pkg-controller-jobframework-reconciler.go].

## Interaction with LocalQueue defaulting

[local-queue-defaulting](local-queue-defaulting.md) injects the queue-name label into jobs before the webhook decides whether to manage them. If defaulting is active, `manageJobsWithoutQueueName` becomes less relevant for the namespaces that have a `default` LocalQueue.[^keps-3589-manage-jobs-selectively-README.md]

## The `ManagedJobsNamespaceSelectorAlwaysRespected` gate is removed (pr-17989)

The gate was GA and `LockToDefault` since v0.19 (#13021), and that PR already removed every `features.Enabled(...)` read, so the "disabled" row of the behaviour matrix above can no longer happen. The gate definition was deleted from main (v0.21) two releases later, following the normal feature-gate lifecycle; nothing in the code read it[^pr-17989]. In the matrix, read the **enabled** row as the only behaviour: with a selector set, jobs in non-matching namespaces are never managed, even when labeled.

## Inadmissible-Workload requeue retries Namespace lookup failures (pr-18592)

The worker that re-queues inadmissible Workloads reads each Workload's Namespace to evaluate the selector. A lookup failure (including `NotFound`, which with informer-backed reads can be a transient cache miss) used to be skipped silently, consuming the notification and leaving an otherwise eligible Workload pending until another event. Now failures are retried while the worker context is live, with a per-request exponential delay from 5s capped at 2 minutes (state forgotten after a successful pass); the 1s notification batching is unchanged. Workload backoff is checked before the Namespace fetch, and eligible Workloads in other ClusterQueues or Cohort children still progress when one lookup fails[^pr-18592].

## Related pages

- [local-queue](local-queue.md)
- [local-queue-defaulting](local-queue-defaulting.md)
- [webhooks](webhooks.md)
- [cluster-queue](cluster-queue.md)
- [integrations](integrations.md)
- [integration-plain-pod](integration-plain-pod.md)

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
