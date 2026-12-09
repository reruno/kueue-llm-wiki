---
type: Feature
title: Visibility API
description: "The Visibility API is an aggregated-apiserver extension at `visibility.kueue.x-k8s.io` that exposes pending-workload information per local-queue and cluster-queue. It lets tenants see their queue position without needing direct read access to the Workload CRD."
tags: [operator-tooling]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-14411
    resource: https://github.com/kubernetes-sigs/kueue/pull/14411
  - id: pr-16485
    resource: https://github.com/kubernetes-sigs/kueue/pull/16485
  - id: pr-16342
    resource: https://github.com/kubernetes-sigs/kueue/pull/16342
  - id: apis-visibility-v1beta2-types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/visibility/v1beta2/types.go
  - id: pkg-visibility-storage-utils.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/visibility/storage/utils.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
generated: { by: kueue-llm-wiki/agent, at: "2026-10-28T00:00:00Z" }
---

# Visibility API

## Why it's a separate API

Reading all Workloads to answer "where am I in line" is expensive at scale. The Visibility API exposes derived, aggregated views (pending list, position, counts) on top of Kueue's in-memory queues — serving them from the kueue-controller-manager directly. Tenants query `kubectl get --raw /apis/visibility.kueue.x-k8s.io/v1beta2/namespaces/<ns>/localqueues/<lq>/pendingworkloads` or `/apis/visibility.kueue.x-k8s.io/v1beta2/clusterqueues/<cq>/pendingworkloads` instead of listing all Workloads. **Correction (2026-10-21)**: this page previously showed a `v1beta1` path; `visibility.kueue.x-k8s.io/v1beta1` is unserved from v0.20 and its package was deleted on main by pr-16485, so only `v1beta2` exists[^pr-16485][^apis-visibility-v1beta2-types.go]. The serving gate is `VisibilityOnDemand` (Alpha 0.6, Beta/on since 0.9).

## Evolution

- The feature started as alpha under the `QueueVisibility` feature gate ([issue #1102](https://github.com/kubernetes-sigs/kueue/issues/1102) — Add `QueueVisibility` to featureGate).
- Position-in-queue report was added ([issue #1657](https://github.com/kubernetes-sigs/kueue/issues/1657)).
- Integration tests landed ([issue #1377](https://github.com/kubernetes-sigs/kueue/issues/1377)) and HA of the extension apiserver was considered ([issue #1510](https://github.com/kubernetes-sigs/kueue/issues/1510)).
- Cohort-level visibility was proposed ([issue #2272](https://github.com/kubernetes-sigs/kueue/issues/2272)) but closed as not planned.
- "Deprecate the `QueueVisibility` feature gate and corresponding API" ([issue #2256](https://github.com/kubernetes-sigs/kueue/issues/2256)) marks the transition from the older aggregated approach to the new server implementation.
- Cross-namespace / cross-LocalQueue visibility fetches were extended ([issue #10575](https://github.com/kubernetes-sigs/kueue/issues/10575)).

## Caveats

- **Snapshot locking.** The snapshot that serves the API is shared with the scheduler's cache. Holding the lock for long while serving a large cohort was a performance concern ([issue #1098](https://github.com/kubernetes-sigs/kueue/issues/1098) — Release the lock as soon as possible when computing the snapshot for CQ visibility).
- **Port collision.** Visibility and pprof endpoints both landed on 8082 originally ([issue #2226](https://github.com/kubernetes-sigs/kueue/issues/2226)).
- **Staleness.** A deleted Workload could still appear as pending until the next snapshot refresh ([issue #1555](https://github.com/kubernetes-sigs/kueue/issues/1555)).
- **Discovery failures.** "Failed to get resource list for visibility.kueue.x-k8s.io/v1alpha1" ([issue #1519](https://github.com/kubernetes-sigs/kueue/issues/1519)) is the canonical "apiserver can't reach the extension" symptom, usually a Service/Endpoints misconfiguration.

## Configuration: bind port and address (`--visibility-server-port` removed)

The visibility server's bind port and address are configured through the Kueue Configuration API under `visibilityServer` (`bindPort`, default `configapi.DefaultVisibilityBindPort`; `bindAddress`), read in `pkg/visibility/server.go`.

- **`--visibility-server-port` flag removed (action-required).** [PR #11309](https://github.com/kubernetes-sigs/kueue/pull/11309) deletes the deprecated controller-manager flag. Installations that still pass `--visibility-server-port` must drop it and set `visibilityServer.bindPort` in the Configuration instead before upgrading.
- **`bindAddress` regression fixed.** During the port-defaulting refactor in #11323 the `o.SecureServing.BindAddress = net.ParseIP(*cfg.VisibilityServer.BindAddress)` assignment was accidentally dropped, so a configured `visibilityServer.bindAddress` (e.g. `127.0.0.1`) was silently ignored and the server kept binding to the default `0.0.0.0`. [PR #11341](https://github.com/kubernetes-sigs/kueue/pull/11341) restores it. Gotcha: the bug only manifested when `visibilityServer.bindPort` was *also* set — with `bindPort` left default, the address was applied correctly.

## Response shape (v1beta2)

`GET .../pendingworkloads` returns a `PendingWorkloadsSummary` whose `items` are `PendingWorkload{metadata, priority, localQueueName, positionInClusterQueue, positionInLocalQueue}` (positions start at 0). Query parameters (`PendingWorkloadOptions`): `offset` (default 0) and `limit` (default 1000)[^apis-visibility-v1beta2-types.go].

## Fixes in v0.20

- **Nil priority panicked the endpoint (pr-14411, v0.20.0; cherry-picks requested for 0.19/0.18).** `newPendingWorkload` (`pkg/visibility/storage/utils.go`) dereferenced `*wlInfo.Obj.Spec.Priority`. `Workload.Spec.Priority` is a `*int32` that is legitimately nil for a Workload created with no global default priority class and no pod priority class — in practice a user-supplied prebuilt Workload ("BYOW"), since Kueue-created Workloads get a priority. The apiserver panic filter turned it into a `500`/`ServiceUnavailable`, so **one such pending Workload broke the CQ and LQ endpoints for every caller** until it was admitted or deleted. Now uses `priority.Priority(wl)`, which resolves nil to `constants.DefaultPriority`, like the rest of the codebase. Rule: never dereference `Spec.Priority` directly[^pr-14411].
- **`positionInLocalQueue` inflated across namespaces (#14431, v0.20.0).** On the ClusterQueue endpoint, two LocalQueues in different namespaces with the same name (for example the auto-created `default` LocalQueue) were counted as one queue, inflating positions. LocalQueue identity must be namespace+name[^CHANGELOG-CHANGELOG-0.20.md].

The cert-manager visibility e2e test no longer deletes the first Job's Workload by hand: since #11596 deleting a Job with orphan propagation releases quota on its own (pr-16342, test-only).


## Model revisit

"Revisit the model for cache management and visibility server" ([issue #10553](https://github.com/kubernetes-sigs/kueue/issues/10553)) — an open thread about whether the cache needs reshaping to serve visibility cheaply at larger cluster scales.

## Related pages

- [cluster-queue](cluster-queue.md) — where pending queues live.
- [cohort](cohort.md) — cohort-scoped views.
- [local-queue](local-queue.md) — tenant-facing view.
- [metrics](metrics.md) — complementary Prometheus surface.
- [api-versions](api-versions.md) — v1beta1 removal.
- [kueuectl](kueuectl.md) — `kueuectl list workload`/pending views built on this API.

[^pr-16485]: [PR #16485](https://github.com/kubernetes-sigs/kueue/pull/16485)
[^apis-visibility-v1beta2-types.go]: [`apis/visibility/v1beta2/types.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/visibility/v1beta2/types.go)
[^pr-14411]: [PR #14411](https://github.com/kubernetes-sigs/kueue/pull/14411)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
