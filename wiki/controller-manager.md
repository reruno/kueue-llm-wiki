---
type: Concept
title: Controller Manager Startup
description: How the kueue-controller-manager binary starts, from flag parsing and configuration load to the manager, certificates, caches, indexers, controllers, webhooks, the scheduler, leader election and the health probes, in code order.
tags: [developer-workflow]
sources:
  - id: cmd-kueue-main.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/main.go
  - id: cmd-kueue-app-server.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go
  - id: pkg-config-config.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/config/config.go
  - id: pkg-config-validation.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/config/validation.go
  - id: apis-config-v1beta2-defaults.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/config/v1beta2/defaults.go
  - id: pkg-util-cert-cert.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/cert/cert.go
  - id: pkg-controller-core-core.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/core.go
  - id: pkg-controller-core-indexer-indexer.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/indexer/indexer.go
  - id: pkg-controller-jobframework-setup.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/setup.go
  - id: pkg-controller-core-leader_aware_reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/leader_aware_reconciler.go
  - id: pkg-webhooks-webhooks.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/webhooks/webhooks.go
  - id: pkg-scheduler-scheduler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/scheduler.go
  - id: pkg-util-roletracker-tracker.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/roletracker/tracker.go
  - id: pkg-debugger-debugger.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/debugger/debugger.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go
  - id: pr-19568
    resource: https://github.com/kubernetes-sigs/kueue/pull/19568
  - id: pr-16630
    resource: https://github.com/kubernetes-sigs/kueue/pull/16630
  - id: pr-20963
    resource: https://github.com/kubernetes-sigs/kueue/pull/20963
  - id: pr-1554
    resource: https://github.com/kubernetes-sigs/kueue/pull/1554
generated: { by: kueue-llm-wiki/claude, at: "2026-12-21T09:44:51Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Controller Manager Startup

Kueue runs as one binary, `kueue-controller-manager`. This page follows its startup in code order, with links to the code at commit `0d9e8990`. For the components that startup creates, see [architecture](architecture.md), [cache-architecture](cache-architecture.md) and [workload-lifecycle](workload-lifecycle.md).

## Entry point: `main` calls `app.Run`

`cmd/kueue/main.go` is 35 lines long. It makes a signal context and calls `app.Run(ctx, os.Args[1:])`. It exits with code 1 only when `Run` returns an error that is not `flag.ErrHelp`[^cmd-kueue-main.go].

The startup logic is in `cmd/kueue/app/server.go`. PR #19568 (merged 2026-11-30, v0.22 milestone, release note NONE) moved it there from `main.go`. The PR made each step return an error instead of a call to `os.Exit` or `ctrl.GetConfigOrDie()`. It guarded `metrics.Register()` with `sync.Once`, split the startup into helpers, and added the table test `TestRun` in `cmd/kueue/app/server_test.go`[^pr-19568]. Old line numbers in `cmd/kueue/main.go` from other sources do not apply after this change.

## Startup order

The table gives the steps of `runWithOptions` ([`cmd/kueue/app/server.go:146`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L146)) in order[^cmd-kueue-app-server.go].

| # | Step | Code |
| :--- | :--- | :--- |
| 0 | `init()` registers the API schemes: client-go, `scheduling/v1`, `resource/v1`, Kueue `v1beta2` and `v1alpha1`, the Configuration API, ProvisioningRequest, CapacityBuffer, ClusterProfile, and the `AddToScheme` of each job integration. | [`cmd/kueue/app/server.go:119`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L119) |
| 1 | Parse flags (`--config`, `--feature-gates`, `--kubeconfig`, zap flags) and set the logger. | [`cmd/kueue/app/server.go:738`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L738) |
| 2 | Load the Configuration, set the feature gates, apply the gate-dependent defaults, validate. | [`cmd/kueue/app/server.go:772`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L772) |
| 3 | Configure the metrics server, TLS options, the webhook server, the metrics certificate watcher, LocalQueue metrics and custom metric labels. | [`cmd/kueue/app/server.go:809`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L809) |
| 4 | Build the REST config: the user agent and one shared token-bucket rate limiter from `clientConnection.qps` and `burst`. | [`cmd/kueue/app/server.go:878`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L878) |
| 5 | If leader election is on, give the lease client its own rate limiter. | [`cmd/kueue/app/server.go:170`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L170) |
| 6 | If internal certificate management is on, bootstrap the certificates before the main manager exists. | [`cmd/kueue/app/server.go:180`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L180) |
| 7 | With `MultiKueueClusterProfile`, check for the ClusterProfile CRD and add its cache entry. | [`cmd/kueue/app/server.go:186`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L186) |
| 8 | Create the controller-runtime manager: `ctrl.NewManager(kubeConfig, options)`. | [`cmd/kueue/app/server.go:199`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L199) |
| 9 | Create the `RoleTracker` (leader election only). | [`cmd/kueue/app/server.go:204`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L204) |
| 10 | Add the certificate rotators for the webhook and the visibility server to the manager. | [`cmd/kueue/app/server.go:206`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L206) |
| 11 | Collect the options of the scheduler cache and the queue manager. Set up the DRA mapper, fair sharing, AFS, the WAS simulator and DeviceTaintRules when their gates are on. | [`cmd/kueue/app/server.go:214`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L214) |
| 12 | Create the scheduler cache: `schdcache.New`. | [`cmd/kueue/app/server.go:289`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L289) |
| 13 | Create the inadmissible Workload requeuer and add it to the manager as a runnable. | [`cmd/kueue/app/server.go:292`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L292) |
| 14 | Create the preemption expectations store and the queue manager: `qcache.NewManager(client, cCache, requeuer, ...)`. | [`cmd/kueue/app/server.go:297`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L297) |
| 15 | Create the `PreemptionLimitTracker` (`ConfigurablePreemptionLimits` only) and probe the ResourceSlice API. | [`cmd/kueue/app/server.go:304`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L304) |
| 16 | Register the field indexers. | [`cmd/kueue/app/server.go:311`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L311) |
| 17 | Start the debug dumper. It listens for `SIGUSR2`. | [`cmd/kueue/app/server.go:314`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L314) |
| 18 | Fetch the Kubernetes server version through discovery, and add the fetcher to the manager. | [`cmd/kueue/app/server.go:316`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L316) |
| 19 | Add the metrics certificate watcher (external certificates only). | [`cmd/kueue/app/server.go:321`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L321) |
| 20 | Register the `healthz` and `readyz` checks. | [`cmd/kueue/app/server.go:327`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L327) |
| 21 | On election, clear the follower gauge metrics and resync the cache and queue gauges. | [`cmd/kueue/app/server.go:331`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L331) |
| 22 | Set up the controllers: core, then the gated controllers, then the job integrations. | [`cmd/kueue/app/server.go:350`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L350) |
| 23 | Register the webhooks of the Kueue objects. | [`cmd/kueue/app/server.go:354`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L354) |
| 24 | Start the `CleanUpOnContext` goroutines of the queue manager and the cache. | [`cmd/kueue/app/server.go:358`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L358) |
| 25 | With `VisibilityOnDemand`, start the visibility server in a goroutine. An error cancels the context. | [`cmd/kueue/app/server.go:361`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L361) |
| 26 | Create the scheduler and add it to the manager. | [`cmd/kueue/app/server.go:371`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L371) |
| 27 | Start the manager, and wait for the manager or the visibility server to stop. | [`cmd/kueue/app/server.go:375`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L375) |

Steps 0 to 26 only build objects and register them. No reconciler, webhook or scheduling cycle runs before step 27.

## Configuration and feature gates

`loadAndValidateConfig` does four things in this order[^cmd-kueue-app-server.go][^pkg-config-config.go][^pkg-config-validation.go]:

1. `config.Load` ([`pkg/config/config.go:250`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/config/config.go#L250)) decodes the file with a strict decoder. Without `--config`, it uses the scheme defaults. `addTo` copies the leader election, metrics, pprof, health probe, controller and cache settings into `ctrl.Options`. The cache strips `managedFields` from all objects and limits the Secret cache to the Kueue namespace.
2. `features.LoadAndValidateFeatureGates` ([`pkg/features/kube_features.go:1742`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go#L1742)) sets the gates from `--feature-gates` or from `featureGates` in the Configuration. It does not merge them. If both are set, startup fails[^pkg-features-kube_features.go]. Before PR #20963, this function was `config.LoadAndValidateFeatureGates` in `pkg/config/validation.go`[^pr-20963].
3. `scheme.Default(&cfg)` runs again, so that defaults that depend on a gate see the final gate values.
4. `config.Validate` ([`pkg/config/validation.go:102`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/config/validation.go#L102)) checks `waitForPodsReady`, the integrations, MultiKueue, fair sharing, AFS, the client connection, internal certificates, resource transformations, DRA mappings, the namespace selector, retention policies, TLS, the visibility server, custom labels, metrics, the quota check strategy and the requeuer batch period.

After validation, Kueue logs the version and all feature gates at V(1).

Defaults from `apis/config/v1beta2/defaults.go`[^apis-config-v1beta2-defaults.go]:

| Setting | Default |
| :--- | :--- |
| `namespace` | `kueue-system` |
| Webhook port, certificate directory | `9443`, `/tmp/k8s-webhook-server/serving-certs` |
| Health probe bind address | `:8081` |
| Metrics bind address | `:8443` |
| Visibility server port | `8082` |
| Leader election: lease name, lock | `c1f6bfd2.kueue.x-k8s.io`, `leases` |
| Lease duration, renew deadline, retry period | 15 s, 10 s, 2 s |
| `clientConnection.qps`, `burst` | 1000, 1000 |
| `internalCertManagement.enable` | `true` |
| Webhook Service, Secret | `kueue-webhook-service`, `kueue-webhook-server-cert` |
| `waitForPodsReady.timeout` | 30 min |
| Inadmissible requeuer batch period | 1 s |

## Certificates

With `internalCertManagement.enable` (the default), Kueue makes and rotates its own certificates in two phases[^pkg-util-cert-cert.go][^cmd-kueue-app-server.go]:

1. `cert.BootstrapCerts` ([`pkg/util/cert/cert.go:66`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/cert/cert.go#L66)) runs before the main manager. It starts a small manager, makes the certificates, and blocks until the CA bundles are in the CRDs (for the conversion webhooks) and, with `VisibilityOnDemand`, in the visibility APIService.
2. `cert.ManageCerts` and `cert.ManageVisibilityCerts` add the rotators to the main manager for later rotation. The visibility server has its own Secret, because the rotator checks only the primary DNS name of a certificate.

The CA name is `kueue-ca`. The RBAC markers in `cert.go` scope `get` and `update` to the named webhook configurations, the five Kueue CRDs with conversion, and the visibility APIService.

If internal management is off, an external tool (for example cert-manager) supplies the certificates. The metrics server then reads `tls.crt` and `tls.key` from `/etc/kueue/metrics/certs` through a `certwatcher`[^cmd-kueue-app-server.go].

## Caches and queues

The scheduler cache (`schdcache.New`) and the queue manager (`qcache.NewManager`) get the same feature-dependent options: the role tracker, resource metrics, custom labels, LocalQueue metrics, the resource formatter, excluded resource prefixes and resource transformations. The cache also gets PodsReady tracking (`blockAdmission`), fair sharing, AFS, the DRA-backed resources, the WAS simulator factory and DeviceTaintRules. The queue manager also gets the requeuing timestamp of `waitForPodsReady` and the preemption expectations store. The queue manager takes the cache as its `StatusChecker`[^cmd-kueue-app-server.go]. See [cache-architecture](cache-architecture.md).

## Indexers

`setupIndexes` ([`cmd/kueue/app/server.go:398`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L398)) registers the field indexes before any controller starts[^cmd-kueue-app-server.go][^pkg-controller-core-indexer-indexer.go]:

1. Core indexes in `indexer.Setup` ([`pkg/controller/core/indexer/indexer.go:373`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/indexer/indexer.go#L373)): Workload by LocalQueue, ClusterQueue, quota reservation, RuntimeClass, AdmissionCheck, priority class and owner UID; LocalQueue by ClusterQueue; LimitRange by type. Gated indexes: Pod and Workload by slice name, Workload by ResourceClaimTemplate and extended resource, DeviceClass by extended resource name, and the DQO indexes.
2. ProvisioningRequest indexes, if the API is served.
3. CapacityBuffer indexes (`CapacityBufferACC`), TAS indexes (`TopologyAwareScheduling`), MultiKueue indexes (`MultiKueue`), and the ResourceSlice index, if the API is served.
4. The indexes of each enabled job integration, through `integrationManager.SetupIndexes`.

## Controllers

`setupControllers` ([`cmd/kueue/app/server.go:457`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L457)) registers the controllers in this order[^cmd-kueue-app-server.go][^pkg-controller-core-core.go]:

1. `core.SetupControllers` ([`pkg/controller/core/core.go:72`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/core.go#L72)): ResourceFlavor, AdmissionCheck, WorkloadPriorityClass, LocalQueue, Cohort, ClusterQueue and Workload. Then ResourceSlice (if the API is served), PreemptionConfig (`ConfigurablePreemptions`), PreemptionLimit (`ConfigurablePreemptionLimits`), the DynamicQuotaOrchestrator (`DynamicQuotaOrchestration`, Alpha), and the local capacity provider (`DynamicQuotaOrchestration` and `DQOLocalCapacityProvider`, both Alpha)[^pkg-features-kube_features.go]. The function also connects the update watchers between these reconcilers.
2. FailureRecovery (`FailureRecoveryPolicy`).
3. The ProvisioningRequest AdmissionCheck controller, if the API is served. Else Kueue logs a message and skips it.
4. CapacityBuffer (`CapacityBufferACC`). If the API is not served, Kueue still starts an ungater, so that Pods gated earlier do not stay gated.
5. MultiKueue and the Workload dispatcher (`MultiKueue`), with the adapters of the enabled integrations and the external frameworks.
6. TAS (`TopologyAwareScheduling`), elastic jobs (`ElasticJobsViaWorkloadSlices`), the unscheduled Pods tracker (when `waitForPodsReady.unscheduledTimeout` is active), and ConcurrentAdmission (`ConcurrentAdmission`).
7. The job integrations, through `integrationManager.SetupControllers`.

For each enabled integration, `IntegrationManager.setupControllers` ([`pkg/controller/jobframework/setup.go:56`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/setup.go#L56)) makes the reconciler, the extra reconcilers and the webhook. If the CRD of the job type is not installed, it registers the webhook at once and starts the controller later, when `WaitForAPI` sees the CRD. For a disabled integration, it registers a no-op webhook[^pkg-controller-jobframework-setup.go]. See [job-framework-interface](job-framework-interface.md) and [integrations](integrations.md).

## Webhooks

`webhooks.Setup` ([`pkg/webhooks/webhooks.go:28`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/webhooks/webhooks.go#L28)) registers the webhooks of Workload, ResourceFlavor, ClusterQueue, Cohort and LocalQueue[^pkg-webhooks-webhooks.go]. The job webhooks come from step 22. See [webhooks](webhooks.md).

## Leader election and replica roles

Leader election is on by default (`RecommendedDefaultLeaderElectionConfiguration`). `addLeaderElectionTo` sets `LeaderElectionReleaseOnCancel`, so a stopped leader gives up the lease at once[^pkg-config-config.go]. The lease client gets a copy of the REST config with its own rate limiter (`SetLeaderElectionConfig`, [`pkg/config/config.go:188`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/config/config.go#L188)). Without it, a burst of controller requests under a low `clientConnection.qps` can delay a renewal past `renewDeadline`, and the manager exits with "leader election lost".

The work splits between the replicas as follows:

- The scheduler runs only on the leader: `Scheduler.NeedLeaderElection` returns `true` ([`pkg/scheduler/scheduler.go:283`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/scheduler.go#L283))[^pkg-scheduler-scheduler.go].
- The core controllers set `NeedLeaderElection: false`, so they run on every replica. Their event handlers fill the cache and the queue manager on every replica, which keeps a follower warm.
- `WithLeadingManager` ([`pkg/controller/core/leader_aware_reconciler.go:45`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/leader_aware_reconciler.go#L45)) wraps `Reconcile`. On a follower, it requeues the request after the lease duration and does not write. Without leader election, it returns the reconciler without a wrapper[^pkg-controller-core-leader_aware_reconciler.go].
- The `RoleTracker` reports the role of the replica: `leader`, `follower` or `standalone`. Logs and metrics use it. It exists only when leader election is on[^pkg-util-roletracker-tracker.go][^cmd-kueue-app-server.go].

History: PR #1554 (v0.6, fixes #1510) added this split for HA of the [visibility-api](visibility-api.md). Each replica must have a filled queue manager to answer pending-Workload requests. Thus the PR started the controllers that feed the queue manager on every replica, and added `WithLeadingManager` so that only the leader reconciles. Scheduling decisions stayed on the leader[^pr-1554].

Before the first cycle, `Scheduler.Start` waits for `Cache.WaitForInitialSync` (pr-16630), so a new leader does not schedule against a partial cache[^pr-16630]. See [cache-architecture: Initial-sync barrier and Cohorts on every replica](cache-architecture.md#initial-sync-barrier-and-cohorts-on-every-replica).

## Health and readiness probes

`setupProbeEndpoints` ([`cmd/kueue/app/server.go:619`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L619)) adds two checks on the health probe address (`:8081` by default)[^cmd-kueue-app-server.go]:

- `healthz`: `healthz.Ping`. It passes when the process serves HTTP.
- `readyz`: `mgr.GetWebhookServer().StartedChecker()`. The replica becomes ready only after the webhook server listens. Thus clients can wait for the Deployment to be available, and the webhooks do not reject their first requests.

## Other servers and tools

- **Metrics**: secure serving on `:8443` with the TLS options of the `TLSOptions` gate[^cmd-kueue-app-server.go]. See [metrics](metrics.md).
- **Visibility API**: served by `visibility.CreateAndStartVisibilityServer` on port 8082 when `VisibilityOnDemand` (Beta, on) is enabled. See [visibility-api](visibility-api.md).
- **pprof**: off unless `pprofBindAddress` is set[^pkg-config-config.go].
- **State dump**: `debugger.NewDumper(...).ListenForSignal` logs a cache snapshot and the queue manager state when the process gets `SIGUSR2`. It is not an HTTP endpoint[^pkg-debugger-debugger.go].

## Related pages

- [architecture](architecture.md) — what the components do at run time.
- [cache-architecture](cache-architecture.md) — the scheduler cache and the queue manager.
- [workload-lifecycle](workload-lifecycle.md) — the Workload reconciler.
- [scheduler-internals](scheduler-internals.md) — the scheduling cycle that step 26 adds.
- [webhooks](webhooks.md)
- [feature-gates](feature-gates.md)
- [security-authn-authz](security-authn-authz.md) — RBAC and certificates.

[^cmd-kueue-main.go]: [`cmd/kueue/main.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/main.go)
[^cmd-kueue-app-server.go]: [`cmd/kueue/app/server.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go)
[^pkg-config-config.go]: [`pkg/config/config.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/config/config.go)
[^pkg-config-validation.go]: [`pkg/config/validation.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/config/validation.go)
[^apis-config-v1beta2-defaults.go]: [`apis/config/v1beta2/defaults.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/config/v1beta2/defaults.go)
[^pkg-util-cert-cert.go]: [`pkg/util/cert/cert.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/cert/cert.go)
[^pkg-controller-core-core.go]: [`pkg/controller/core/core.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/core.go)
[^pkg-controller-core-indexer-indexer.go]: [`pkg/controller/core/indexer/indexer.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/indexer/indexer.go)
[^pkg-controller-jobframework-setup.go]: [`pkg/controller/jobframework/setup.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/setup.go)
[^pkg-controller-core-leader_aware_reconciler.go]: [`pkg/controller/core/leader_aware_reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/leader_aware_reconciler.go)
[^pkg-webhooks-webhooks.go]: [`pkg/webhooks/webhooks.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/webhooks/webhooks.go)
[^pkg-scheduler-scheduler.go]: [`pkg/scheduler/scheduler.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/scheduler.go)
[^pkg-util-roletracker-tracker.go]: [`pkg/util/roletracker/tracker.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/roletracker/tracker.go)
[^pkg-debugger-debugger.go]: [`pkg/debugger/debugger.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/debugger/debugger.go)
[^pr-19568]: [PR #19568](https://github.com/kubernetes-sigs/kueue/pull/19568)
[^pr-16630]: [PR #16630](https://github.com/kubernetes-sigs/kueue/pull/16630)
[^pr-1554]: [PR #1554](https://github.com/kubernetes-sigs/kueue/pull/1554)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go)
[^pr-20963]: [PR #20963](https://github.com/kubernetes-sigs/kueue/pull/20963)
