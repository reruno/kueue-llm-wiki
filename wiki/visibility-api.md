---
type: Feature
title: Visibility API
description: "The Visibility API (`visibility.kueue.x-k8s.io/v1beta2`) is an aggregated API server inside the `kueue-controller-manager` that lists the pending Workloads of a ClusterQueue or LocalQueue, in queue order, from the in-memory queue manager."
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
  - id: pkg-visibility-server.go-L74
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/visibility/server.go#L74
  - id: cmd-kueue-app-server.go-L362
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueue/app/server.go#L362
  - id: pkg-visibility-server.go-L84
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/visibility/server.go#L84
  - id: pkg-visibility-server.go-L106
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/visibility/server.go#L106
  - id: pkg-visibility-server.go-L68
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/visibility/server.go#L68
  - id: pkg-util-cert-cert.go-L45
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/util/cert/cert.go#L45
  - id: pr-16357
    resource: https://github.com/kubernetes-sigs/kueue/pull/16357
  - id: apis-config-v1beta2-defaults.go-L55
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/config/v1beta2/defaults.go#L55
  - id: pkg-visibility-server.go-L148
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/visibility/server.go#L148
  - id: config-components-visibility-apf-prioritylevelconfigurations.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/config/components/visibility-apf/prioritylevelconfigurations.yaml
  - id: pkg-visibility-storage-storage.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/visibility/storage/storage.go#L25
  - id: config-components-rbac-pending_workloads_cq_viewer_role.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/config/components/rbac/pending_workloads_cq_viewer_role.yaml
  - id: pkg-visibility-storage-utils.go-L28
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/visibility/storage/utils.go#L28
  - id: pkg-constants-constants.go-L43
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/constants/constants.go#L43
  - id: pkg-cache-queue-manager.go-L1198
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/queue/manager.go#L1198
  - id: pkg-cache-queue-cluster_queue.go-L755
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/queue/cluster_queue.go#L755
  - id: pkg-cache-queue-pending_workloads.go-L480
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/queue/pending_workloads.go#L480
  - id: pr-1679
    resource: https://github.com/kubernetes-sigs/kueue/pull/1679
  - id: pr-10672
    resource: https://github.com/kubernetes-sigs/kueue/pull/10672
  - id: CHANGELOG-CHANGELOG-0.9.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.9.md#L148
  - id: CHANGELOG-CHANGELOG-0.14.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.14.md#L304
  - id: CHANGELOG-CHANGELOG-0.15.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.15.md#L335
  - id: CHANGELOG-CHANGELOG-0.18.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.18.md#L682
  - id: pkg-visibility-storage-pending_workloads_cq.go-L64
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/visibility/storage/pending_workloads_cq.go#L64
  - id: pkg-visibility-storage-pending_workloads_lq.go-L65
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/visibility/storage/pending_workloads_lq.go#L65
  - id: pkg-visibility-storage-utils.go-L35
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/visibility/storage/utils.go#L35
  - id: config-components-visibility-service.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/config/components/visibility/service.yaml
  - id: pr-1554
    resource: https://github.com/kubernetes-sigs/kueue/pull/1554
generated: { by: kueue-llm-wiki/claude, at: "2026-12-21T09:44:51Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Visibility API

## Why it is a separate API

A list of all Workloads does not tell a user the position of a Workload in its queue, and it is expensive at scale. The Visibility API gives the pending Workloads of one queue, in the order that the scheduler uses. It reads the in-memory queue manager, not etcd. Thus, a tenant can see the queue position without read access to all Workload objects.

**Correction (2026-10-21)**: this page previously showed a `v1beta1` path. `visibility.kueue.x-k8s.io/v1beta1` is not served from v0.20, and pr-16485 deleted its package on main. Only `v1beta2` exists: the scheme registers only `visibilityv1beta2`, and the only APIService is `v1beta2.visibility.kueue.x-k8s.io`[^pr-16485][^apis-visibility-v1beta2-types.go][^pkg-visibility-server.go-L74].

## Architecture

```mermaid
flowchart LR
    U["kubectl get --raw / kueuectl"] --> A["kube-apiserver"]
    A -->|"APIService v1beta2.visibility.kueue.x-k8s.io<br/>Service visibility-server:443"| V["visibility server<br/>(port 8082 in the manager Pod)"]
    V --> S["pkg/visibility/storage<br/>pendingWorkloadsInCqREST / InLqREST"]
    S --> Q["qcache.Manager.PendingWorkloadsInfo"]
    Q --> C["ClusterQueue.Snapshot()<br/>active + inadmissible + inflight, sorted"]
```

- **Start-up.** `cmd/kueue/app/server.go` calls `visibility.CreateAndStartVisibilityServer` only when the `VisibilityOnDemand` gate is on (Alpha 0.6, Beta and on since 0.9)[^cmd-kueue-app-server.go-L362][^pkg-features-kube_features.go]. The function builds a `genericapiserver.RecommendedConfig`, installs the storage and runs the server until the context ends[^pkg-visibility-server.go-L84].
- **Server options.** Etcd is off (`o.Etcd = nil`). The admission plugins `MutatingAdmissionPolicy`, `ValidatingAdmissionPolicy`, `ResourceQuota`, `ValidatingAdmissionWebhook` and `MutatingAdmissionWebhook` are off. Authentication and authorization are delegated to the kube-apiserver. The server also uses the `tls` options of the Kueue configuration (`MinVersion`, cipher suites, curves). The `TLSOptions` gate for them is GA and locked on since 0.20[^pkg-visibility-server.go-L106].
- **Certificates.** With internal certificate management, the server reads `tls.crt` and `tls.key` from `/visibility-certs`. Otherwise it reads them from `/visibility`, where a user mounts a third-party certificate[^pkg-visibility-server.go-L68][^pkg-util-cert-cert.go-L45]. Since v0.21.0 (pr-16357), the APIService verifies the serving certificate: Kueue issues it and injects its CA into the APIService[^pr-16357].
- **Bind address.** `visibilityServer.bindPort` defaults to `8082` (`DefaultVisibilityBindPort`). `visibilityServer.bindAddress` is optional. The `visibility-server` Service maps port 443 to `targetPort` 8082[^apis-config-v1beta2-defaults.go-L55][^pkg-visibility-server.go-L148][^config-components-visibility-service.yaml].
- **Manifests.** `config/components/visibility` has the APIService, the Service, and a RoleBinding to `extension-apiserver-authentication-reader` in `kube-system`. `config/components/visibility-apf` adds an optional FlowSchema and PriorityLevelConfiguration named `visibility` (`nominalConcurrencyShares: 10`, `lendablePercent: 90`, 16 queues, `queueLengthLimit: 50`)[^config-components-visibility-apf-prioritylevelconfigurations.yaml].

## Endpoints and RBAC

`storage.NewStorage` registers four resources[^pkg-visibility-storage-storage.go]:

| Path under `/apis/visibility.kueue.x-k8s.io/v1beta2/` | Scope | User role (aggregated) |
|---|---|---|
| `clusterqueues/<cq>/pendingworkloads` | cluster | `pending-workloads-cq-viewer-role` (`get`, `list`, `watch` on `clusterqueues/pendingworkloads`) |
| `namespaces/<ns>/localqueues/<lq>/pendingworkloads` | namespace | `pending-workloads-lq-viewer-role` (`get`, `list`, `watch` on `localqueues/pendingworkloads`) |

Both roles aggregate to the `view`, `edit` and `admin` ClusterRoles, and carry the label `rbac.kueue.x-k8s.io/batch-admin: "true"`[^config-components-rbac-pending_workloads_cq_viewer_role.yaml]. The `clusterqueues` and `localqueues` resources exist only as parents of the subresources.

## How a request is served

1. `boundedLimitOffset` clamps `limit` to `[0, 100000]` (`MaxPendingWorkloadsLimit`) and `offset` to 0 or more. The default `limit` is 1000 (`DefaultPendingWorkloadsLimit`)[^pkg-visibility-storage-utils.go-L28][^pkg-constants-constants.go-L43].
2. `qcache.Manager.PendingWorkloadsInfo(cq)` returns `ClusterQueue.Snapshot()`. The snapshot copies the active heap, the inadmissible Workloads and the in-flight Workloads under a read lock. Then it sorts the copy without the lock, with the same comparison as the queue (and Admission Fair Sharing when it is on)[^pkg-cache-queue-manager.go-L1198][^pkg-cache-queue-cluster_queue.go-L755][^pkg-cache-queue-pending_workloads.go-L480].
3. **ClusterQueue endpoint.** If the ClusterQueue is not in the queue manager, the response is NotFound. The handler walks the sorted list to `offset + limit`, counts a position for each LocalQueue (namespace and name), and returns the items from `offset`[^pkg-visibility-storage-pending_workloads_cq.go-L64].
4. **LocalQueue endpoint.** The handler finds the ClusterQueue of the LocalQueue (NotFound if the LocalQueue is unknown). It keeps only the Workloads with the same namespace and `spec.queueName`, skips `offset` of them and returns up to `limit`. `positionInClusterQueue` is the index in the whole ClusterQueue list[^pkg-visibility-storage-pending_workloads_lq.go-L65].
5. `newPendingWorkload` builds each item. It copies name, namespace, creation time and owner references, and it resolves the priority with `priority.Priority`[^pkg-visibility-storage-utils.go-L35].

## Response shape (v1beta2)

`GET .../pendingworkloads` returns a `PendingWorkloadsSummary` whose `items` are `PendingWorkload{metadata, priority, localQueueName, positionInClusterQueue, positionInLocalQueue}` (positions start at 0). The item `metadata` has only `name`, `namespace`, `creationTimestamp` and `ownerReferences`. Query parameters (`PendingWorkloadOptions`): `offset` (default 0) and `limit` (default 1000, at most 100000)[^apis-visibility-v1beta2-types.go].

`kueuectl list workload` uses the ClusterQueue endpoint to fill its "Position in Queue" column with `positionInLocalQueue` (see [kueuectl](kueuectl.md)).

## Evolution

- The older `QueueVisibility` feature gate was a different feature. It wrote pending Workloads into the ClusterQueue status (`.status.pendingWorkloadsStatus`) ([issue #1102](https://github.com/kubernetes-sigs/kueue/issues/1102) — Add `QueueVisibility` to featureGate). The Visibility API on this page is the `VisibilityOnDemand` feature (Alpha in 0.6)[^pkg-features-kube_features.go].
- Position-in-queue report was added ([issue #1657](https://github.com/kubernetes-sigs/kueue/issues/1657)).
- Integration tests landed ([issue #1377](https://github.com/kubernetes-sigs/kueue/issues/1377)) and HA of the extension apiserver was considered ([issue #1510](https://github.com/kubernetes-sigs/kueue/issues/1510)). PR #1554 (v0.6) fixed #1510: every replica serves the API, because the controllers that feed the queue manager run on every replica. See [controller-manager: Leader election and replica roles](controller-manager.md#leader-election-and-replica-roles)[^pr-1554].
- Cohort-level visibility was proposed ([issue #2272](https://github.com/kubernetes-sigs/kueue/issues/2272)) but closed as not planned.
- "Deprecate the `QueueVisibility` feature gate and corresponding API" ([issue #2256](https://github.com/kubernetes-sigs/kueue/issues/2256)) replaced the ClusterQueue status field with the Visibility API. v0.9 deprecated `QueueVisibility`. v0.14 stopped serving it. v0.15 removed it from the configuration API[^CHANGELOG-CHANGELOG-0.9.md][^CHANGELOG-CHANGELOG-0.14.md][^CHANGELOG-CHANGELOG-0.15.md].
- A flaky e2e test ([issue #10575](https://github.com/kubernetes-sigs/kueue/issues/10575)) showed that the LocalQueue endpoint did not filter by namespace. PR #10672 added the namespace filter in `pendingWorkloadsInLqREST`[^pr-10672][^pkg-visibility-storage-pending_workloads_lq.go-L65].

## Caveats

- **Snapshot locking.** Holding the queue lock for long while it serves a large ClusterQueue was a performance concern ([issue #1098](https://github.com/kubernetes-sigs/kueue/issues/1098) — Release the lock as soon as possible when computing the snapshot for CQ visibility). Now `ClusterQueue.Snapshot()` holds the read lock only to copy the entries, and sorts the copy without the lock.
- **Port collision.** Visibility and pprof endpoints both landed on 8082 originally ([issue #2226](https://github.com/kubernetes-sigs/kueue/issues/2226)). The visibility server keeps 8082.
- **Staleness.** A deleted Workload could still appear as pending ([issue #1555](https://github.com/kubernetes-sigs/kueue/issues/1555)). The cause was a bug in the Workload controller: it did not remove a deleted Workload without a quota reservation from the queue manager. PR #1679 fixed it[^pr-1679]. Each request takes a new snapshot of the queue manager[^pkg-cache-queue-manager.go-L1198].
- **Discovery failures.** "Failed to get resource list for visibility.kueue.x-k8s.io/v1alpha1" ([issue #1519](https://github.com/kubernetes-sigs/kueue/issues/1519)) is the canonical "apiserver can't reach the extension" symptom, usually a Service/Endpoints misconfiguration.

## Configuration: bind port and address (`--visibility-server-port` removed)

The visibility server's bind port and address are configured through the Kueue Configuration API under `visibilityServer` (`bindPort`, default `8082` from `configapi.DefaultVisibilityBindPort`; `bindAddress`), read in `pkg/visibility/server.go`.

- **`--visibility-server-port` flag removed (action-required).** [PR #11309](https://github.com/kubernetes-sigs/kueue/pull/11309) removed the deprecated controller-manager flag in v0.18[^CHANGELOG-CHANGELOG-0.18.md]. Installations that still pass `--visibility-server-port` must drop it and set `visibilityServer.bindPort` in the Configuration instead before upgrading.
- **`bindAddress` regression fixed.** During the port-defaulting refactor in #11323 the `o.SecureServing.BindAddress = net.ParseIP(*cfg.VisibilityServer.BindAddress)` assignment was accidentally dropped, so a configured `visibilityServer.bindAddress` (e.g. `127.0.0.1`) was silently ignored and the server kept binding to the default `0.0.0.0`. [PR #11341](https://github.com/kubernetes-sigs/kueue/pull/11341) restores it. Gotcha: the bug only manifested when `visibilityServer.bindPort` was *also* set — with `bindPort` left default, the address was applied correctly.

## Fixes in v0.20

- **Nil priority panicked the endpoint (pr-14411, v0.20.0).** `newPendingWorkload` (`pkg/visibility/storage/utils.go`) dereferenced `*wlInfo.Obj.Spec.Priority`. `Workload.Spec.Priority` is a `*int32` that is legitimately nil for a Workload created with no global default priority class and no pod priority class — in practice a user-supplied prebuilt Workload ("BYOW"), since Kueue-created Workloads get a priority. The apiserver panic filter turned it into a `500`/`ServiceUnavailable`, so **one such pending Workload broke the CQ and LQ endpoints for every caller** until it was admitted or deleted. Now uses `priority.Priority(wl)`, which resolves nil to `constants.DefaultPriority`, like the rest of the codebase. Rule: never dereference `Spec.Priority` directly[^pr-14411].
- **`positionInLocalQueue` inflated across namespaces (#14431, v0.20.0).** On the ClusterQueue endpoint, two LocalQueues in different namespaces with the same name (for example the auto-created `default` LocalQueue) were counted as one queue, inflating positions. LocalQueue identity must be namespace+name[^CHANGELOG-CHANGELOG-0.20.md].

The cert-manager visibility e2e test no longer deletes the first Job's Workload by hand: since #11596 deleting a Job with orphan propagation releases quota on its own (pr-16342, test-only).


## Model revisit

"Revisit the model for cache management and visibility server" ([issue #10553](https://github.com/kubernetes-sigs/kueue/issues/10553)) — an open thread about whether the cache needs reshaping to serve visibility cheaply at larger cluster scales.

## Related pages

- [cluster-queue](cluster-queue.md) — where pending queues live.
- [cohort](cohort.md) — cohort-level visibility was proposed and not planned.
- [local-queue](local-queue.md) — tenant-facing view.
- [metrics](metrics.md) — complementary Prometheus surface.
- [api-versions](api-versions.md) — v1beta1 removal.
- [kueuectl](kueuectl.md) — `kueuectl list workload`/pending views built on this API.

[^pr-16485]: [PR #16485](https://github.com/kubernetes-sigs/kueue/pull/16485)
[^pr-1554]: [PR #1554](https://github.com/kubernetes-sigs/kueue/pull/1554)
[^apis-visibility-v1beta2-types.go]: [`apis/visibility/v1beta2/types.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/visibility/v1beta2/types.go)
[^pr-14411]: [PR #14411](https://github.com/kubernetes-sigs/kueue/pull/14411)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^pkg-visibility-server.go-L74]: [`pkg/visibility/server.go#L74`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/visibility/server.go#L74)
[^cmd-kueue-app-server.go-L362]: [`cmd/kueue/app/server.go#L362`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueue/app/server.go#L362)
[^pkg-visibility-server.go-L84]: [`pkg/visibility/server.go#L84`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/visibility/server.go#L84)
[^pkg-visibility-server.go-L106]: [`pkg/visibility/server.go#L106`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/visibility/server.go#L106)
[^pkg-visibility-server.go-L68]: [`pkg/visibility/server.go#L68`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/visibility/server.go#L68)
[^pkg-util-cert-cert.go-L45]: [`pkg/util/cert/cert.go#L45`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/util/cert/cert.go#L45)
[^pr-16357]: [PR #16357](https://github.com/kubernetes-sigs/kueue/pull/16357)
[^apis-config-v1beta2-defaults.go-L55]: [`apis/config/v1beta2/defaults.go#L55`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/config/v1beta2/defaults.go#L55)
[^pkg-visibility-server.go-L148]: [`pkg/visibility/server.go#L148`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/visibility/server.go#L148)
[^config-components-visibility-apf-prioritylevelconfigurations.yaml]: [`config/components/visibility-apf/prioritylevelconfigurations.yaml`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/config/components/visibility-apf/prioritylevelconfigurations.yaml)
[^pkg-visibility-storage-storage.go]: [`pkg/visibility/storage/storage.go#L25`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/visibility/storage/storage.go#L25)
[^config-components-rbac-pending_workloads_cq_viewer_role.yaml]: [`config/components/rbac/pending_workloads_cq_viewer_role.yaml`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/config/components/rbac/pending_workloads_cq_viewer_role.yaml)
[^pkg-visibility-storage-utils.go-L28]: [`pkg/visibility/storage/utils.go#L28`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/visibility/storage/utils.go#L28)
[^pkg-constants-constants.go-L43]: [`pkg/constants/constants.go#L43`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/constants/constants.go#L43)
[^pkg-cache-queue-manager.go-L1198]: [`pkg/cache/queue/manager.go#L1198`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/queue/manager.go#L1198)
[^pkg-cache-queue-cluster_queue.go-L755]: [`pkg/cache/queue/cluster_queue.go#L755`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/queue/cluster_queue.go#L755)
[^pkg-cache-queue-pending_workloads.go-L480]: [`pkg/cache/queue/pending_workloads.go#L480`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/queue/pending_workloads.go#L480)
[^pr-1679]: [PR #1679](https://github.com/kubernetes-sigs/kueue/pull/1679)
[^pr-10672]: [PR #10672](https://github.com/kubernetes-sigs/kueue/pull/10672)
[^CHANGELOG-CHANGELOG-0.9.md]: [`CHANGELOG/CHANGELOG-0.9.md#L148`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.9.md#L148)
[^CHANGELOG-CHANGELOG-0.14.md]: [`CHANGELOG/CHANGELOG-0.14.md#L304`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.14.md#L304)
[^CHANGELOG-CHANGELOG-0.15.md]: [`CHANGELOG/CHANGELOG-0.15.md#L335`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.15.md#L335)
[^CHANGELOG-CHANGELOG-0.18.md]: [`CHANGELOG/CHANGELOG-0.18.md#L682`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.18.md#L682)
[^pkg-visibility-storage-pending_workloads_cq.go-L64]: [`pkg/visibility/storage/pending_workloads_cq.go#L64`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/visibility/storage/pending_workloads_cq.go#L64)
[^pkg-visibility-storage-pending_workloads_lq.go-L65]: [`pkg/visibility/storage/pending_workloads_lq.go#L65`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/visibility/storage/pending_workloads_lq.go#L65)
[^pkg-visibility-storage-utils.go-L35]: [`pkg/visibility/storage/utils.go#L35`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/visibility/storage/utils.go#L35)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go)
[^config-components-visibility-service.yaml]: [`config/components/visibility/service.yaml`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/config/components/visibility/service.yaml)
