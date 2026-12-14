---
type: Reference
title: Configuration API
description: "The Kueue manager Configuration (`config.kueue.x-k8s.io/v1beta2`): each section and its important fields, the defaults, the validation rules, and the place where the manager reads each section."
tags: [operator-tooling]
sources:
  - id: apis-config-v1beta2-configuration_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/config/v1beta2/configuration_types.go
  - id: apis-config-v1beta2-defaults.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/config/v1beta2/defaults.go
  - id: apis-config-v1beta2-groupversion_info.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/config/v1beta2/groupversion_info.go
  - id: pkg-config-config.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/config/config.go
  - id: pkg-config-validation.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/config/validation.go
  - id: pkg-config-metrics.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/config/metrics.go
  - id: cmd-kueue-app-server.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go
  - id: pkg-visibility-server.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/visibility/server.go
  - id: pkg-util-waitforpodsready-waitforpodsready.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/waitforpodsready/waitforpodsready.go
  - id: config-components-manager-controller_manager_config.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/config/components/manager/controller_manager_config.yaml
  - id: CHANGELOG-CHANGELOG-0.21.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.21.md
  - id: pr-16485
    resource: https://github.com/kubernetes-sigs/kueue/pull/16485
  - id: pr-13224
    resource: https://github.com/kubernetes-sigs/kueue/pull/13224
  - id: pr-15371
    resource: https://github.com/kubernetes-sigs/kueue/pull/15371
  - id: pr-19384
    resource: https://github.com/kubernetes-sigs/kueue/pull/19384
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go
  - id: pr-20963
    resource: https://github.com/kubernetes-sigs/kueue/pull/20963
  - id: pkg-controller-core-core.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/core.go
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T16:00:48Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Configuration API

The Kueue manager reads one `Configuration` object from a file at startup. The file is usually the `controller_manager_config.yaml` key of the `kueue-manager-config` ConfigMap, which the manager gets with `--config`. The object has no CRD and no controller: the manager reads it one time, and a change needs a restart.

The API group is `config.kueue.x-k8s.io`. The only version is `v1beta2` (`apis/config/v1beta2`).[^apis-config-v1beta2-groupversion_info.go] v0.21 removed `v1beta1` and its Go packages for the `kueue`, `config` and `visibility` APIs (pr-16485).[^pr-16485][^CHANGELOG-CHANGELOG-0.21.md] Older docs and generated pages that show `config.kueue.x-k8s.io/v1beta1` are stale. For the version history of the other Kueue APIs, see [api-versions](api-versions.md).

## How the manager loads the Configuration

`loadAndValidateConfig` in `cmd/kueue/app/server.go` does these steps:[^cmd-kueue-app-server.go]

1. `config.Load` (`pkg/config/config.go:250`) decodes the file with a strict decoder (`serializer.EnableStrict`), so an unknown field is an error. The decoder applies the defaults. Without `--config`, `Load` only applies the defaults.[^pkg-config-config.go] Then the manager logs the encoded Configuration at `V(1)`, before it loads the gates.[^cmd-kueue-app-server.go]
2. `addTo` copies the manager fields (leader election, metrics and health bind addresses, pprof, controller concurrency, cache sync timeout) into the controller-runtime `ctrl.Options`. It also limits the cache of Secrets to the Kueue namespace and strips `managedFields` from all cached objects.[^pkg-config-config.go]
3. `features.LoadAndValidateFeatureGates` (`pkg/features/kube_features.go`) sets the gates from `featureGates` or from `--feature-gates`, not both.[^pkg-features-kube_features.go] PR #20963 moved this function from `pkg/config` to `pkg/features`.[^pr-20963] See [feature-gates](feature-gates.md#how-kueue-registers-loads-and-checks-gates).
4. `scheme.Default(&cfg)` runs again. Defaults that depend on a gate now see the configured gates.
5. `config.Validate` (`pkg/config/validation.go:102`) checks the object. On an error the manager exits.[^pkg-config-validation.go]
6. The manager logs the version and the gates at `V(1)`.

## Top-level fields

The table lists each field of `Configuration` (`apis/config/v1beta2/configuration_types.go:35`), its default from `SetDefaults_Configuration` (`apis/config/v1beta2/defaults.go:77`), and where the manager uses it.[^apis-config-v1beta2-configuration_types.go][^apis-config-v1beta2-defaults.go][^cmd-kueue-app-server.go]

| Field | Default | Read by | Details |
|---|---|---|---|
| `namespace` | The namespace in `/var/run/secrets/kubernetes.io/serviceaccount/namespace`, else `kueue-system` | Webhook Service DNS name, Secret cache, MultiKueue, default `managedJobsNamespaceSelector` | |
| `webhook`, `leaderElection`, `metrics`, `health`, `pprofBindAddress`, `controller`, `tls` | See [Manager fields](#manager-fields-controllermanager) | `addTo`, `AddWebhookSettingsTo`, `configureMetricsAndWebhooks` | Inline `ControllerManager` struct |
| `manageJobsWithoutQueueName` | `false` | Job reconcilers and webhooks (`jobframework.WithManageJobsWithoutQueueName`, `server.go:566`) | [manage-jobs-selectively](manage-jobs-selectively.md) |
| `managedJobsNamespaceSelector` | `kubernetes.io/metadata.name NotIn [kube-system, <namespace>]` | Job reconcilers and webhooks (`server.go:581`) | [manage-jobs-selectively](manage-jobs-selectively.md) |
| `internalCertManagement` | `enable: true`, `webhookServiceName: kueue-webhook-service`, `webhookSecretName: kueue-webhook-server-cert` | Certificate setup (`server.go:180`, `server.go:840`) | [security-authn-authz](security-authn-authz.md) |
| `waitForPodsReady` | Always set (see below) | Scheduler, job reconcilers, workload controller | [wait-for-pods-ready](wait-for-pods-ready.md) |
| `clientConnection` | `qps: 1000`, `burst: 1000` | The REST client rate limiter (`server.go:891`), the lease client, MultiKueue worker clients | [performance-and-scale](performance-and-scale.md) |
| `integrations` | `frameworks: ["batch/job"]` | `IntegrationManager` (`server.go:452`, `server.go:569`) | [integrations](integrations.md) |
| `multiKueue` | `gcInterval: 1m`, `origin: multikueue`, `workerLostTimeout: 15m`, `dispatcherName: kueue.x-k8s.io/multikueue-dispatcher-all-at-once` | MultiKueue controllers (`server.go:520`) | [multikueue](multikueue.md) |
| `fairSharing` | None (nil means off) | Scheduler cache and scheduler (`server.go:263`, `server.go:653`) | [fair-sharing](fair-sharing.md) |
| `admissionFairSharing` | `usageSamplingInterval: 5m`, only when the section is set | Queue manager, scheduler cache, scheduler (`server.go:266`) | [admission-fair-sharing](admission-fair-sharing.md) |
| `inadmissibleWorkloadRequeuer` | `batchPeriod: 1s`, only when `ConfigurableInadmissibleWorkloadRequeuer` is on | `qcache.NewRequeuer` (`server.go:292`) | [queueing-strategy](queueing-strategy.md) |
| `resources` | `transformations[].strategy: Retain` | Scheduler cache, queue manager, DRA mapper (`server.go:231`-`260`) | [resource-transformer](resource-transformer.md), [dra](dra.md) |
| `featureGates` | None | `LoadAndValidateFeatureGates` | [feature-gates](feature-gates.md) |
| `objectRetentionPolicies` | None (nil means no automatic deletion) | Workload controller (`pkg/controller/core/core.go:131`), job reconcilers (`server.go:576`)[^pkg-controller-core-core.go] | [workload-garbage-collection](workload-garbage-collection.md) |
| `visibilityServer` | `bindPort: 8082`; the bind address stays empty (all interfaces) | `pkg/visibility/server.go:148`[^pkg-visibility-server.go] | [visibility-api](visibility-api.md) |

The default manifest (`config/components/manager/controller_manager_config.yaml`) sets values that differ from the code defaults. For example, it sets `clientConnection.qps: 300` and `burst: 500`, and enables many more `integrations.frameworks`.[^config-components-manager-controller_manager_config.yaml] When you read a default, check if it comes from the code or from the manifest.

The field `quotaReleaseStrategy` (or `scheduling.quotaReleaseStrategy`) is not in the API. PR #13224 added it, and PR #15371 removed it before a release.[^pr-13224][^pr-15371]

## Manager fields (`ControllerManager`)

| Field | Default | Notes |
|---|---|---|
| `webhook.port` | `9443` | `webhook.certDir` defaults to `/tmp/k8s-webhook-server/serving-certs`. |
| `metrics.bindAddress` | `:8443` | `"0"` turns metrics off. The server is always HTTPS (`config.MetricsServerOptions`).[^pkg-config-metrics.go] |
| `metrics.accessControlMode` | `Delegated`, only when `MetricsAccessControl` is on | `None` turns off authentication and needs a loopback IP and port. With the gate off, setting the field is an error. See [metrics](metrics.md). |
| `metrics.enableClusterQueueResources` | `false` | Adds the ClusterQueue resource usage and quota metrics. |
| `metrics.customLabels` | None | At most 20 entries; at most 2 with `sourceKind: Workload`; `sourceKind` defaults to `ClusterQueue`. Gated by `CustomMetricLabels`. |
| `metrics.localQueueMetrics` | `enable: true` | Gated by `LocalQueueMetrics`. |
| `health.healthProbeBindAddress` | `:8081` | |
| `leaderElection` | `resourceName: c1f6bfd2.kueue.x-k8s.io`, `resourceLock: leases`, plus the component-base defaults (`leaderElect: true`, 15s lease, 10s renew deadline, 2s retry) | The manager sets `LeaderElectionReleaseOnCancel` when leader election is on. |
| `controller.groupKindConcurrency` | None | Map of `Kind.group` to worker count. |
| `controller.cacheSyncTimeout` | None (controller-runtime default) | |
| `tls` | None | `minVersion`, `cipherSuites`, `curvePreferences` for the webhook, metrics and visibility servers. Read only when `TLSOptions` is on (GA). |

## `waitForPodsReady`

`SetDefaults_Configuration` always sets `waitForPodsReady`, so the feature is on by default. There is no `enable` field. The `DisableWaitForPodsReady` gate (deprecated, removal planned in 0.23) turns it off: `waitforpodsready.Enabled` returns `false` when the gate is on.[^apis-config-v1beta2-defaults.go][^pkg-util-waitforpodsready-waitforpodsready.go]

| Field | Default |
|---|---|
| `timeout` | `30m` |
| `blockAdmission` | `false` |
| `recoveryTimeout` | The value of `timeout`; `0s` turns the check off |
| `requeuingStrategy.timestamp` | `Eviction` (other value: `Creation`) |
| `requeuingStrategy.backoffBaseSeconds` | `60` |
| `requeuingStrategy.backoffMaxSeconds` | `3600` |
| `requeuingStrategy.backoffLimitCount` | nil (requeue without limit) |
| `maxTimeoutOnWorkload` | `2h`; the upper limit for the per-Workload `kueue.x-k8s.io/wait-for-pods-ready` annotation |
| `unscheduledTimeout` | nil; needs the `WaitForPodsReadyUnscheduledTimeout` gate |

## `multiKueue`

| Field | Default | Notes |
|---|---|---|
| `gcInterval` | `1m` | `0` turns the garbage collector off. |
| `origin` | `multikueue` | The value of the `kueue.x-k8s.io/multikueue-origin` label on remote objects. Must be a valid label value. |
| `workerLostTimeout` | `15m` | |
| `dispatcherName` | `kueue.x-k8s.io/multikueue-dispatcher-all-at-once` | The other built-in value is `kueue.x-k8s.io/multikueue-dispatcher-incremental`. |
| `incrementalDispatcherConfig.stepSize` | `3`, only with the incremental dispatcher | At least 1. Ignored when `MultiKueueIncrementalDispatcherConfig` is off. |
| `externalFrameworks[].name` | None | `Kind.version.group`. Requires `MultiKueueAdaptersForCustomJobs`. |
| `clusterProfile.accessProviders` | None | `credentialsProviders` is deprecated and mutually exclusive with it. |

## `resources`

| Field | Notes |
|---|---|
| `excludeResourcePrefixes` | Kueue drops requests whose name starts with a prefix from quota accounting. |
| `quotaCheckStrategy` | `BlockUndeclared` or `IgnoreUndeclared`. Read only when the `QuotaCheckStrategy` gate is on. `IgnoreUndeclared` together with `excludeResourcePrefixes` is an error. |
| `transformations` | See [resource-transformer](resource-transformer.md). |
| `deviceClassMappings` | Maps DeviceClasses to quota resource names, with optional `counter` and `capacity` sources. See [dra](dra.md). |
| `excludeDeviceClassNames` | At most 16 DeviceClasses that Kueue does not charge. Requires `KueueDRAExcludeDeviceClasses`; a name here must not be in `deviceClassMappings`. |

## Validation

`config.Validate` calls one function for each section (`pkg/config/validation.go:102`).[^pkg-config-validation.go] The important rules:

- **`integrations`**: `frameworks` must not be empty. Each name must be a registered integration, with no duplicate GVK. Each `externalFrameworks` entry must be `Kind.version.group` and must not repeat a built-in GVK. `annotationKeysToCopy` must not use the `kueue.x-k8s.io` domain or its subdomains, also when the `AnnotationKeysToCopy` gate is off.
- **`managedJobsNamespaceSelector`**: must be a valid selector and must not match `kube-system` or the Kueue namespace. With the `pod` integration, it is required.
- **`waitForPodsReady`**: `timeout` must be positive. `recoveryTimeout`, `unscheduledTimeout` and the backoff values must not be negative. `unscheduledTimeout` must not exceed `timeout` and needs its gate. `maxTimeoutOnWorkload` must be positive. `WaitForPodsReadyUnscheduledTimeout` or `WorkloadLevelWaitForPodsReady` together with `DisableWaitForPodsReady` is an error.
- **`fairSharing.preemptionStrategies`**: required when the section is set. Only `[LessThanOrEqualToFinalShare]`, `[LessThanInitialShare]` or `[LessThanOrEqualToFinalShare, LessThanInitialShare]` are valid.
- **`admissionFairSharing`**: `usageHalfLifeTime` and `resourceWeights` must not be negative; `usageSamplingInterval` must be positive.
- **`clientConnection`**: `qps: 0` is an error. A negative `qps` turns rate limiting off. With a positive `qps`, `burst` must be positive.
- **`internalCertManagement`**: the Service name must be a DNS-1035 label and the Secret name a DNS-1123 subdomain.
- **`multiKueue`**: durations must not be negative. `incrementalDispatcherConfig` is valid only with the incremental dispatcher.
- **`resources`**: see the table above and [resource-transformer](resource-transformer.md). With `ReservedResourceNameValidation` on (Beta, on by default), `pods` is not allowed as a transformation resource. It is also not allowed as a DRA mapping name when `KueueDRAIntegration` is on too.
- **`metrics`**: custom label names must match `^[a-zA-Z][a-zA-Z0-9_]*$`. `sourceLabelKey` and `sourceAnnotationKey` are mutually exclusive. A Workload label needs 1 to 12 `trackedValues`; other kinds allow at most 16.
- **`inadmissibleWorkloadRequeuer.batchPeriod`**: greater than `0s` and at most `10m` (pr-19384).[^pr-19384]
- **`visibilityServer`**: `bindAddress` must be an IP address; `bindPort` must be 1 to 65535.
- **`tls`**: the values must parse, and `cipherSuites` is not allowed with `minVersion: VersionTLS13`.
- **`objectRetentionPolicies`**: durations must not be negative.

A validation error stops the manager with `os.Exit`. This is why Kueue adds a gate before it makes validation stricter, for example `ReservedResourceNameValidation` (see [feature-gates](feature-gates.md)).

## Related pages

- [feature-gates](feature-gates.md) — how `featureGates` is applied, and the gates that control Configuration fields.
- [manage-jobs-selectively](manage-jobs-selectively.md) — `manageJobsWithoutQueueName` and `managedJobsNamespaceSelector`.
- [resource-transformer](resource-transformer.md) — `resources.transformations`.
- [wait-for-pods-ready](wait-for-pods-ready.md), [multikueue](multikueue.md), [fair-sharing](fair-sharing.md), [admission-fair-sharing](admission-fair-sharing.md), [dra](dra.md), [metrics](metrics.md), [workload-garbage-collection](workload-garbage-collection.md), [visibility-api](visibility-api.md).
- [labels-and-annotations](labels-and-annotations.md) — the Kueue-owned keys that some fields name, for example the MultiKueue origin label.

[^apis-config-v1beta2-groupversion_info.go]: [`apis/config/v1beta2/groupversion_info.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/config/v1beta2/groupversion_info.go#L30)
[^pr-16485]: [PR #16485](https://github.com/kubernetes-sigs/kueue/pull/16485)
[^CHANGELOG-CHANGELOG-0.21.md]: [`CHANGELOG/CHANGELOG-0.21.md`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.21.md)
[^cmd-kueue-app-server.go]: [`cmd/kueue/app/server.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L772)
[^pkg-config-config.go]: [`pkg/config/config.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/config/config.go#L250)
[^pkg-config-validation.go]: [`pkg/config/validation.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/config/validation.go#L102)
[^apis-config-v1beta2-configuration_types.go]: [`apis/config/v1beta2/configuration_types.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/config/v1beta2/configuration_types.go#L35)
[^apis-config-v1beta2-defaults.go]: [`apis/config/v1beta2/defaults.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/config/v1beta2/defaults.go#L77)
[^config-components-manager-controller_manager_config.yaml]: [`config/components/manager/controller_manager_config.yaml`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/config/components/manager/controller_manager_config.yaml)
[^pr-13224]: [PR #13224](https://github.com/kubernetes-sigs/kueue/pull/13224)
[^pr-15371]: [PR #15371](https://github.com/kubernetes-sigs/kueue/pull/15371)
[^pkg-config-metrics.go]: [`pkg/config/metrics.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/config/metrics.go#L30)
[^pkg-util-waitforpodsready-waitforpodsready.go]: [`pkg/util/waitforpodsready/waitforpodsready.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/waitforpodsready/waitforpodsready.go#L32)
[^pr-19384]: [PR #19384](https://github.com/kubernetes-sigs/kueue/pull/19384)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go#L1742)
[^pr-20963]: [PR #20963](https://github.com/kubernetes-sigs/kueue/pull/20963)
[^pkg-controller-core-core.go]: [`pkg/controller/core/core.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/core.go#L131)
[^pkg-visibility-server.go]: [`pkg/visibility/server.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/visibility/server.go#L148)
