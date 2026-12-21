---
type: Feature
title: LocalQueue Defaulting
description: "If a LocalQueue named `default` exists in a namespace, the job webhooks add the label `kueue.x-k8s.io/queue-name: default` to new jobs without a queue name; the `LocalQueueDefaulting` gate went GA in v0.17 and is removed."
tags: [operator-tooling]
sources:
  - id: keps-2936-local-queue-defaulting-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/2936-local-queue-defaulting/README.md
  - id: keps-2936-local-queue-defaulting-kep.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/2936-local-queue-defaulting/kep.yaml
  - id: pr-13375
    resource: https://github.com/kubernetes-sigs/kueue/pull/13375
  - id: pkg-controller-jobframework-defaults.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/defaults.go
  - id: pkg-cache-queue-manager.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/manager.go
  - id: pkg-controller-jobframework-validation.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/validation.go
  - id: pkg-controller-jobframework-base_webhook.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/base_webhook.go
  - id: site-data-featuregates-removed_feature_list.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/site/data/featuregates/removed_feature_list.yaml
  - id: pr-17865
    resource: https://github.com/kubernetes-sigs/kueue/pull/17865
  - id: pr-17989
    resource: https://github.com/kubernetes-sigs/kueue/pull/17989
  - id: CHANGELOG-CHANGELOG-0.21.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.21.md
  - id: pr-15851
    resource: https://github.com/kubernetes-sigs/kueue/pull/15851
  - id: pkg-controller-jobs-pod-pod_webhook.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/pod/pod_webhook.go
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.19.md
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.20.md
  - id: issue-20626
    resource: https://github.com/kubernetes-sigs/kueue/issues/20626
  - id: pkg-controller-core-localqueue_controller.go-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/localqueue_controller.go#L258-L270
  - id: pkg-cache-queue-manager.go-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/queue/manager.go#L533-L539
generated: { by: kueue-llm-wiki/claude, at: "2026-12-21T09:44:51Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# LocalQueue Defaulting

> **Stage: Stable** — Feature gate `LocalQueueDefaulting`, GA in v0.17.[^keps-2936-local-queue-defaulting-kep.yaml] The gate is now in the list of removed gates, so defaulting is always on. Do not set the gate.[^site-data-featuregates-removed_feature_list.yaml]

## Purpose

Without LocalQueue defaulting, users must explicitly label every job with `kueue.x-k8s.io/queue-name`. This requirement surprises new users and complicates onboarding. LocalQueue defaulting removes the burden for namespaces where a single queue is appropriate for all users.[^keps-2936-local-queue-defaulting-README.md]

## How it works

1. The cluster admin creates a [local-queue](local-queue.md) named `default` in each namespace that should benefit from defaulting.
2. (Historical) The `LocalQueueDefaulting` gate was required before GA; it is now removed and defaulting is always on — do not set it.
3. Kueue's mutating webhook checks every new job: if the job lacks `kueue.x-k8s.io/queue-name` and a `default` LocalQueue exists in the job's namespace, the webhook injects `kueue.x-k8s.io/queue-name: default`.

## The code path

Each job webhook except the Pod webhook calls `IntegrationManager.ApplyDefaultLocalQueue`[^pkg-controller-jobframework-defaults.go] ([`defaults.go:60`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/defaults.go#L60)). The shared `BaseWebhook` does it for the simple integrations[^pkg-controller-jobframework-base_webhook.go]. The Pod webhook has its own code. It first checks `managedJobsNamespaceSelector` and the Kueue-managed owner. Then it adds `queue-name: default` if the Pod has no queue name and a `default` LocalQueue exists.[^pkg-controller-jobs-pod-pod_webhook.go] `ApplyDefaultLocalQueue` adds the label only when all of these are true:

1. A LocalQueue named `default` is in the queue manager for the namespace: `Manager.DefaultLocalQueueExist`[^pkg-cache-queue-manager.go] ([`manager.go:533`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/manager.go#L533)).
2. The job has no queue name.
3. The owner of the job is not managed by Kueue. A child Job of a managed JobSet does not get its own queue name.
4. The namespace matches `managedJobsNamespaceSelector`. The webhook reads the Namespace only at this step.

The queue manager does not hold a LocalQueue whose `stopPolicy` is not `None` (see [local-queue](local-queue.md#active-condition-reasons)). So while the `default` LocalQueue is held, the webhook does not add the label to new jobs.[^pkg-controller-core-localqueue_controller.go-354e][^pkg-cache-queue-manager.go-354e]

**Known limitation: a held `default` LocalQueue lets jobs run outside Kueue ([issue #20626](https://github.com/kubernetes-sigs/kueue/issues/20626)).** With `stopPolicy: Hold` or `HoldAndDrain` on the `default` LocalQueue, a new job without a queue name gets no label and is not suspended. It starts at once, without a Workload and without quota. After the LocalQueue resumes, the job is already running, so the label cannot be added, and the job stays outside Kueue. Two more effects come from the same lookup:[^issue-20626]

- `validateUpdateForQueueName` accepts an update that removes the queue name, because it also sees no `default` LocalQueue.
- With `manageJobsWithoutQueueName: true`, the job is suspended but gets no queue name. Thus, it waits for a LocalQueue that it does not reference.

The issue expects the job to get `queue-name: default`, stay suspended, and wait until the LocalQueue resumes. The `managedBy` lookup had the same root cause and now reads the scheduler cache, which keeps held LocalQueues. PR #20627 proposes the same change for the default LocalQueue lookup.[^issue-20626]

### Updates to running workloads (pr-17865)

For Deployment, StatefulSet, LeaderWorkerSet and DisaggregatedSet, the webhook applies the default on an update only when `CanApplyDefaultLocalQueue` allows it ([`defaults.go:88`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/defaults.go#L88)): the object has no ready replicas, or the old object had `queue-name: default`. Before pr-17865, the webhook added the label to a running object, and the validation then rejected the update, because a running object cannot get a queue name. So after a user created a `default` LocalQueue, every update to a running Deployment, StatefulSet or LeaderWorkerSet without the label failed. If a running object had `queue-name: default` and an update drops it, the webhook adds it again. The fix shipped in v0.21.0[^pr-17865][^CHANGELOG-CHANGELOG-0.21.md]. It also shipped in v0.19.12 and v0.20.5.[^CHANGELOG-CHANGELOG-0.19.md][^CHANGELOG-CHANGELOG-0.20.md]

### The label cannot be removed

In a namespace with a `default` LocalQueue, the update validation rejects an update that removes the queue name: "queue-name must not be empty in namespace with default queue" (`validateUpdateForQueueName`[^pkg-controller-jobframework-validation.go], [`validation.go:250`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/validation.go#L250)).

The `default` LocalQueue must be created manually by the admin — Kueue does not create it automatically.[^keps-2936-local-queue-defaulting-README.md]

## Interaction with manageJobsWithoutQueueName

`manageJobsWithoutQueueName` and `LocalQueueDefaulting` should not be used together. When LocalQueueDefaulting is active, Kueue adds the queue-name label before the webhook decides whether to manage the job — so `manageJobsWithoutQueueName` is redundant and may produce unexpected behavior.[^keps-2936-local-queue-defaulting-README.md]

## Interaction with manage-jobs-selectively

[manage-jobs-selectively](manage-jobs-selectively.md) (`managedJobsNamespaceSelector`) restricts which namespaces are subject to Kueue management. LocalQueueDefaulting works within whatever namespace scope is already filtered by the selector — it only injects the label; it does not override the namespace selector.[^keps-2936-local-queue-defaulting-README.md]

## Common setup pattern

1. Label user namespaces with a selector (for `managedJobsNamespaceSelector`).
2. Create a `default` LocalQueue in each labeled namespace pointing to the appropriate [cluster-queue](cluster-queue.md).

Users can submit jobs without any Kueue-specific labels and they will be automatically queued.

## Namespace selector is now consistently respected

`ManagedJobsNamespaceSelectorAlwaysRespected` (GA since 0.19) applies to both defaulting paths. v0.21.0 removed this gate; remove it from the feature gates before the upgrade, or Kueue fails to start (pr-17989)[^pr-17989][^CHANGELOG-CHANGELOG-0.21.md]. `ApplyDefaultLocalQueue` was fixed first ([PR #13375](https://github.com/kubernetes-sigs/kueue/pull/13375), v0.20.0). Before that fix, the Job and `BaseWebhook` defaulters injected `queue-name: default` even in namespaces **excluded** by `managedJobsNamespaceSelector`; only the Pod webhook checked first. The labelled Job was then suspended, but the reconciler ignores excluded namespaces, so the Job hung suspended. The selector check now runs inside `ApplyDefaultLocalQueue`, after the cheap checks (a `default` LocalQueue exists, no queue name, owner not Kueue-managed). A Namespace read error is returned from the webhook[^pr-13375][^pkg-controller-jobframework-defaults.go]. **Correction (2026-10-21)**: the "Interaction with manage-jobs-selectively" section above described the intended behaviour; on releases before v0.20.0 defaulting did *not* respect the selector. The WorkloadPriorityClass defaulting path followed later, returning Namespace read errors from the webhook the same way; see [workload-priority: Defaulting respects the namespace selector](workload-priority.md#defaulting-respects-the-namespace-selector)[^pr-15851].

## Related pages

- [local-queue](local-queue.md)
- [cluster-queue](cluster-queue.md)
- [webhooks](webhooks.md)
- [manage-jobs-selectively](manage-jobs-selectively.md)
- [integrations](integrations.md)

[^keps-2936-local-queue-defaulting-kep.yaml]: [`keps/2936-local-queue-defaulting/kep.yaml`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/2936-local-queue-defaulting/kep.yaml)
[^keps-2936-local-queue-defaulting-README.md]: [`keps/2936-local-queue-defaulting/README.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/2936-local-queue-defaulting/README.md)
[^pr-13375]: [PR #13375](https://github.com/kubernetes-sigs/kueue/pull/13375)
[^pkg-controller-jobframework-defaults.go]: [`pkg/controller/jobframework/defaults.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/defaults.go)
[^pr-15851]: [PR #15851](https://github.com/kubernetes-sigs/kueue/pull/15851)
[^site-data-featuregates-removed_feature_list.yaml]: [`site/data/featuregates/removed_feature_list.yaml`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/site/data/featuregates/removed_feature_list.yaml#L121)
[^pkg-cache-queue-manager.go]: [`pkg/cache/queue/manager.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/manager.go)
[^pkg-controller-jobframework-validation.go]: [`pkg/controller/jobframework/validation.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/validation.go)
[^pkg-controller-jobframework-base_webhook.go]: [`pkg/controller/jobframework/base_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/base_webhook.go#L79)
[^pr-17865]: [PR #17865](https://github.com/kubernetes-sigs/kueue/pull/17865)
[^pr-17989]: [PR #17989](https://github.com/kubernetes-sigs/kueue/pull/17989)
[^CHANGELOG-CHANGELOG-0.21.md]: [`CHANGELOG/CHANGELOG-0.21.md`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.21.md)
[^pkg-controller-jobs-pod-pod_webhook.go]: [`pkg/controller/jobs/pod/pod_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/pod/pod_webhook.go#L118-L164)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`, v0.19.12 (#17865)](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.19.md#L234)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`, v0.20.5 (#18159)](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.20.md#L352)
[^issue-20626]: [issue #20626](https://github.com/kubernetes-sigs/kueue/issues/20626)
[^pkg-controller-core-localqueue_controller.go-354e]: [`pkg/controller/core/localqueue_controller.go` L258-L270](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/localqueue_controller.go#L258-L270)
[^pkg-cache-queue-manager.go-354e]: [`pkg/cache/queue/manager.go` L533-L539](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/queue/manager.go#L533-L539)
