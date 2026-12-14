---
type: Guide
title: "Security — Information Disclosure"
description: "Patterns from the 162 Information Disclosure CVEs in `raw/cve/`. Covers logging hygiene, error-response content, metrics label cardinality (as a covert channel), visibility-api cross-tenant exposure, and credential handling."
tags: [code-security]
sources:
  - id: cve-corpus
    resource: CVE records of the Kubernetes ecosystem in raw/cve of the kueue-llm-wiki repository
    title: Kubernetes ecosystem CVE corpus
  - id: CVE-2019-1002101
    resource: https://nvd.nist.gov/vuln/detail/CVE-2019-1002101
  - id: CVE-2020-8554
    resource: https://nvd.nist.gov/vuln/detail/CVE-2020-8554
  - id: CVE-2020-8563
    resource: https://nvd.nist.gov/vuln/detail/CVE-2020-8563
  - id: CVE-2021-25741
    resource: https://nvd.nist.gov/vuln/detail/CVE-2021-25741
  - id: CVE-2025-71425
    resource: https://nvd.nist.gov/vuln/detail/CVE-2025-71425
  - id: CVE-2025-71423
    resource: https://nvd.nist.gov/vuln/detail/CVE-2025-71423
  - id: CVE-2026-47701
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-47701
  - id: CVE-2026-86332
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-86332
  - id: CVE-2026-94611
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-94611
  - id: CVE-2026-45726
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-45726
  - id: CVE-2026-106561
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-106561
  - id: CVE-2026-106563
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-106563
  - id: CVE-2026-71895
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-71895
  - id: CVE-2026-18517
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-18517
  - id: CVE-2026-110248
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-110248
  - id: CVE-2026-77564
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-77564
  - id: CVE-2026-113672
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-113672
  - id: CVE-2026-113709
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-113709
  - id: CVE-2026-65172
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-65172
  - id: CVE-2026-77934
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-77934
  - id: CVE-2026-87354
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-87354
  - id: pr-17246
    resource: https://github.com/kubernetes-sigs/kueue/pull/17246
  - id: pr-17088
    resource: https://github.com/kubernetes-sigs/kueue/pull/17088
  - id: pr-16035
    resource: https://github.com/kubernetes-sigs/kueue/pull/16035
  - id: pkg-config-metrics.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/config/metrics.go#L36-L44
  - id: pkg-config-validation.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/config/validation.go#L1098-L1105
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go#L1380-L1382
  - id: cmd-kueue-app-server.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L756-L761
  - id: config-components-manager-manager.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/config/components/manager/manager.yaml#L26
  - id: pkg-cache-queue-cluster_queue.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/queue/cluster_queue.go#L166
  - id: apis-kueue-v1beta2-admissioncheck_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/admissioncheck_types.go#L60
  - id: pkg-metrics-metrics.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/metrics/metrics.go
  - id: charts-kueue-templates-webhook-service.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/charts/kueue/templates/webhook/service.yaml#L27
  - id: charts-kueue-templates-kueueviz-backend-service.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/charts/kueue/templates/kueueviz/backend-service.yaml#L19-L26
  - id: pkg-controller-tas-topology_ungater.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/tas/topology_ungater.go#L335
  - id: CVE-2026-102649
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-102649
  - id: pr-14142
    resource: https://github.com/kubernetes-sigs/kueue/pull/14142
  - id: CVE-2026-126643
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-126643
  - id: CVE-2026-123047
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-123047
  - id: CVE-2026-123059
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-123059
  - id: CVE-2026-126802
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-126802
  - id: CVE-2026-120306
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-120306
  - id: CVE-2026-91163
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-91163
  - id: CVE-2026-118760
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-118760
  - id: CVE-2026-120307
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-120307
  - id: CVE-2026-102340
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-102340
  - id: CVE-2026-59185
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-59185
  - id: CVE-2026-93537
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-93537
  - id: CVE-2026-54246
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-54246
  - id: CVE-2026-86464
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-86464
  - id: CVE-2025-71422
    resource: https://nvd.nist.gov/vuln/detail/CVE-2025-71422
  - id: CVE-2026-100833
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-100833
  - id: CVE-2025-71426
    resource: https://nvd.nist.gov/vuln/detail/CVE-2025-71426
  - id: CVE-2025-71424
    resource: https://nvd.nist.gov/vuln/detail/CVE-2025-71424
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T16:16:32Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Security — Information Disclosure

## Why this matters for Kueue

Kueue's multi-tenant story is built on namespace + LocalQueue isolation, but the controller itself sees *every* workload across the cluster. Anywhere Kueue serializes or persists data, two leakage modes are possible:

1. **Logs** — Kueue logs through `logr` (controller-runtime) with a zap backend, and uses `klog.KObj`/`klog.KRef` for object references[^cmd-kueue-app-server.go]. The default manifests and the Helm chart set `--zap-log-level=2`[^config-components-manager-manager.yaml]. Some code logs at higher verbosity, for example `log.V(5)` in the queue cache[^pkg-cache-queue-cluster_queue.go]. Logging full objects is the single most common information-disclosure bug in the corpus.
2. **Metrics labels** — Prometheus label values are world-readable to anyone with metrics scrape access. Putting a Workload name, image, or annotation value into a label is a covert channel.

## Patterns to flag in review

From the shared `Security Code Patterns` block in every Info-Disclosure CVE file:

- **Logging objects that may contain secrets** (tokens, passwords, keys).
- **Error responses that include internal stack traces.**
- **Listing secrets across namespaces with a ClusterRole.**
- **Storing sensitive values in annotations or labels** (readable by all tenants).

## Specific anti-patterns by CWE

### CWE-532 — Sensitive information in log files (19 CVEs)

The most common pattern in the corpus. Concrete Kueue triggers:

- `klog.Errorf("failed to reconcile: %+v", workload)` — `%+v` on a Workload prints `.spec.podSets[*].template`, which may contain env vars with secrets injected from `secretKeyRef` (in some clusters these get resolved before reaching Kueue; in others not).
- `klog.V(2).Infof("admission check: %s", check)` where `check` is the AdmissionCheck object. `spec.parameters` is only a reference (`apiGroup`, `kind`, `name`)[^apis-kueue-v1beta2-admissioncheck_types.go]. The referenced parameters object of a third-party check can hold credentials, so do not log that object.
- Logging webhook request bodies on validation failure — this is the most direct leak path because the body is *exactly* the user's submission.

**Rule**: log identifiers (`namespace/name`, UID, owner ref), never bodies. Use structured logging with explicit field selection. Already part of [the project's log-level discipline](code-quality.md) for noise reasons — same rule serves security.

### CWE-200 — Sensitive information exposure (18 CVEs)

Catch-all for fields that should not cross tenant boundaries. In Kueue:

- The [visibility-api](visibility-api.md) reveals pending-Workload position in queue. If exposed to tenants in other namespaces, this discloses other tenants' workload names. Verify per-namespace RBAC.
- [metrics](metrics.md) label cardinality: never use `workload_name` or `pod_name` as a label. The existing Kueue metrics use `cluster_queue`, the LocalQueue `name` with `namespace`, and configured custom labels. No metric in `pkg/metrics/metrics.go` has a Workload or Pod name label[^pkg-metrics-metrics.go].
- The [KueueViz UI](dashboard.md) aggregates state across queues — its RBAC must mirror the visibility-api's. Two aggregate-field leaks were fixed in October 2026 (see "KueueViz: names leaked through aggregate fields" below).

### CWE-522 — Insufficiently protected credentials (5 CVEs)

For Kueue, this is about [multikueue](multikueue.md) kubeconfig Secrets:

- Never log a kubeconfig field's contents, even at high verbosity.
- Never emit a kubeconfig in a Workload's status or events.
- When the manager controller fails to connect to a worker, the error must not include the bearer token from the kubeconfig.

### CWE-552 — Files / directories accessible to outside parties (1 CVE)

Less directly applicable (Kueue writes few files), but relevant for:

- Diagnostic dumps written to `/tmp` or container ephemeral storage that survive into log-collection pipelines.
- The webhook certificate directory — verify mode 0400 and dedicated SA.

## Mitigation pattern in CVE corpus

> Never log full Kubernetes objects that may contain secret data. Use structured logging with explicit field selection. Scope RBAC roles to the minimum namespaces and resource types. Store secrets in an external vault rather than Kubernetes Secrets when possible.

The first sentence is the load-bearing rule for Kueue — `log.V(3).Info("Ungated pod", "pod", klog.KObj(pod))` (the style of the Kueue code[^pkg-controller-tas-topology_ungater.go]) rather than a format string such as `"%+v"` with the full object. See [code-quality](code-quality.md#7-logging-policy-and-verbosity) for the related rule on log levels.

## Specific checks during PR review

- `git grep -nE '%\+v|%#v' pkg/` — flag every hit where the argument is a Kubernetes object.
- `git grep -n 'klog.*Secret\b' pkg/` — secret-typed logging.
- `git grep -nE 'WithValues.*token|WithValues.*password' pkg/`.
- For any new metric, verify the label set in `pkg/metrics/`: namespace and cluster-queue are OK; workload/pod name are not.

## 2026-09 additions

### Secrets and credentials read through an over-trusted operator

| CVE | Product / versions | CWE, CVSS | Mechanism and Kueue rule |
| --- | --- | --- | --- |
| CVE-2026-47701 | OpenTelemetry Operator < 0.152.0 (TargetAllocator) | CWE-200, 7.7 | `ServiceMonitor.bearerTokenFile` preserved as `CredentialsFile`; a tenant points it at the Collector's own ServiceAccount token file[^CVE-2026-47701]. Same class as `CVE-2026-75889`; never accept a filesystem path from a CR |
| CVE-2026-86332 | odh-dashboard (Red Hat OpenShift AI) | CWE-862, 6.5 | backend route reads Secrets with the dashboard ServiceAccount and returns the whole object, including NGC API key and image pull secret, to any authenticated user while create and delete were admin-gated[^CVE-2026-86332]. A UI backend that reads with its own identity must repeat the user's authorization (`SubjectAccessReview`); relevant to [dashboard](dashboard.md) |
| CVE-2026-94611 | authentik < 2026.2.7 / 2026.5.7 / 2026.8.2 | CWE-200/522, 8.1 | API serializers return stored credentials to accounts that only have *view* permission[^CVE-2026-94611]. Separate read-config from read-secret fields and mark secret fields write-only |
| CVE-2026-45726 | Omni 1.3.0-1.6.5, 1.7.0-1.7.2 | CWE-200/522/732, 7.6 | `ImportedClusterSecrets` holds the whole CA bundle and the Reader role may fetch it[^CVE-2026-45726] |
| CVE-2026-93537 | Rancher Fleet | CWE-23, 6.5 | file contents of the processing environment, including Helm registry credentials, land in a readable `Bundle`[^CVE-2026-93537] |
| CVE-2026-59341 | Sealed Secrets | CWE-203, 4.2 | decryption oracle via template errors; see [security-injection-and-input-validation](security-injection-and-input-validation.md) |
| CVE-2026-19283 | Instana Agent Operator | CWE-863, 7.7 | etcd mTLS client credentials copied across namespaces; see [security-authn-authz](security-authn-authz.md) |
| CVE-2026-93991 | Argo Workflows 4.1.0-4.1.3 | CWE-639, 7.7 | `metadata.namespace!=` selector bypasses the access review, leaking archived workflow arguments and parameters; see [security-authn-authz](security-authn-authz.md) |
| CVE-2026-54246 | Skipper routesrv < 0.27.13 | CWE-306, 5.7 | unauthenticated cluster-wide route data[^CVE-2026-54246] |
| CVE-2026-86464 | Eclipse aeriOS (development version) | CWE-200/306/798/1188/1392 | Helm chart exposed Keycloak and PostgreSQL via NodePort with fixed default credentials[^CVE-2026-86464] |

**Rules for Kueue:** the visibility API and [dashboard](dashboard.md) must impose the caller's permissions, not the server's; list and watch endpoints must apply the *same* namespace filter for every selector form; Helm values must not ship default credentials or NodePort services (the Kueue chart has Services for metrics, the webhook and the visibility API, plus two ClusterIP Services for KueueViz when `enableKueueViz` is set; the metrics and webhook Service types come from Helm values, so verify them on review)[^charts-kueue-templates-webhook-service.yaml][^charts-kueue-templates-kueueviz-backend-service.yaml]; any resource that bundles secrets with non-secret config should be split so `get` on the config does not reveal the secret.

### Secrets in logs and confidential-computing failures (Contrast)

The Contrast (Edgeless Systems) runtime supplies four log or key-handling lessons:

- **CVE-2025-71425** (< 1.8.1, CWE-532, 7.3): the initializer logged the workload secret at the **default** `info` level to pod logs. **CVE-2025-71423** (1.9.0-1.12.1, CWE-532, 7.3): a regression of the same bug, where the full `NewMeshCert` response was logged[^CVE-2025-71425][^CVE-2025-71423]. Rule: a fixed log-leak needs a test that greps captured logs for the secret, otherwise refactors reintroduce it; log defaults are the exposure, not the debug level.
- **CVE-2025-71422** (< 1.12.1, CWE-347, 5.7): `cryptsetup open` succeeding was taken as proof of an encrypted volume even though a LUKS2 header may specify `cipher_null-ecb`[^CVE-2025-71422]. Rule: "the operation succeeded" is not evidence of the property you wanted; verify the property.
- **CVE-2026-100833** (1.14.0-1.23.0, CWE-20, 8.2): a bad rebase added an `allow_storage` rule that accepted `image_guest_pull` entries without checking the image digest[^CVE-2026-100833]. Rule: security policy files need their own tests that prove the negative case, especially after vendored-code rebases.
- **CVE-2025-71426** (< 1.4.1, CWE-285, 7.1) and **CVE-2025-71424** (<= 1.9.0, CWE-693, 3.5): a recovering Coordinator that does not verify the seed, and a Dockerfile `VOLUME` mount requiring the runtime to push data to the Kata agent[^CVE-2025-71426][^CVE-2025-71424].

### Other low-signal entries

| CVE | Product | CWE, CVSS | Note |
| --- | --- | --- | --- |
| CVE-2026-78600 | ECK up to 3.5.0 | CWE-459, 3.5 | credentials persist after RBAC denied an association |
| CVE-2026-91164 | Warpgate 0.23.0-0.27.3 | CWE-284/863, 4.3 | API token ignores `allowed_ip_ranges` |
| CVE-2026-50166, CVE-2026-52724 | Kuma < 2.7.26 / 2.9.16 / 2.11.14 / 2.12.11 / 2.13.7 | CWE-295 | TLS peer verification silently disabled when no CA file is given; see [security-supply-chain](security-supply-chain.md) |

## 2026-10 additions

None is a Kueue CVE ([security: 2026-10 wave: what the 26 new CVEs add](security.md#2026-10-wave-what-the-26-new-cves-add)).

| CVE | Product / versions | CWE, CVSS | Mechanism and Kueue rule |
| --- | --- | --- | --- |
| CVE-2026-106561 | Backstage `@backstage/plugin-kubernetes-backend` < 0.21.9 | CWE-200/863, 5.0 | a user with the standard Kubernetes resource read permission could get values the plugin is designed to **mask**. Exposure was limited to what the Backstage ServiceAccount can read in the entity's namespace and label selector[^CVE-2026-106561]. Redaction must happen on every serialisation path, including raw and aggregated views, and have a test per path |
| CVE-2026-106563 | same plugin < 0.21.8 | CWE-20/862, 5.3 | a **deprecated** services endpoint accepted crafted entity data and returned workload metadata across all configured clusters[^CVE-2026-106563]. Deprecated endpoints keep the current endpoint's authorization until they are removed. For Kueue, the [visibility-api](visibility-api.md) serves only `visibility.kueue.x-k8s.io/v1beta2` at this snapshot (`apis/visibility/` has no other version), so there is no legacy version to drift |
| CVE-2026-71895 | Apache DolphinScheduler 3.2.0 to before 3.4.3 | CWE-862, 7.1 | non-admin users could fetch the kubeconfig held for admin-managed cluster configuration and use it directly against the API server[^CVE-2026-71895]. For Kueue, [multikueue](multikueue.md) worker kubeconfigs are Secrets in the Kueue config namespace. Neither `kueuectl` nor [dashboard](dashboard.md) may read or return them, and the dashboard backend must not list Secrets |
| CVE-2026-18517 | IBM Maximo Location Service for Esri 9.0-9.2 | CWE-284, 7.7 | misconfigured NetworkPolicy allowed unintended egress[^CVE-2026-18517]. Kueue ships only opt-in, **ingress-only** NetworkPolicies (pr-14142, main), so egress restriction for the controller is still the installer's choice. An egress policy was deliberately left out because MultiKueue dials worker API servers known only at runtime |

**Rule added:** a UI or API that reads cluster data with its own ServiceAccount must apply redaction and namespace filtering on **every** handler and served version. This restates the 2026-09 `CVE-2026-86332` rule for [dashboard](dashboard.md) with two more examples.

## KueueViz: names leaked through aggregate fields (fixed 2026-10)

The rule above was violated in Kueue's own dashboard and fixed in this window (release-0.20 and main only; release-0.19 KueueViz has no per-user authorization):

- `/ws/cohorts` put every ClusterQueue name into each Cohort's `clusterQueues` field for any user allowed to view Cohorts. It now checks `list clusterqueues` for the caller and omits the field on deny or on authorizer error (pr-17246, issue-17178; release-0.20 after v0.20.2).
- `/ws/namespaces` streamed LocalQueue-driven updates, which reveal queue existence and update timing per namespace, to callers without `watch localqueues`. The initial snapshot stays filtered by `list`; live updates now need cluster-wide `watch` (pr-17088, issue-17073; v0.20.2).

Generalised: a response is only as private as its **least-checked field**. When a handler embeds data of a second kind (names, counts, child lists), it needs a check for that kind too[^pr-17246][^pr-17088]. See [security-authn-authz: KueueViz fixes in this window: in-repo examples](security-authn-authz.md#kueueviz-fixes-in-this-window-in-repo-examples).

## Metrics without authentication (Alpha)

`metrics.accessControlMode: None` (gate `MetricsAccessControl`, Alpha, off by default, since v0.21; pr-16035)[^pkg-features-kube_features.go] serves `/metrics` without TokenReview/SubjectAccessReview on a loopback-only address. Kueue metrics carry tenant information: ClusterQueue and LocalQueue names, namespaces, and configured custom label values from queues and Workloads (`CustomMetricLabels`). With `None`, anything in the manager Pod's network namespace can read them, and the manager logs a startup message at verbosity 1 that starts with `WARNING:` and says so[^pkg-config-metrics.go][^pr-16035]. Validation rejects `None` unless the bind address is a literal loopback IP with a port[^pkg-config-validation.go]. Rule for reviewers: a new metric label sourced from a tenant object is data that sidecar scrapers will see.

## 2026-10-21 additions

None is a Kueue CVE ([security: 2026-10-21 wave: what the 20 new CVEs add](security.md#2026-10-21-wave-what-the-20-new-cves-add)).

| CVE | Product / versions | CWE, CVSS | Mechanism and Kueue rule |
| --- | --- | --- | --- |
| CVE-2026-110248 | Amazon SageMaker Python SDK v3 < 3.10.0, v2 < 2.257.3 | CWE-532, 5.3 | a failed `git clone` logged the subprocess error output **including the credential-bearing URL** to CloudWatch[^CVE-2026-110248]. Kueue rule: errors from client calls that may embed a URL with userinfo or a token (MultiKueue kubeconfig servers, ClusterProfile endpoints) must not be logged verbatim |
| CVE-2026-77564 | Talos Linux < 1.12.9 / 1.13.3 | CWE-312, 3.3 | `talosctl support` bundles included registry `auth` fields and sensitive file specs without redaction[^CVE-2026-77564]. Kueue analogue: debugging dumps (`pkg/debugger`, which dumps the cache and queues on SIGUSR2) must not include Secret contents or kubeconfigs |
| CVE-2026-113672 | Argo CD 0.9.0 until 3.3.15 / 3.4.10 / 3.5.4 | CWE-22, 9.9 | jsonnet `import`/`importstr`/`importbin` were not confined to the repo root, so a manifest could read `/proc/self/environ`, projected SA tokens and mounted keys and return them in a ConfigMap; `importstr /dev/zero` exhausted memory[^CVE-2026-113672]. See [security-injection-and-input-validation](security-injection-and-input-validation.md) |
| CVE-2026-113709 | Argo CD 2.1.0 until 3.3.15 / 3.4.10 / 3.5.4 | CWE-829, 9.9 | with `--enable-helm`, a repository-controlled `helmGlobals.configHome` made Helm load a downloader plugin from the repo and run it in the repo-server, with access to repository credentials[^CVE-2026-113709] |
| CVE-2026-65172 | NVIDIA AIStore | CWE-862, 8.6 | unauthenticated ETL management API[^CVE-2026-65172]; see [security-authn-authz](security-authn-authz.md) |
| CVE-2026-77934 | Coze Studio < 0.5.0 | CWE-1188, 8.8 | workflow code nodes ran in an unsandboxed `python3` subprocess; a regex import filter was bypassed with `__import__('subprocess')`, exposing environment variables and model API keys[^CVE-2026-77934]. Denylist filters on code are not a sandbox |
| CVE-2026-87354 | Oracle TimesTen In-Memory Database Kubernetes Operator 22.1-22.1.40.0, 26.1-26.1.1.2.0 | no CWE, 4.3 | low-privileged network read of a subset of data; no mechanism published[^CVE-2026-87354]. Low signal |

## 2026-10-28 additions

- **Output posted to the wrong audience.** Burrito before 0.13.0, CVE-2026-102649 (the corpus files it under Information Disclosure): a forged webhook paired a real pull-request number with an unrelated branch. The operator ran `terraform plan` for that branch and posted the plan in the real PR's comment thread. That exposed another branch's infrastructure changes and attributed them to the wrong PR[^CVE-2026-102649]. Kueue analogue: anything Kueue writes where tenants can read it, such as Events, conditions, Workload status messages and KueueViz payloads, must be derived from the object it is attached to, never from a second object picked by a client-supplied identifier. Authentication side: [security-authn-authz: 2026-10-28 additions](security-authn-authz.md#2026-10-28-additions).

## 2026-11-24 additions

| CVE | Product | Disclosure path | Kueue check |
| --- | --- | --- | --- |
| CVE-2026-126643 | AAP Gateway Operator (CWE-312, 6.5) | Operator copied a Secret value into a generated CR `spec.extra_settings`; the CR was readable by principals without Secret access and flowed into etcd, GitOps diffs and support bundles[^CVE-2026-126643] | Never copy Secret data into CRs, status, events or annotations; store a reference |
| CVE-2026-123047, CVE-2026-123059 | Eclipse BaSyx Helm charts (CWE-312/522, 7.5) | Helm templates rendered Keycloak user passwords and a client secret into ConfigMaps; a `view` role holder could log in as admin[^CVE-2026-123047][^CVE-2026-123059] | Review Kueue's Helm chart and `config/` kustomize output: ConfigMaps (including `controller_manager_config.yaml`) must hold no credentials. Anything secret goes in a Secret |
| CVE-2026-126802 | NextScan (CWE-798, 8.2) | Hardcoded Basic Auth credentials in admin routers exposed Redis passwords and a server token[^CVE-2026-126802] | No default or embedded credentials in examples or manifests |
| CVE-2026-91163 | Warpgate <0.29.0 (CWE-209/532, 3.7) | Kubernetes listener returned raw ASN.1 and database errors in HTTP 500 bodies, and the failures bypassed request logging[^CVE-2026-91163] | Return generic errors to clients and log details server-side; an error path that skips the logging wrapper hides probing. Check KueueViz handlers and the visibility endpoints |
| CVE-2026-118760 | Kubeflow Pipelines <2.17.0 (CWE-639/862, 6.5) | Artifact routes did not authorize the namespace, and an unguarded handler existed for the omitted-namespace form[^CVE-2026-118760] | Authorize on the namespace actually used and cover the "no namespace" request shape |
| CVE-2026-120306, CVE-2026-120307 | Beta9 (9.9) | Build and file-API paths let a tenant reach the worker's filesystem and its ServiceAccount token (bound to cluster-admin)[^CVE-2026-120306][^CVE-2026-120307] | Tokens mounted in privileged pods are the prize; keep Kueue's ServiceAccount narrow and its pod non-privileged |
| CVE-2026-102340, CVE-2026-59185 | Telepresence, identrail | Cross-tenant reads via caller-supplied namespace or installation ID[^CVE-2026-102340][^CVE-2026-59185] | See [security-authn-authz](security-authn-authz.md) |

**Rule:** the RBAC split between Secrets and every other kind only works if no controller or template copies secret values into the other kinds.

## Related pages

- [security](security.md)
- [security-code-patterns](security-code-patterns.md)
- [metrics](metrics.md)
- [visibility-api](visibility-api.md)
- [dashboard](dashboard.md)
- [multikueue](multikueue.md)

[^CVE-2026-47701]: [CVE-2026-47701](https://nvd.nist.gov/vuln/detail/CVE-2026-47701)
[^CVE-2026-86332]: [CVE-2026-86332](https://nvd.nist.gov/vuln/detail/CVE-2026-86332)
[^CVE-2026-94611]: [CVE-2026-94611](https://nvd.nist.gov/vuln/detail/CVE-2026-94611)
[^CVE-2026-45726]: [CVE-2026-45726](https://nvd.nist.gov/vuln/detail/CVE-2026-45726)
[^CVE-2026-93537]: [CVE-2026-93537](https://nvd.nist.gov/vuln/detail/CVE-2026-93537)
[^CVE-2026-54246]: [CVE-2026-54246](https://nvd.nist.gov/vuln/detail/CVE-2026-54246)
[^CVE-2026-86464]: [CVE-2026-86464](https://nvd.nist.gov/vuln/detail/CVE-2026-86464)
[^CVE-2025-71425]: [CVE-2025-71425](https://nvd.nist.gov/vuln/detail/CVE-2025-71425)
[^CVE-2025-71423]: [CVE-2025-71423](https://nvd.nist.gov/vuln/detail/CVE-2025-71423)
[^CVE-2025-71422]: [CVE-2025-71422](https://nvd.nist.gov/vuln/detail/CVE-2025-71422)
[^CVE-2026-100833]: [CVE-2026-100833](https://nvd.nist.gov/vuln/detail/CVE-2026-100833)
[^CVE-2025-71426]: [CVE-2025-71426](https://nvd.nist.gov/vuln/detail/CVE-2025-71426)
[^CVE-2025-71424]: [CVE-2025-71424](https://nvd.nist.gov/vuln/detail/CVE-2025-71424)
[^CVE-2026-106561]: [CVE-2026-106561](https://nvd.nist.gov/vuln/detail/CVE-2026-106561)
[^CVE-2026-106563]: [CVE-2026-106563](https://nvd.nist.gov/vuln/detail/CVE-2026-106563)
[^CVE-2026-71895]: [CVE-2026-71895](https://nvd.nist.gov/vuln/detail/CVE-2026-71895)
[^CVE-2026-18517]: [CVE-2026-18517](https://nvd.nist.gov/vuln/detail/CVE-2026-18517)
[^pr-17246]: [PR #17246](https://github.com/kubernetes-sigs/kueue/pull/17246)
[^pr-17088]: [PR #17088](https://github.com/kubernetes-sigs/kueue/pull/17088)
[^pkg-config-metrics.go]: [`pkg/config/metrics.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/config/metrics.go#L36-L44)
[^pkg-config-validation.go]: [`pkg/config/validation.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/config/validation.go#L1098-L1105)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go#L1380-L1382)
[^cmd-kueue-app-server.go]: [`cmd/kueue/app/server.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L756-L761)
[^config-components-manager-manager.yaml]: [`config/components/manager/manager.yaml`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/config/components/manager/manager.yaml#L26)
[^pkg-cache-queue-cluster_queue.go]: [`pkg/cache/queue/cluster_queue.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/queue/cluster_queue.go#L166)
[^apis-kueue-v1beta2-admissioncheck_types.go]: [`apis/kueue/v1beta2/admissioncheck_types.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/admissioncheck_types.go#L60)
[^pkg-metrics-metrics.go]: [`pkg/metrics/metrics.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/metrics/metrics.go)
[^charts-kueue-templates-webhook-service.yaml]: [`charts/kueue/templates/webhook/service.yaml`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/charts/kueue/templates/webhook/service.yaml#L27)
[^charts-kueue-templates-kueueviz-backend-service.yaml]: [`charts/kueue/templates/kueueviz/backend-service.yaml`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/charts/kueue/templates/kueueviz/backend-service.yaml#L19-L26)
[^pkg-controller-tas-topology_ungater.go]: [`pkg/controller/tas/topology_ungater.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/tas/topology_ungater.go#L335)
[^pr-16035]: [PR #16035](https://github.com/kubernetes-sigs/kueue/pull/16035)
[^CVE-2026-110248]: [CVE-2026-110248](https://nvd.nist.gov/vuln/detail/CVE-2026-110248)
[^CVE-2026-77564]: [CVE-2026-77564](https://nvd.nist.gov/vuln/detail/CVE-2026-77564)
[^CVE-2026-113672]: [CVE-2026-113672](https://nvd.nist.gov/vuln/detail/CVE-2026-113672)
[^CVE-2026-113709]: [CVE-2026-113709](https://nvd.nist.gov/vuln/detail/CVE-2026-113709)
[^CVE-2026-65172]: [CVE-2026-65172](https://nvd.nist.gov/vuln/detail/CVE-2026-65172)
[^CVE-2026-77934]: [CVE-2026-77934](https://nvd.nist.gov/vuln/detail/CVE-2026-77934)
[^CVE-2026-87354]: [CVE-2026-87354](https://nvd.nist.gov/vuln/detail/CVE-2026-87354)
[^CVE-2026-102649]: [CVE-2026-102649](https://nvd.nist.gov/vuln/detail/CVE-2026-102649)
[^CVE-2026-126643]: [CVE-2026-126643](https://nvd.nist.gov/vuln/detail/CVE-2026-126643)
[^CVE-2026-123047]: [CVE-2026-123047](https://nvd.nist.gov/vuln/detail/CVE-2026-123047)
[^CVE-2026-123059]: [CVE-2026-123059](https://nvd.nist.gov/vuln/detail/CVE-2026-123059)
[^CVE-2026-126802]: [CVE-2026-126802](https://nvd.nist.gov/vuln/detail/CVE-2026-126802)
[^CVE-2026-91163]: [CVE-2026-91163](https://nvd.nist.gov/vuln/detail/CVE-2026-91163)
[^CVE-2026-118760]: [CVE-2026-118760](https://nvd.nist.gov/vuln/detail/CVE-2026-118760)
[^CVE-2026-120306]: [CVE-2026-120306](https://nvd.nist.gov/vuln/detail/CVE-2026-120306)
[^CVE-2026-120307]: [CVE-2026-120307](https://nvd.nist.gov/vuln/detail/CVE-2026-120307)
[^CVE-2026-102340]: [CVE-2026-102340](https://nvd.nist.gov/vuln/detail/CVE-2026-102340)
[^CVE-2026-59185]: [CVE-2026-59185](https://nvd.nist.gov/vuln/detail/CVE-2026-59185)
