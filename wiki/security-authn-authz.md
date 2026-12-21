---
type: Guide
title: "Security — Authentication, Authorization, RBAC, and Privilege Escalation"
description: "Patterns from Authentication Bypass (44), RBAC Misconfiguration (15), Privilege Escalation (75), and Unauthorized Write Access (41) CVE categories (855-file corpus, 2026-11-24; category counts last recomputed on 803 files). Covers Kueue's controller ServiceAccount, webhook handlers, multikueue cross-cluster credentials, and tenant isolation between ClusterQueues."
tags: [code-security]
sources:
  - id: cve-corpus
    resource: CVE records of the Kubernetes ecosystem in raw/cve of the kueue-llm-wiki repository
    title: Kubernetes ecosystem CVE corpus
  - id: CVE-2018-18264
    resource: https://nvd.nist.gov/vuln/detail/CVE-2018-18264
  - id: CVE-2018-16886
    resource: https://nvd.nist.gov/vuln/detail/CVE-2018-16886
  - id: CVE-2019-3779
    resource: https://nvd.nist.gov/vuln/detail/CVE-2019-3779
  - id: CVE-2019-11247
    resource: https://nvd.nist.gov/vuln/detail/CVE-2019-11247
  - id: CVE-2019-11249
    resource: https://nvd.nist.gov/vuln/detail/CVE-2019-11249
  - id: CVE-2020-8559
    resource: https://nvd.nist.gov/vuln/detail/CVE-2020-8559
  - id: CVE-2022-23524
    resource: https://nvd.nist.gov/vuln/detail/CVE-2022-23524
  - id: CVE-2026-19274
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-19274
  - id: CVE-2026-55225
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-55225
  - id: CVE-2026-53718
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-53718
  - id: CVE-2026-85594
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-85594
  - id: CVE-2026-61682
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-61682
  - id: CVE-2026-93991
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-93991
  - id: CVE-2026-55636
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-55636
  - id: CVE-2026-92393
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-92393
  - id: CVE-2026-101919
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-101919
  - id: CVE-2026-106487
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-106487
  - id: CVE-2026-103413
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-103413
  - id: CVE-2026-103546
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-103546
  - id: CVE-2026-18533
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-18533
  - id: CVE-2026-18537
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-18537
  - id: CVE-2026-95837
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-95837
  - id: pkg-controller-jobframework-validation.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/validation.go
  - id: pkg-controller-admissionchecks-multikueue-multikueuecluster.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L1146-L1306
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/CHANGELOG/CHANGELOG-0.20.md
  - id: pkg-config-config.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/config/config.go#L202-L227
  - id: pkg-visibility-server.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/visibility/server.go#L106-L129
  - id: config-components-rbac-manager_secrets_role.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/config/components/rbac/manager_secrets_role.yaml
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/features/kube_features.go#L1342-L1345
  - id: CVE-2026-113727
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-113727
  - id: CVE-2026-77524
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-77524
  - id: CVE-2026-105311
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-105311
  - id: CVE-2026-105312
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-105312
  - id: CVE-2026-112778
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-112778
  - id: CVE-2026-53999
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-53999
  - id: CVE-2026-77459
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-77459
  - id: CVE-2026-103314
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-103314
  - id: CVE-2026-94197
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-94197
  - id: CVE-2026-65162
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-65162
  - id: CVE-2026-65172
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-65172
  - id: pr-17088
    resource: https://github.com/kubernetes-sigs/kueue/pull/17088
  - id: issue-17073
    resource: https://github.com/kubernetes-sigs/kueue/issues/17073
  - id: pr-17246
    resource: https://github.com/kubernetes-sigs/kueue/pull/17246
  - id: issue-17178
    resource: https://github.com/kubernetes-sigs/kueue/issues/17178
  - id: pr-17249
    resource: https://github.com/kubernetes-sigs/kueue/pull/17249
  - id: issue-17248
    resource: https://github.com/kubernetes-sigs/kueue/issues/17248
  - id: pr-17143
    resource: https://github.com/kubernetes-sigs/kueue/pull/17143
  - id: issue-17142
    resource: https://github.com/kubernetes-sigs/kueue/issues/17142
  - id: pr-16035
    resource: https://github.com/kubernetes-sigs/kueue/pull/16035
  - id: pr-16535
    resource: https://github.com/kubernetes-sigs/kueue/pull/16535
  - id: issue-16029
    resource: https://github.com/kubernetes-sigs/kueue/issues/16029
  - id: pkg-config-metrics.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/config/metrics.go
  - id: pkg-config-validation.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/config/validation.go
  - id: CVE-2026-102649
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-102649
  - id: CVE-2026-114636
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-114636
  - id: CVE-2026-114638
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-114638
  - id: CVE-2026-114640
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-114640
  - id: CVE-2026-115356
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-115356
  - id: CVE-2026-83938
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-83938
  - id: CVE-2026-113788
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-113788
  - id: pr-14142
    resource: https://github.com/kubernetes-sigs/kueue/pull/14142
  - id: pr-17207
    resource: https://github.com/kubernetes-sigs/kueue/pull/17207
  - id: config-components-networkpolicy
    resource: https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/config/components/networkpolicy
  - id: charts-kueue-templates-networkpolicy
    resource: https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/charts/kueue/templates/networkpolicy
  - id: cmd-kueueviz-backend-handlers-websocket_handler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/cmd/kueueviz/backend/handlers/websocket_handler.go
  - id: cmd-kueueviz-backend-config-server.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/cmd/kueueviz/backend/config/server.go
  - id: CVE-2026-102340
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-102340
  - id: CVE-2026-102339
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-102339
  - id: CVE-2026-103002
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-103002
  - id: CVE-2026-119115
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-119115
  - id: CVE-2026-119572
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-119572
  - id: CVE-2026-119573
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-119573
  - id: CVE-2026-127077
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-127077
  - id: CVE-2026-88984
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-88984
  - id: CVE-2026-91168
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-91168
  - id: CVE-2026-59185
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-59185
  - id: CVE-2026-109797
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-109797
  - id: CVE-2026-123047
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-123047
  - id: CVE-2026-123059
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-123059
  - id: CVE-2026-127073
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-127073
  - id: CVE-2026-122986
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-122986
  - id: CVE-2026-85596
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-85596
  - id: CVE-2026-19283
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-19283
  - id: CVE-2026-78609
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-78609
  - id: CVE-2026-78600
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-78600
  - id: CVE-2026-55226
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-55226
  - id: CVE-2026-61549
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-61549
  - id: CVE-2026-79767
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-79767
  - id: CVE-2026-15140
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-15140
  - id: CVE-2026-92574
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-92574
  - id: CVE-2026-53714
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-53714
  - id: CVE-2026-88877
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-88877
  - id: CVE-2026-61672
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-61672
  - id: CVE-2026-93539
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-93539
  - id: CVE-2026-54246
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-54246
  - id: CVE-2026-44300
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-44300
  - id: CVE-2026-45720
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-45720
  - id: CVE-2026-91164
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-91164
  - id: cmd-kueueviz-backend-handlers-handlers.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/cmd/kueueviz/backend/handlers/handlers.go
  - id: apis-config-v1beta2-configuration_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/config/v1beta2/configuration_types.go
  - id: charts-kueue-values.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/charts/kueue/values.yaml
  - id: CVE-2026-103506
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-103506
  - id: CVE-2026-118760
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-118760
  - id: CVE-2026-127080
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-127080
  - id: pkg-controller-admissionchecks-multikueue-multikueuecluster.go-host-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L1542-L1578
  - id: pr-21449
    resource: https://github.com/kubernetes-sigs/kueue/pull/21449
generated: { by: kueue-llm-wiki/claude, at: "2026-12-21T09:44:51Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Security — Authentication, Authorization, RBAC, and Privilege Escalation

## Why this matters for Kueue

Kueue runs as a single, privileged controller. Three boundaries must be enforced:

1. **API-server → Kueue webhook.** The webhook server uses server-side TLS only. Kueue sets no client CA, so the webhook does not authenticate the API server or any other caller[^pkg-config-config.go]. Risk: a misconfigured webhook with `failurePolicy: Ignore` that silently passes mutation for security-critical fields.
2. **Kueue controller → tenant resources.** The controller ServiceAccount has broad read on workload kinds. RBAC scope matters because a compromised controller pod inherits its RBAC.
3. **Tenant → tenant inside Kueue's data model.** A namespace can reference any [LocalQueue](local-queue.md) in its own namespace, but [ClusterQueue](cluster-queue.md) is cluster-scoped. RBAC on LocalQueue, the `kueue.x-k8s.io/queue-name` label and the ClusterQueue `namespaceSelector` give the tenant isolation (see the CREATE/UPDATE section below); cross-tenant data leakage via shared cohort accounting is by design.

## Authentication Bypass (CWE-287, CWE-306, CWE-352)

Patterns from `raw/cve/` Authentication Bypass entries:

- **Webhook handlers that skip token validation on certain HTTP methods.** Kueue's webhooks expect calls only from the API server, but the webhook server does not check client certificates[^pkg-config-config.go]. So this is low-risk only *if* the webhook handler doesn't expose any other HTTP routes on the same listener. Verify the metrics port and webhook port are on separate listeners with separate auth.
- **Missing `SubjectAccessReview` (SAR) calls before privileged operations.** Kueue rarely performs operations on behalf of an end-user identity — most actions run as the controller SA. Any future user-facing endpoint *must* SAR the caller before it discloses per-queue data. The [visibility-api](visibility-api.md) does not escape RBAC: its aggregated server uses the delegated authentication and authorization of `k8s.io/apiserver` (TokenReview and SubjectAccessReview to the API server)[^pkg-visibility-server.go]. **KueueViz does this since v0.20.0 (#13810, ACTION REQUIRED):** with authentication enabled, every API and WebSocket route runs a SubjectAccessReview for the caller (user, groups, UID, extra) via `middleware.RequireAuthorization` (`cmd/kueueviz/backend/middleware/auth.go`), with decisions cached in an LRU with separate allow and deny TTLs (`CacheTTL`/`NegativeCacheTTL`); the backend ServiceAccount needs `create` on `subjectaccessreviews`[^CHANGELOG-CHANGELOG-0.20.md]. Four follow-up fixes landed in October 2026 (`/ws/namespaces` watch gating, `/ws/cohorts` ClusterQueue names, SAR cache-key collisions, fail-open auth mode); see [security-authn-authz: KueueViz fixes in this window: in-repo examples](security-authn-authz.md#kueueviz-fixes-in-this-window-in-repo-examples) and [dashboard](dashboard.md).
- **Trusting `X-Forwarded-For` / `X-Remote-User` headers without validation.** Relevant if a Kueue endpoint is fronted by a proxy. Strip and re-set these at the proxy; never trust them in handler code.
- **Admission webhooks with `failurePolicy: Ignore`.** Kueue's validating webhook is `failurePolicy: Fail` (correct). Any new mutating webhook added for an integration must not silently default to `Ignore`.

## RBAC Misconfiguration (CWE-284, CWE-862, CWE-863)

Patterns from `raw/cve/` RBAC entries:

- **ClusterRoles with wildcard verbs (`*`) or resources (`*`).** Kueue's `manager-role` should be enumerable: grep `config/components/rbac/role.yaml` for `verbs: ['*']` or `resources: ['*']` — neither is acceptable. Each integration adds only the verbs it needs.
- **Roles binding `cluster-admin` to service accounts used by controllers.** Never. Kueue's bundled installation uses a dedicated ClusterRole.
- **Missing namespace scoping** — using `ClusterRoleBinding` where `RoleBinding` suffices. Kueue's controller necessarily needs cluster-wide read on workload kinds (it watches cluster-wide), so most bindings are correctly cluster-scoped. But adapters or extension webhooks that operate per-namespace should prefer `RoleBinding`.
- **ClusterRole aggregation labels.** As of v0.18, each per-resource editor/viewer ClusterRole carries a unique label `rbac.kueue.x-k8s.io/role: <resource>-<access>` (e.g. `clusterqueue-viewer`, `clusterqueue-editor`) — [PR #11205](https://github.com/kubernetes-sigs/kueue/pull/11205). This lets downstream operators build custom aggregated ClusterRoles by selecting Kueue roles on this label *without* relying on the upstream `rbac.authorization.k8s.io/aggregate-to-view`/`aggregate-to-admin` labels (Kueue also stamps `aggregate-to-view/edit/admin` on most namespaced viewer roles since v0.18, #10482; the per-role label lets operators aggregate more selectively).
- **Kueue controller ServiceAccount with `get/list/watch` on Secrets cluster-wide.** Audit: Kueue itself should not need cluster-wide Secret access. [multikueue](multikueue.md) does need read access to specific kubeconfig Secrets (the worker-cluster connection); restrict via resourceNames, not a blanket verb on `secrets`. In the bundled manifests, the manager ClusterRole has no rule for `secrets`. The namespaced Role `manager-secrets-role` gives `get`, `list`, `update` and `watch` on all Secrets in the Kueue namespace, without `resourceNames`[^config-components-rbac-manager_secrets_role.yaml].

## Privilege Escalation (CWE-269, CWE-266, CWE-276)

The 73 PrivEsc CVEs largely target the kubelet/pod security boundary rather than controllers, but the controller-pattern checklist still applies:

- **Functions that mutate ServiceAccount tokens or pod security contexts.** Kueue *does* mutate `.spec.suspend` and inject scheduling gates (for [StatefulSet](integration-statefulset.md) and [plain Pods](integration-plain-pod.md)). It must never mutate `securityContext`, `serviceAccountName`, or `automountServiceAccountToken`. A change that adds such mutation is a security review blocker.
- **Missing `securityContext.runAsNonRoot` / `allowPrivilegeEscalation: false`.** These apply to Kueue's *own* deployment manifest. Verify in `config/components/manager/manager.yaml`.
- **`HostPID` / `HostNetwork` / `HostIPC` set to `true`.** Kueue's manager pod must have all three `false`.
- **Volumes that mount sensitive host paths** (`/etc/kubernetes`, `/var/run/docker.sock`). Kueue mounts no host paths.

## Unauthorized Write Access (CWE-863, CWE-285)

The 40 Unauthorized Write CVEs map mostly to the API server's authorization layer, but the principle for Kueue is:

- **Webhook mutations must not exceed the scope advertised.** A mutating webhook registered on `Workload` must not mutate fields the user doesn't expect — the spec must be precise.
- **Status updates from one tenant must not influence another tenant's quota.** This is a Kueue-design question, not a Go-code question, but reviewers should think about it whenever changing [the cache](cache-architecture.md) or [admission accounting](admission.md).
- **Cross-namespace reference chains** (LocalQueue → ClusterQueue is OK by design; but a tenant should never be able to *create* a ClusterQueue or LocalQueue in another namespace). RBAC enforces this; verify when bundled manifests change.

## MultiKueue-specific concerns

[multikueue](multikueue.md) introduces a manager → worker auth boundary that does not exist in single-cluster Kueue:

- The manager holds long-lived kubeconfigs for each worker. These are usually Secrets in the Kueue namespace of the manager cluster. Files (`locationType: Path`) and ClusterProfiles are the other sources[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go].
- A compromised manager has write access to every worker's Workload CRs and (depending on the kubeconfig) job specs.
- Mitigation: scope each kubeconfig's RBAC on the worker to *only* `kueue.x-k8s.io/workloads` + the gated job types in the configured namespaces. Avoid `cluster-admin` kubeconfigs even though they're operationally simpler.

## Mitigation pattern in CVE corpus

> Ensure every request handler validates the caller's identity via `SubjectAccessReview` or RBAC. Set admission webhooks to `failurePolicy: Fail`. Validate and strip forwarded-identity headers at the ingress layer. Enable audit logging for all API server requests. Apply least-privilege pod security standards: `allowPrivilegeEscalation: false`, `runAsNonRoot: true`, `readOnlyRootFilesystem: true`. Audit all ServiceAccount ClusterRoleBindings.

## Namespace confusion and confused-deputy patterns (2026 corpus additions)

Three shapes recur in the 2026 additions to `raw/cve/` and map directly onto Kueue's multi-tenant surface:

- **Namespace confusion.** `CVE-2026-65601` (Traefik, CWE-863): the Gateway API provider resolved `HTTPRoute...backendRefs[].filters[].extensionRef` in the *backend Service*'s namespace rather than the HTTPRoute's, so a route author holding a cross-namespace ReferenceGrant for the Service could bind a Middleware from that namespace without a grant for it. Kueue's own instance of this class was the [admission-fair-sharing](admission-fair-sharing.md) preemption ordering that compared LocalQueues by `spec.queueName` alone, treating `team-a/default` and `team-b/default` as one queue ([PR #14547](https://github.com/kubernetes-sigs/kueue/pull/14547)). **Rule: a namespaced name is only an identity together with its namespace.**
- **Confused deputy via annotation.** `CVE-2026-72640` (Elastic Cloud on Kubernetes, CWE-441): the operator read a list of Secret references from an **annotation** and accepted the namespace in each reference without checking it was authorized for the resource being reconciled, so a namespace-scoped user could make the operator use its cluster-wide Secret permissions to copy any Secret in the cluster into one they could read. Kueue has annotations that name other objects (`prebuilt-workload-name`, `pod-group-name`) and the controller ServiceAccount is cluster-wide — the same shape is available. The MultiKueue kubeconfig Secret reference is not an annotation: it is a field of the cluster-scoped `MultiKueueCluster`, and Kueue reads the Secret only from its own namespace[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go].
- **Tenant-reachable object hijack by name.** `CVE-2026-15228` (Kong KIC, CWE-400/862): CA-certificate Secrets were collected across all watched namespaces by label selector alone, with the primary key derived from a user-supplied field, so duplicate IDs made the gateway reject the entire configuration document and halted all ingress changes cluster-wide. Kueue's pod-group Workload adoption bug ([PR #13960](https://github.com/kubernetes-sigs/kueue/pull/13960)) is the same pattern with quota release as the payload; see [security: The first confirmed instance in Kueue's own code](security.md#the-first-confirmed-instance-in-kueues-own-code).

Two related RBAC-relevant entries: `CVE-2026-65835` (Capsule, CWE-269/863) is an **incomplete fix** — the cluster-scoped-resource rejection guard existed on one code path (`NamespacedItems`) but not on its siblings (`RawItems`, `Generators`) — which is precisely the shape of the pod-group gap that #13014 left and [PR #13960](https://github.com/kubernetes-sigs/kueue/pull/13960) closed. `CVE-2026-18608` and `CVE-2026-18951`/`CVE-2026-18982` are over-broad operator `ClusterRole`s in the Red Hat OpenShift AI training-operator stack; the mitigation is the same per-resource ClusterRole aggregation Kueue already uses (`rbac.kueue.x-k8s.io/role`).

## 2026-09 additions: operators that trust the CR author

Roughly two dozen operator and gateway CVEs added on 2026-09-29 share one shape: **a namespace-scoped tenant writes a CR, and the operator acts on it with cluster-wide credentials without re-checking that the author owns the target.** None affects Kueue; they are templates for what to check in the Kueue controller, [multikueue](multikueue.md) and the integrations.

### Cluster-scoped objects named from a namespaced CR

| CVE | Product / versions | CWE, CVSS | Mechanism |
| --- | --- | --- | --- |
| CVE-2026-19274 | IBM Instana Agent Operator 1.0.303-1.0.323 | CWE-284, 9.6 Critical, `PR:L/S:C` | ClusterRoleBinding named only by the CR name; a same-named `InstanaAgent` in another namespace overwrites or deletes the victim's binding[^CVE-2026-19274] |
| CVE-2026-85596 | Traefik 3.7.0-3.7.10, ingress-nginx provider | CWE-287, 9.8 | TLS option named `namespace-name` of the Ingress, so two Ingresses with identical host, CA Secret and mode produce a "conflict" and Traefik falls back to the default option with client auth off[^CVE-2026-85596]. A derived name that is too specific broke a security invariant that needed the *same* key |
| CVE-2026-19283 | Instana Agent Operator, same versions | CWE-863, 7.7 | Operator copies etcd mTLS client credentials from `openshift-etcd` into a destination namespace it never validated[^CVE-2026-19283] |
| CVE-2026-78609 | Elastic Cloud on Kubernetes up to 3.5.0 | CWE-863, 5.4 | Namespace-limited actor gets its certificate into a trust bundle managed in another namespace[^CVE-2026-78609] |
| CVE-2026-78600 | ECK up to 3.5.0 | CWE-459, 3.5 | Credentials persist after RBAC denied a cross-namespace association, so read access is retained (incomplete cleanup)[^CVE-2026-78600] |

**Reviewer rules for Kueue:** (1) any cluster-scoped object Kueue creates from a namespaced object must include the namespace (or UID) in its name; (2) a name derived to *group* objects must use exactly the fields that define the security invariant; (3) when an authorization check denies a reference, the reconciler must also **undo** whatever was granted earlier (finalizers, Secrets, bindings) rather than only refuse the next step. Ties to [security-code-patterns: Tenant-controlled identifiers as lookup keys (2026-09 additions)](security-code-patterns.md#tenant-controlled-identifiers-as-lookup-keys-2026-09-additions).

### CR fields that widen the operator's RBAC or identity

- **Strimzi <= 1.0.0, CVE-2026-55225** (CWE-269/441/250, CVSS 8.0): `Kafka.spec.entityOperator.watchedNamespace` made the Cluster Operator create a Role with full Secret CRUD in the named namespace and bind it to a ServiceAccount in the attacker's namespace; the attacker mints a token and reads Secrets. **CVE-2026-55226** (CWE-269/272, 5.4): deploying only one of Topic/User Operator leaves the shared ServiceAccount with both components' RBAC[^CVE-2026-55225][^CVE-2026-55226].
- **Woodpecker 1.0.0-3.16.0, CVE-2026-61549** (CWE-269/862): a pipeline step's `serviceAccountName` was copied into the Pod spec without admin authorization, so anyone with repository Push runs under any ServiceAccount in the pipeline namespace[^CVE-2026-61549]. This is the same class as a Kueue-integrated Job setting `spec.template.spec.serviceAccountName`; Kueue does not gate it and must not be assumed to.
- **Gardener, CVE-2026-79767** (CWE-863, 5.5, fixed 1.142.6/1.143.3/1.144.2/1.145.0): the `manage-members` admission check compared only `User` subjects, so a project admin added `Group` or `ServiceAccount` subjects including `system:authenticated`[^CVE-2026-79767].
- **Portworx Operator on OpenShift, CVE-2026-15140** (CWE-266, no CVSS): a namespace-scoped user could get broader access during initial provisioning[^CVE-2026-15140].
- **CRI-O 1.34+, CVE-2026-92574** (CWE-250, 8.8): a restored checkpoint kept the checkpoint's credentials, capabilities, `no_new_privs` and seccomp instead of the destination pod's security context[^CVE-2026-92574].

**Rules:** every ownership-sensitive change to a *list of subjects* must diff all subject kinds; least-privilege RBAC must be computed **per deployed component**, not per operator; and a security context must be re-applied after any restore or adoption path (relevant to Kueue's workload adoption and MultiKueue remote-object creation).

### Guards missing from a sibling branch or method

- **Envoy Gateway < 1.7.4 / 1.8.1, CVE-2026-53718** (CWE-862, 6.4): the custom `backendRef` branch in `internal/gatewayapi/route.go` skipped `validateBackendNamespace`, so a route bound a cross-namespace backend without a `ReferenceGrant`. **CVE-2026-53714** (CWE-306, 7.4): in GatewayNamespace mode the xDS gRPC server had a JWT stream interceptor but no unary interceptor, and the stream interceptor only authenticated `DeltaDiscoveryRequest`[^CVE-2026-53718][^CVE-2026-53714].
- **Traefik <= 3.7.11, CVE-2026-85594** (CWE-639, 9.8): `crossProviderNamespaces` was not enforced for the `service.middlewares` Service annotation. **CVE-2026-88877** (CWE-639, 9.8): an Ingress with an auth annotation plus `from-to-www-redirect` created a sibling router with only a non-terminal redirect middleware pointing at the same protected backend[^CVE-2026-85594][^CVE-2026-88877].
- **Argo Workflows 4.1.0-4.1.3, CVE-2026-93991** (CWE-639, 7.7): `ListArchivedWorkflows` skipped the cluster-scoped access review when the field selector used `metadata.namespace!=`, so a namespace-scoped lister read every other namespace[^CVE-2026-93991].
- **Capsule 0.13.x, CVE-2026-55636** (CWE-863, 5.7): the webhook rule named `namespace/finalize` instead of the plural `namespaces/finalize`, so it never matched. **CVE-2026-61672** (CWE-697/863, 7.1, fixed 0.13.7): `sort.SearchStrings` used on a case-insensitively sorted list can miss a forbidden key[^CVE-2026-55636][^CVE-2026-61672].
- **Fleet, CVE-2026-93539** (CWE-306, 5.4, 0.16 before 0.16.2): a webhook receiver with no secret configured accepts requests and rewrites a `GitRepo`'s `pollingInterval` in any namespace[^CVE-2026-93539].

**Rules:** enumerate every path to a protected operation (unary and stream RPCs, every backend kind, every operator such as `In`/`NotIn`/`!=`) and test the negated and sibling forms; webhook rules must use exact **plural resource names and subresources**; a webhook `rules` typo silently disables validation, so add an integration test that proves the webhook fires (see [webhooks](webhooks.md)); never sort case-insensitively then binary-search with a byte-order comparator; and a receiver with an optional secret must default to closed.

### Identity headers, unauthenticated endpoints, replay

- **kcp < 0.31.4 / 0.32.2, CVE-2026-61682** (CWE-290/302/348, CVSS 9.9 Critical): the front-proxy forwarded inbound `X-Remote-User`, `X-Remote-Group` and `X-Remote-Extra-*` to shards, so any tenant sent `X-Remote-Group: system:masters`[^CVE-2026-61682]. Strip trusted identity headers at the edge, then set them from the authenticated identity.
- **Skipper routesrv < 0.27.13, CVE-2026-54246** (CWE-306, 5.7): `/routes` and shard endpoints serve cluster-wide control-plane data without authentication[^CVE-2026-54246].
- **OpenCost < 1.121.0, CVE-2026-44300** (CWE-20/309, no CVSS): unauthenticated `POST /serviceKey` writes an attacker-supplied value into the GCP `key.json`[^CVE-2026-44300].
- **Omni 1.6.x / 1.7.x, CVE-2026-45720** (CWE-294/367, 7.0): SAML assertion `Used` was checked and set in two separate state operations, so concurrent requests replay the same session token. Use compare-and-swap / `resourceVersion` conflict on single-use tokens[^CVE-2026-45720].
- **Warpgate 0.23.0-0.27.3, CVE-2026-91164** (CWE-284/863, 4.3): API-token auth skipped the owning user's `allowed_ip_ranges`[^CVE-2026-91164].
- **Envoy Gateway, CVE-2026-53715** (CWE-362, 5.3): see [security-denial-of-service](security-denial-of-service.md).

Kueue has no header-based identity and no unauthenticated data endpoint by default. KueueViz is not installed by default; if it is installed, its backend has no authentication unless `KUEUEVIZ_AUTH_MODE` is `TokenReview`. Metrics use TokenReview and SubjectAccessReview unless an admin sets `metrics.accessControlMode: None` (see below)[^pkg-config-metrics.go]; the check is that the [visibility-api](visibility-api.md) aggregated server delegates to the API server's authenticator and never reads `X-Remote-*` itself. Any future Kueue endpoint that mutates state on first-come semantics (single-use token, one-time approval) needs an optimistic-concurrency write.


## 2026-10 additions: UPDATE-path gaps, kubeconfig trust and identity fallback

None of these is a Kueue CVE or affects a Kueue dependency; see [security: 2026-10 wave: what the 26 new CVEs add](security.md#2026-10-wave-what-the-26-new-cves-add).

### Checks enforced on CREATE but not on UPDATE

**Apache YuniKorn <= 1.9.0, CVE-2026-92393** (CWE-863, no CVSS, fixed 1.10.0): the admission controller enforced label and user-info annotation checks for CREATE of Deployments, ReplicaSets, StatefulSets, DaemonSets, Jobs and CronJobs, but not for UPDATE. One UPDATE could set an arbitrary user-info annotation and change the application ID, placing the workload in a queue the user may not use and side-stepping per-user quota tracking[^CVE-2026-92393].

This is the scheduler-quota version of the "guard missing from a sibling method" rule, and Kueue has had the same shape:

- Kueue's job webhooks validate the `kueue.x-k8s.io/queue-name` label on update in `validateUpdateForQueueName` (`pkg/controller/jobframework/validation.go`): it is immutable while the job is unsuspended, a changed value on a suspended job is re-validated, and removing it is rejected in a namespace that has a default LocalQueue.
- RayJob/RayCluster/SparkApplication webhooks only validated an update when the *new* object was managed, so removing the queue-name label from a managed job skipped validation and left it running unmanaged. #13293 added `ShouldValidateRayOrSparkJobOnUpdate`, which also validates when the *old* object had a queue name, behind `ValidateRayAndSparkJobUpdates` (Beta, on by default in 0.18). The gate is GA and locked to on in 0.21, and the webhooks no longer check it[^pkg-features-kube_features.go]. See [integration-rayjob](integration-rayjob.md), [integration-spark](integration-spark.md) and [webhooks](webhooks.md).
- Kueue derives no quota from a user-identity annotation. The tenant boundary is the namespace: a LocalQueue is namespaced and a ClusterQueue admits only namespaces matching its `namespaceSelector`, so changing the queue-name label can only reach LocalQueues in the job's own namespace.

**Rules:** every `ValidateCreate` check on a routing or identity field (queue name, priority class, prebuilt-workload name, pod-group name) needs a `ValidateUpdate` counterpart. An "is this object managed?" decision on update must look at old **or** new, not only new. Any future per-user quota must take the user from the admission request's `UserInfo`, never from an object label or annotation.

### Kubeconfigs from Secrets run code

**HyperShift operator, CVE-2026-101919** (CWE-20, 8.8): user-supplied kubeconfig Secrets were copied into the privileged control-plane namespace without sanitisation. A kubeconfig with an `exec` credential plugin then ran attacker-chosen commands inside the control plane when a downstream controller loaded it[^CVE-2026-101919].

A kubeconfig is executable configuration, not data: `users[].exec`, `auth-provider`, `tokenFile` and `certificate-authority` paths all make the consuming process run a command or read a local file. Kueue's [multikueue](multikueue.md) already blocks this class. Since #7439 (2025-10), `validateKubeconfig` and `validateRestConfig` in `multikueuecluster.go` reject, for kubeconfig-sourced `MultiKueueCluster`s:

- `tokenFile`, `bearerTokenFile`, and `certificate-authority` file paths (only `certificate-authority-data` is allowed)
- `insecure-skip-tls-verify`
- basic auth
- exec plugins and auth providers
- a server host that is neither an IP nor a valid DNS-1123 subdomain

`isValidHostname` gets the host with `url.URL.Hostname()`, which removes the port and the IPv6 brackets. A bad host returns `errUntrustedServerEndpoint` ("untrusted server endpoint"). Before PR #21449, the check used `net.SplitHostPort`. For a portless IPv6 URL such as `https://[::1]`, that call failed, the brackets stayed, and `net.ParseIP` rejected the host. Thus a valid worker URL failed the check[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-host-354e][^pr-21449]. A bot review of PR #21449 noted that `Hostname()` also accepts an IPv6 address without brackets but with a port. The code at the cited commit has no separate check for this form[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-host-354e][^pr-21449].

A failed check sets the cluster's `Active` condition to false with reason `InsecureKubeConfig`. The one exception is the ClusterProfile path (`MultiKueueClusterProfile` gate, Beta, on by default in 0.21[^pkg-features-kube_features.go]), which allows exec providers because the credential plugins are configured by the Kueue operator rather than read from the Secret. Kubeconfigs loaded by `locationType: Path` are confined to `/etc/multikueue/kubeconfigs/` when `MultiKueueKubeConfigPathValidation` is on (Beta, on by default in 0.20). **Rule:** keep this validation for every new credential source, and never relax it to "warn only".

### Falling back to the controller's own identity

**Backstage `@backstage/plugin-kubernetes-backend` < 0.21.10, CVE-2026-106487** (CWE-441, 3.5): when a catalog-supplied cluster entity used an auth mode the backend did not support, the backend used its **local in-cluster identity** against the local API server, exposing resources readable by that ServiceAccount[^CVE-2026-106487]. **Rule:** an unsupported or missing credential configuration must be an error, never a fallback to `rest.InClusterConfig()`. Kueue's MultiKueue `loadClientConfig` returns a reason (`BadKubeConfig`, `InsecureKubeConfig`, `BadClusterProfile`, `BadRestConfig`, or `MultiKueueClusterProfileFeatureDisabled` when the gate is off) and has no in-cluster fallback[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go]. Keep it that way.

### Operators that apply tenant-authored manifests

- **Apache Camel Karavan 4.0.0 to before 4.22.1, CVE-2026-103413** (CWE-20, 8.8): on deployment, Karavan unmarshalled a project's `kubernetes.yaml` and applied every resource in it with its own ServiceAccount. It did not restrict kinds or pin the namespace, and it did not reject `hostNetwork`, `hostPID`, `hostIPC`, `hostPath`, host ports, privileged containers or added capabilities. Any authenticated user of any role could use it[^CVE-2026-103413].
- **IBM Maximo Location Service for Esri 9.0-9.2, CVE-2026-18533 / CVE-2026-18537** (CWE-94, 6.5 / 8.7): an unsanitised container image reference from configuration was rendered into an operator template[^CVE-2026-18533][^CVE-2026-18537].
- **MongoDB Controllers for Kubernetes, CVE-2026-103546** (CWE-918, 4.3): Ops Manager backup configuration from the `OpsManager` CR was used for administrative actions without enough validation[^CVE-2026-103546].

Kueue mapping: the [multikueue](multikueue.md) manager re-creates the user's job object in the worker cluster with the worker kubeconfig's identity. The worker's Pod Security Admission and RBAC still apply. So what limits the kinds and namespaces Kueue can write remotely is the **worker kubeconfig's RBAC** (see "MultiKueue-specific concerns" above), not Kueue code. **Rule:** a controller that writes objects derived from tenant input must fix the namespace to the source object's namespace, allow-list the kinds, and never widen the pod security context.

### Restored state overrides the requested security context

**containerd 2.1.0 to before 2.2.7 / 2.3.4, CVE-2026-95837** (CWE-269, 7.8): CRI checkpoint restore let CRIU restore credentials, capabilities, `no_new_privs` and seccomp from checkpoint data instead of enforcing the destination `ContainerConfig`, while CRI status reported the requested config[^CVE-2026-95837]. This is the containerd twin of CRI-O CVE-2026-92574 above and strengthens the "re-apply security context after restore or adoption" rule. Kueue does not use checkpoint restore.

## KueueViz fixes in this window: in-repo examples

Four authorization bugs in the KueueViz backend (`cmd/kueueviz/backend/`) were fixed in October 2026. None is a CVE, and per-user authorization only exists on release-0.20 and main (#13810), so release-0.19 is not affected. Each is a concrete Kueue instance of a rule on this page[^pr-17088][^pr-17246][^pr-17249][^pr-17143] (details and release map in [dashboard: Authorization and startup fixes (2026-10)](dashboard.md#authorization-and-startup-fixes-2026-10)):

| Bug | Rule it illustrates |
|---|---|
| **Fail-open configuration.** Middleware was installed only when `KUEUEVIZ_AUTH_MODE == "TokenReview"`, so any typo (`tokenreview`, `Enabled`) started the backend with **no** authentication. Now an enum with `Disabled`/`TokenReview` and a startup error otherwise (pr-17143, issue-17142) | Security-relevant modes are closed enums. An unknown value is a startup error, never "feature off". Same family as the Backstage fallback above (CVE-2026-106487) |
| **Cache key built by joining with delimiters.** Groups and extra values were joined with `,`/`;`, so `["a,b"]` and `["a","b"]` produced the same SAR cache key and the second identity reused the first one's allow decision. Now SHA-256 over a length-prefixed encoding of username, UID, sorted groups and sorted extra (pr-17249, issue-17248) | A cache key that stands for an identity must be an injective encoding (length-prefixed or structured), then hashed. Sort only where order is semantically irrelevant, and on copies |
| **Secondary data in a response was not authorized.** `/ws/cohorts` returned every ClusterQueue name in each Cohort's `clusterQueues` field, though the sibling `/ws/cohort/:name` already checked `list clusterqueues`. Now omitted when denied **or when the check errors** (pr-17246, issue-17178) | Authorize every resource kind that contributes data to a response, not only the route's primary kind. An authorizer error is a deny |
| **Live stream without watch permission.** `/ws/namespaces` registered a LocalQueue informer for every caller. Now the initial snapshot is still filtered by per-namespace `list`, but the informer (live updates) needs cluster-wide `watch localqueues` (pr-17088, issue-17073) | `list` and `watch` are separate verbs. A long-lived stream needs `watch` on each source it streams |

A fifth fix generalised the last rule. **Secondary informers on the other multi-resource WebSockets** (`/ws/workloads/dashboard`, `/ws/cohorts`, `/ws/cohort/:name`, `/ws/cluster-queue/:name`, `/ws/resource-flavor/:name`) were registered without a `watch` check. `gvksWithAuthorizedSecondaryWatches` now drops every secondary informer the caller cannot `watch` cluster-wide and fails closed on an authorizer error (pr-17207, fixes issue-17177; the release-0.20 backport pr-17755 is in v0.20.4[^CHANGELOG-CHANGELOG-0.20.md]). Rule: **an informer is an output channel**. Each informer that can cause a push to a caller needs the same authorization as the data it reveals. Details: [dashboard: Secondary informers need cluster-wide `watch` (pr-17207)](dashboard.md#secondary-informers-need-cluster-wide-watch-pr-17207).

### Long-lived sessions must re-check the original credential

The OpenBao case below (CVE-2026-115356) is the generic form: a session or token renewal that never re-checks the credential it was minted from keeps working after that credential is revoked. KueueViz WebSockets do re-check. When a `TokenValidator` is configured and the request carried a bearer token, `handleInformerUpdates` re-runs a live TokenReview (`ValidateToken`) every **30 s** (`tokenRevalidationInterval` in `handlers.New`), with a 5 s timeout (`tokenValidationTimeout`). An invalid token **or a validation error** closes the socket with `ClosePolicyViolation` ("token expired or revoked")[^cmd-kueueviz-backend-handlers-websocket_handler.go][^cmd-kueueviz-backend-handlers-handlers.go]. Two limits for reviewers:

- The periodic check covers **authentication** only. The route-level SubjectAccessReview and the secondary-informer `watch` decisions are made once, when the socket opens. A caller whose RBAC is revoked keeps the informers they were granted until the socket closes. This comes from reading the code at kueue@631bb41e4 and is not a documented guarantee either way.
- Any new long-lived endpoint (stream, watch proxy, cached session) should copy this pattern. Re-validate on a bounded interval, and treat an error as revoked.

## Metrics listener: opting out of authentication

The metrics endpoint is protected by controller-runtime's `filters.WithAuthenticationAndAuthorization` (TokenReview + SubjectAccessReview on `/metrics`). pr-16035 (KEP-16029, fixes issue-16029, released in v0.21.0) adds `metrics.accessControlMode` to the v1beta2 Configuration. The release-0.19 and release-0.20 branches have the backport-only gate `DisableMetricsAccessControl` instead[^apis-config-v1beta2-configuration_types.go][^pkg-config-metrics.go][^pkg-config-validation.go]:

- `Delegated` (default) keeps TokenReview/SubjectAccessReview. `None` removes the filter, so any process that can reach the listener can scrape.
- Setting the field at all requires the Alpha `MetricsAccessControl` gate (0.21, off). With the gate off, an explicit value is a validation error (`requires the MetricsAccessControl feature gate`). With the gate on, an omitted value means `Delegated`, and any value other than the two is rejected.
- `None` requires `metrics.bindAddress` to be a **literal loopback IP with a port 1-65535** (`netip.ParseAddrPort`, `Addr().Unmap().IsLoopback()`; IPv4, IPv6 and IPv4-mapped accepted). Hostnames, wildcards, non-loopback IPs and port 0 fail validation. `bindAddress: "0"` (metrics off) skips the address check.
- HTTPS stays mandatory (`SecureServing: true`); only authentication and authorization are dropped. At startup the manager logs a `WARNING` that metrics may expose tenant information to other processes sharing the network namespace.

Threat-model note: loopback is not a tenant boundary. Every container in the manager Pod, node processes using `hostNetwork`, and anyone with `pods/exec` or `pods/portforward` on the manager can reach it. Metrics carry tenant data (queue names, namespaces, custom label values). Treat `None` as a decision to trust everything in the manager's network namespace[^pr-16035][^pr-16535]. Issue-17432 asked for client-certificate authentication as an alternative and was closed as not planned. PR #17459 proposes it.

## Opt-in NetworkPolicies (pr-14142)

Kueue shipped no NetworkPolicy until pr-14142 (merged 2026-10-22, main; part of #12480, OWASP Kubernetes Top Ten K05 "Missing Network Segmentation Controls"). Every Kueue Pod was reachable on every port from every Pod in the cluster. The PR adds **ingress-only** policies, **off by default**[^pr-14142][^config-components-networkpolicy][^charts-kueue-templates-networkpolicy][^charts-kueue-values.yaml]:

| Policy | Selects | Allowed ingress (TCP) |
|---|---|---|
| `kueue-controller-manager-ingress` | `app.kubernetes.io/name: kueue`, `control-plane: controller-manager` (Helm: the chart selector labels) | 9443 webhooks + 8082 aggregated visibility API (one rule), 8443 metrics, 8081 health/readiness probes |
| `kueueviz-backend` / `kueueviz-frontend` | `app: kueueviz-backend` / `app: kueueviz-frontend` | 8080 |

- **How to enable.** Release artifact `network-policies.yaml`, built by `kustomize build config/networkpolicy` (`kubectl apply --server-side -f .../releases/download/<version>/network-policies.yaml`). Helm: `networkPolicy.enabled=true`. Kustomize: add the `config/networkpolicy` overlay. The policies are authored once under `config/components/networkpolicy` and the Helm templates are generated from them by `yaml-processor` (`hack/processing-plan.yaml`), so the two install paths cannot drift.
- **Why opt-in.** NetworkPolicies are additive. A default-on policy would silently **widen** a stricter policy that users already have on the Kueue Pods, and a wrong peer rule would stop admission across the cluster on upgrade. The PR description says they could be backported, because nothing changes unless you apply them.
- **Scoped by port, not by peer.** kube-apiserver and kubelet usually run on the host network, so their traffic carries a node IP that no pod or namespace selector matches. The metrics scraper and ingress controller locations are cluster-specific. Every listed port is therefore **open to any source**. The only port actually blocked is the controller-manager's pprof endpoint, which is off unless `pprofBindAddress` is set. The KueueViz backend's dev-mode pprof listens on `localhost:6060` and is unreachable either way.
- **Helm derives the manager ports from the manager configuration** (`kueue.networkPolicy.managerIngress` in `_helpers.tpl`): `webhook.port` (omitted when it is not positive), `visibilityServer.bindPort`, and the port parts of `metrics.bindAddress` and `health.healthProbeBindAddress` (each omitted when set to `"0"`). Values are read with `dig`, so `helm upgrade --reuse-values` from a chart without `networkPolicy` does not fail on a nil map. The controller-manager policy is **skipped when `controllerManager.hostNetwork` is true**, because enforcement for host-network Pods depends on the CNI. The KueueViz port is fixed at 8080.
- **`networkPolicy.extraIngress` only adds.** It appends rules to the controller-manager policy, and traffic is allowed if any rule matches, so it cannot narrow a built-in rule. To narrow one, for example metrics only from a monitoring namespace, replace the rule with a Kustomize patch or a Helm post-renderer. Narrowing 9443 or 8082 needs an `ipBlock` for the control-plane nodes.
- **No egress policy.** An egress rule was drafted and dropped. MultiKueue dials worker API servers whose addresses come from Secrets and ClusterProfiles at runtime, and a DNS rule that assumes kube-dns does not fit every cluster.
- **Limits.** Enforcement depends on the CNI. The NetworkPolicy API also always allows traffic from the Pod's own node, so these policies cannot isolate a port from something running on the same node.
- **Tests.** Chart unit tests (`charts/kueue/tests/networkpolicy_test.yaml`) pin the allowlist, which catches an over-permissive rule. The e2e baseline and sequential-baseline suites install the policies (`E2E_NETWORK_POLICIES=true`), so admission, metrics and visibility run under them, which catches an over-restrictive rule. kind's default CNI enforces NetworkPolicy. `make test-e2e-networkpolicy` runs `test/e2e/networkpolicy`. That suite asserts the policy by name, selector and exact port set, and drives a listener Pod carrying the selected label (kept unready so it never joins the Kueue Service endpoints) on one listed and one unlisted port. See [testing-e2e](testing-e2e.md).

Review rule: **when a deploy-time control is additive, ship it opt-in and document what it cannot do.** Port-scoped rules give defence in depth against Pod-network scanning, not tenant isolation. An admin who changes a port in `managerConfig` with kustomize (not Helm) must update the policy too: pr-14142 moved the sequential-baseline visibility-port test to an unlisted port and updates the policy alongside it, as an administrator would.

## 2026-10-28 additions

The 8 CVEs added on 2026-10-28 are non-Kueue ([security: 2026-10-28 wave: what the 8 new CVEs add](security.md#2026-10-28-wave-what-the-8-new-cves-add)). New lessons for this page:

- **An empty secret is not "verification disabled".** Burrito before 0.13.0, CVE-2026-102649 (CWE-306/863, 9.9): `POST /api/webhook` accepted unsigned GitHub/GitLab events when a repository's `webhookSecret` was missing or empty, because the library skips verification for an empty secret. The controller also did not cross-check the payload's branch against the real pull request, so a forged event made it run `terraform plan` with its own credentials and post the result to an unrelated PR[^CVE-2026-102649]. Rule: the zero value of a security-relevant field must mean "reject", not "skip the check"; and fields a client sends about an object must be checked against the stored object. Kueue's matching controls: `KUEUEVIZ_AUTH_MODE` accepts only `Disabled`/`TokenReview` (pr-17143), and `metrics.accessControlMode: None` needs an explicit value, an Alpha gate and a loopback bind (pr-16035, above).
- **Access-control annotations dropped on a generated sibling route.** Traefik 3.7.13, CVE-2026-114636 (CWE-306, 8.7): the HTTP router generated for an ssl-passthrough Ingress on a non-TLS entry point never applied `auth-type`, `auth-url` or `whitelist-source-range`[^CVE-2026-114636]. Another "guard missing on a sibling path" case (see [security-code-patterns: Guard-coverage and derived-identity patterns (2026-09-29 additions)](security-code-patterns.md#guard-coverage-and-derived-identity-patterns-2026-09-29-additions)); the KueueViz secondary-informer gap (pr-17207) is the in-repo instance.
- **Client-supplied identity headers trusted on a plaintext path.** Traefik 3.7.0 before 3.7.14, CVE-2026-114640 (CWE-290, 8.7): `Ssl-Client-*` headers from the client were forwarded on the HTTP router, so `Ssl-Client-Verify: SUCCESS` with a chosen subject impersonated an mTLS identity[^CVE-2026-114640]. KueueViz authenticates only the bearer token through TokenReview and calls Gin `SetTrustedProxies(nil)`, so `X-Forwarded-*` does not change the client IP Gin reports (raw/kueue/cmd/kueueviz/backend/config/server.go). A proxy in front of KueueViz must still strip identity headers it does not set itself.
- **Security config merged after name normalization.** Traefik CVE-2026-114638 (CWE-287, 8.7): `auth-tls-secret` names that collided after dot-to-dash normalization merged their client CAs, so one host's clients could reach another host[^CVE-2026-114638]. See [security-code-patterns](security-code-patterns.md).
- **Renewal without re-validation.** OpenBao before 2.6.4 / 2.7.1, CVE-2026-115356 (CWE-613, 5.4): tokens from the Kubernetes auth method could be renewed indefinitely after the ServiceAccount was deleted, because renewal never re-checked the original SA token[^CVE-2026-115356]. See the KueueViz section above.
- Reinforcing only: Azure Kubernetes Configuration Service, missing authentication for a critical function, CVE-2026-83938 (CWE-306, 10.0); Lagoon `ssh` service argument injection reaching admin privileges, CVE-2026-113788 (CWE-78)[^CVE-2026-83938][^CVE-2026-113788].

## 2026-10-21 additions: confused deputies, tenant URLs and authorizing the wrong object

The 20 CVEs added by the 2026-10-21 data-collection are all non-Kueue and none affects a Kueue dependency ([security: 2026-10-21 wave: what the 20 new CVEs add](security.md#2026-10-21-wave-what-the-20-new-cves-add)). New lessons for this page:

- **Authorize the object you will modify, not the one the client sent.** OpenChoreo 1.0.0 to before 1.0.6 / 1.1.7 / 1.2.5, CVE-2026-113727 (CWE-639, 7.4): the `PUT .../workflowruns/{runName}` route authorized against the project/component labels in the **request body** but loaded the stored object by the **URL path**. A caller allowed on one project named another run in the path, sent labels for a scope they controlled, and rewrote the victim's ownership labels; later checks then trusted those labels[^CVE-2026-113727]. Kueue mapping: webhook `ValidateUpdate` must compare old and new, and any check of "who owns this" must read the stored (old) object. Kueue's queue-name update rules already do this (see the CREATE/UPDATE section above).
- **Never send the controller's ServiceAccount token to a tenant-chosen endpoint.** KEDA <= 2.20.2, CVE-2026-77524 (CWE-269/918, 9.9): a namespace admin set `hashiCorpVault.address` to their own server and chose Kubernetes auth without a credential, so KEDA sent the **operator's** projected token as the Vault login; the earlier JWT-shape filter (CVE-2025-68476 fix) accepted it[^CVE-2026-77524]. Kueue sends credentials only to MultiKueue worker API servers named by admin-created `MultiKueueCluster` objects, using the kubeconfig's own credentials. Keep it that way: no CR field may make Kueue present its in-cluster token to a URL.
- **Confused deputy copying Secrets across namespaces.** StreamsHub Console operator, CVE-2026-105311 (CWE-441, 7.7): a Console CR field `credentials.kafkaUser.namespace` could name any namespace; the operator, holding cluster-wide Secret RBAC, copied that namespace's KafkaUser Secret into the attacker's namespace. **CVE-2026-105312** (CWE-269, 9.9): the same CR's `containers.api.spec.image` let a tenant run any image under a ServiceAccount with cluster-wide Strimzi rights[^CVE-2026-105311][^CVE-2026-105312]. Rule: a namespaced CR may reference only its own namespace, and a CR field must never choose the image or the identity of a privileged Pod.
- **Cross-namespace references from annotations.** Traefik before 2.11.46 / 3.6.17 / 3.7.0, CVE-2026-112778 (CWE-862): Ingress and Service annotations could reference Middlewares, ServersTransports and TLSOptions in other namespaces, reusing another tenant's injected credentials or client certificates[^CVE-2026-112778]. Same rule as the earlier Traefik entry: a tenant-written annotation that names another object must be namespace-confined.
- **Trusting a status annotation the tenant can write.** Radius before 0.58.0, CVE-2026-53999 (CWE-20/441, 7.7): the controller deserialized the user-writable `radapp.io/status` annotation on a Deployment and used its resource ID as a **deletion target** without checking ownership, so a forged annotation plus `radapp.io/enabled: false` deleted another tenant's resource[^CVE-2026-53999]. Kueue analogue: Kueue reads its own annotations from tenant objects (`kueue.x-k8s.io/workload`, `pod-group-name`, `prebuilt-workload-name`, `role-hash`). Any such value used to find an object to delete, finish or release must be cross-checked against a Kueue-stamped owner reference or UID (see [security: The first confirmed instance in Kueue's own code](security.md#the-first-confirmed-instance-in-kueues-own-code)).
- **Policy checks applied on the normal path but not on a hook path.** Argo CD 2.10.0 until 3.3.15 / 3.4.10 / 3.5.4, CVE-2026-77459 (CWE-863, 9.9): PostDelete hooks were created without the AppProject destination and resource allow/deny checks used by ordinary sync[^CVE-2026-77459]. Another "guard missing from a sibling path" case.
- **Replay of single-use authentication artefacts.** Red Hat ACS, CVE-2026-103314 (CWE-294, 7.4): the SAML endpoint did not remember used assertion IDs, so one signed response minted many tokens[^CVE-2026-103314]. Same rule as Omni CVE-2026-45720 above.
- **Forwarded routing headers trusted by an auth subrequest.** F5 NGINX Ingress Controller, CVE-2026-94197 (CWE-290, 7.5): client-supplied `X-Forwarded-Prefix`, `X-Forwarded-URI`, `X-Original-URI` and `X-Forwarded-Method` reached the external-auth subrequest unsanitised[^CVE-2026-94197]. Relevant to a KueueViz deployment behind an auth proxy: the proxy must overwrite these headers.
- **Unauthenticated management API and caller-supplied PodSpec security fields.** NVIDIA AIStore: the ETL management API had no authorization (CVE-2026-65172, CWE-862, 8.6), and the legacy ETL PodSpec API accepted host-namespace and security-context settings from a remote caller (CVE-2026-65162, CWE-250, 10.0)[^CVE-2026-65172][^CVE-2026-65162]. Kueue's podSet mutations (TAS node selectors, scheduling gates, tolerations from ResourceFlavors) come from admin-owned objects, never from a request field.

## 2026-11-24 additions: namespace claims, authorizing the right object and approval policies

> Kueue relevance: none of these products is a Kueue dependency; they are recorded for the patterns. The two Kueue-shaped ones are the **caller-supplied namespace** (Telepresence) and the **cache keyed by mutable username** (Warpgate), which map onto KueueViz and [multikueue](multikueue.md).

- **A caller-supplied namespace checked only against a watch list** (Telepresence Traffic Manager, CVE-2026-102340, CWE-306/862, 8.5, fixed 2.31.0). The unauthenticated gRPC port accepted a `Namespace` in `ArriveAsClient` and `CreateIntercept` checked only that the namespace was managed, never the caller's RBAC. Any pod could intercept traffic and read a victim pod's environment. The sibling bug (CVE-2026-102339, CWE-639) let a caller attach to another session by sending its session ID in the first bytes of a stream, without proving it owned the session[^CVE-2026-102340][^CVE-2026-102339]. **Check in Kueue:** any endpoint that takes a namespace from the request (KueueViz `/ws/*`, the [visibility-api](visibility-api.md)) must run a SubjectAccessReview for that namespace and verb, and a stream/session ID is a lookup key, not a credential.
- **A proxy that forwards with its own ServiceAccount and no per-resource check** (GPUStack `cluster_apiserver_proxy`, CVE-2026-103002, CWE-639/862, 8.8). An authenticated non-admin could read, create and delete workloads using a worker's ServiceAccount[^CVE-2026-103002]. Same shape as Grafana's experimental SSO settings API (CVE-2026-103506, CWE-285), where a feature-toggled Kubernetes-style API skipped the authorization the old path had[^CVE-2026-103506]. **Rule:** a new API surface behind a feature gate needs the same authz tests as the stable one, and Alpha gates are not an excuse to skip them.
- **Authorizing the wrong or unvalidated object** (Kubeflow Pipelines: CVE-2026-88984, empty namespace for shared pipelines treated as an authorization exception for modify and delete; CVE-2026-118760, artifact routes that ignored the namespace, and an unguarded direct handler when the namespace was omitted). **Rule:** an empty or missing namespace must fail closed or be mapped to an explicit cluster-scoped authorization check, never to "skip the check". Test the omitted-parameter form of every handler[^CVE-2026-88984][^CVE-2026-118760].
- **Cache or session entries keyed by a mutable name** (Warpgate, CVE-2026-91168, CWE-639, 6.8). The authorization correlator was keyed by username, target and client IP, and `close` did not evict it, so a recreated account with the same username inherited its predecessor's authorization[^CVE-2026-91168]. **Rule:** key authorization caches by immutable UID, evict on session close and object deletion, and bound the lifetime. This extends the SubjectAccessReview cache-key rule (pr-17249) to identity: include the user's UID, not just the name.
- **Cross-tenant ID supplied by the caller** (identrail, CVE-2026-59185, CWE-639/862, 8.5): an `installation_id` from the request body was persisted without checking it belonged to the caller's workspace, while the OAuth `state` was bound correctly[^CVE-2026-59185]. BuildPiper (CVE-2026-127077, CWE-862) let a user create an environment against another project's `cluster_id` and namespaces, and SAP astonish (CVE-2026-109797, CWE-1220) used handlers that skipped the tenant-aware session lookup[^CVE-2026-127077][^CVE-2026-109797]. **Rule:** every foreign key in a request (cluster, namespace, queue, installation) is re-validated against the caller's scope; binding one field securely does not secure its siblings.
- **Approval or reject policy that matches by loosely compared identity** (aws-privateca-issuer, CVE-2026-119115, CWE-863, 8.5, fixed 1.10.1). A missing or mismatched `issuerRef.kind` resolved to a cluster-scoped issuer the approval policy did not authorize; the fix requires the kind to be exact and to match the referenced issuer[^CVE-2026-119115]. Traefik's Ingress-NGINX provider (CVE-2026-119572, CWE-287, 8.7, fixed 3.7.15) silently dropped mTLS when another Ingress on the same host lacked matching `auth-tls` settings (the fallback was default TLS options), and CVE-2026-119573 skipped the cross-namespace check on `auth-tls-secret` when a cached TLS option was reused, also leaking whether the secret existed[^CVE-2026-119572][^CVE-2026-119573]. **Rules:** a cached or merged result must carry the same authorization check as a freshly computed one; a conflict between objects sharing a key must deny, not fall back to a weaker default; and existence of a cross-namespace object must not be observable.
- **Credentials in ConfigMaps defeat the Secret/ConfigMap RBAC split** (Eclipse BaSyx charts, CVE-2026-123047 and CVE-2026-123059, CWE-312/522): Keycloak admin passwords and a client secret rendered into ConfigMaps readable by the built-in `view` role[^CVE-2026-123047][^CVE-2026-123059]. See [security-information-disclosure](security-information-disclosure.md).
- **Unrestricted manifests applied with a privileged identity** (BuildPiper, CVE-2026-127073, 9.9; CVE-2026-127080, 9.9). A user-supplied "additional manifest" could include a ClusterRoleBinding to `cluster-admin`, and a free-form hostPath volume could mount `/`[^CVE-2026-127073][^CVE-2026-127080]. **Kueue check:** Kueue never applies tenant manifests, but its PodSet templates and [multikueue](multikueue.md) remote Workload/Job copies are tenant manifests replicated by a privileged identity. Keep the worker-side RBAC on the MultiKueue kubeconfig minimal, as described above, and never add a "pass-through" field for arbitrary objects.
- Only recorded: Azure Kubernetes Service local privilege escalation (CVE-2026-122986, CWE-269, no detail in the advisory)[^CVE-2026-122986].

## Related pages

- [security](security.md)
- [security-code-patterns](security-code-patterns.md)
- [webhooks](webhooks.md)
- [multikueue](multikueue.md)
- [visibility-api](visibility-api.md)
- [dashboard](dashboard.md)

[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/CHANGELOG/CHANGELOG-0.20.md)
[^pkg-config-config.go]: [`pkg/config/config.go`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/config/config.go#L202-L227)
[^pkg-visibility-server.go]: [`pkg/visibility/server.go`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/visibility/server.go#L106-L129)
[^config-components-rbac-manager_secrets_role.yaml]: [`config/components/rbac/manager_secrets_role.yaml`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/config/components/rbac/manager_secrets_role.yaml)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/features/kube_features.go#L1342-L1345) and [L1580-L1582](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/features/kube_features.go#L1580-L1582)
[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-host-354e]: [`pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L1542-L1578`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L1542-L1578)
[^pr-21449]: [PR #21449](https://github.com/kubernetes-sigs/kueue/pull/21449)
[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go]: [`pkg/controller/admissionchecks/multikueue/multikueuecluster.go`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L1146-L1306)
[^CVE-2026-19274]: [CVE-2026-19274](https://nvd.nist.gov/vuln/detail/CVE-2026-19274)
[^CVE-2026-85596]: [CVE-2026-85596](https://nvd.nist.gov/vuln/detail/CVE-2026-85596)
[^CVE-2026-19283]: [CVE-2026-19283](https://nvd.nist.gov/vuln/detail/CVE-2026-19283)
[^CVE-2026-78609]: [CVE-2026-78609](https://nvd.nist.gov/vuln/detail/CVE-2026-78609)
[^CVE-2026-78600]: [CVE-2026-78600](https://nvd.nist.gov/vuln/detail/CVE-2026-78600)
[^CVE-2026-55225]: [CVE-2026-55225](https://nvd.nist.gov/vuln/detail/CVE-2026-55225)
[^CVE-2026-55226]: [CVE-2026-55226](https://nvd.nist.gov/vuln/detail/CVE-2026-55226)
[^CVE-2026-61549]: [CVE-2026-61549](https://nvd.nist.gov/vuln/detail/CVE-2026-61549)
[^CVE-2026-79767]: [CVE-2026-79767](https://nvd.nist.gov/vuln/detail/CVE-2026-79767)
[^CVE-2026-15140]: [CVE-2026-15140](https://nvd.nist.gov/vuln/detail/CVE-2026-15140)
[^CVE-2026-92574]: [CVE-2026-92574](https://nvd.nist.gov/vuln/detail/CVE-2026-92574)
[^CVE-2026-53718]: [CVE-2026-53718](https://nvd.nist.gov/vuln/detail/CVE-2026-53718)
[^CVE-2026-53714]: [CVE-2026-53714](https://nvd.nist.gov/vuln/detail/CVE-2026-53714)
[^CVE-2026-85594]: [CVE-2026-85594](https://nvd.nist.gov/vuln/detail/CVE-2026-85594)
[^CVE-2026-88877]: [CVE-2026-88877](https://nvd.nist.gov/vuln/detail/CVE-2026-88877)
[^CVE-2026-93991]: [CVE-2026-93991](https://nvd.nist.gov/vuln/detail/CVE-2026-93991)
[^CVE-2026-55636]: [CVE-2026-55636](https://nvd.nist.gov/vuln/detail/CVE-2026-55636)
[^CVE-2026-61672]: [CVE-2026-61672](https://nvd.nist.gov/vuln/detail/CVE-2026-61672)
[^CVE-2026-93539]: [CVE-2026-93539](https://nvd.nist.gov/vuln/detail/CVE-2026-93539)
[^CVE-2026-61682]: [CVE-2026-61682](https://nvd.nist.gov/vuln/detail/CVE-2026-61682)
[^CVE-2026-54246]: [CVE-2026-54246](https://nvd.nist.gov/vuln/detail/CVE-2026-54246)
[^CVE-2026-44300]: [CVE-2026-44300](https://nvd.nist.gov/vuln/detail/CVE-2026-44300)
[^CVE-2026-45720]: [CVE-2026-45720](https://nvd.nist.gov/vuln/detail/CVE-2026-45720)
[^CVE-2026-91164]: [CVE-2026-91164](https://nvd.nist.gov/vuln/detail/CVE-2026-91164)
[^CVE-2026-92393]: [CVE-2026-92393](https://nvd.nist.gov/vuln/detail/CVE-2026-92393)
[^CVE-2026-101919]: [CVE-2026-101919](https://nvd.nist.gov/vuln/detail/CVE-2026-101919)
[^CVE-2026-106487]: [CVE-2026-106487](https://nvd.nist.gov/vuln/detail/CVE-2026-106487)
[^CVE-2026-103413]: [CVE-2026-103413](https://nvd.nist.gov/vuln/detail/CVE-2026-103413)
[^CVE-2026-18533]: [CVE-2026-18533](https://nvd.nist.gov/vuln/detail/CVE-2026-18533)
[^CVE-2026-18537]: [CVE-2026-18537](https://nvd.nist.gov/vuln/detail/CVE-2026-18537)
[^CVE-2026-103546]: [CVE-2026-103546](https://nvd.nist.gov/vuln/detail/CVE-2026-103546)
[^CVE-2026-95837]: [CVE-2026-95837](https://nvd.nist.gov/vuln/detail/CVE-2026-95837)
[^pr-17088]: [PR #17088](https://github.com/kubernetes-sigs/kueue/pull/17088)
[^pr-17246]: [PR #17246](https://github.com/kubernetes-sigs/kueue/pull/17246)
[^pr-17249]: [PR #17249](https://github.com/kubernetes-sigs/kueue/pull/17249)
[^pr-17143]: [PR #17143](https://github.com/kubernetes-sigs/kueue/pull/17143)
[^cmd-kueueviz-backend-handlers-websocket_handler.go]: [`cmd/kueueviz/backend/handlers/websocket_handler.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/cmd/kueueviz/backend/handlers/websocket_handler.go)
[^cmd-kueueviz-backend-handlers-handlers.go]: [`cmd/kueueviz/backend/handlers/handlers.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/cmd/kueueviz/backend/handlers/handlers.go)
[^apis-config-v1beta2-configuration_types.go]: [`apis/config/v1beta2/configuration_types.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/config/v1beta2/configuration_types.go)
[^pkg-config-metrics.go]: [`pkg/config/metrics.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/config/metrics.go)
[^pkg-config-validation.go]: [`pkg/config/validation.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/config/validation.go)
[^pr-16035]: [PR #16035](https://github.com/kubernetes-sigs/kueue/pull/16035)
[^pr-16535]: [PR #16535](https://github.com/kubernetes-sigs/kueue/pull/16535)
[^pr-14142]: [PR #14142](https://github.com/kubernetes-sigs/kueue/pull/14142)
[^config-components-networkpolicy]: [`config/components/networkpolicy`](https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/config/components/networkpolicy)
[^charts-kueue-templates-networkpolicy]: [`charts/kueue/templates/networkpolicy`](https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/charts/kueue/templates/networkpolicy)
[^charts-kueue-values.yaml]: [`charts/kueue/values.yaml`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/charts/kueue/values.yaml)
[^CVE-2026-102649]: [CVE-2026-102649](https://nvd.nist.gov/vuln/detail/CVE-2026-102649)
[^CVE-2026-114636]: [CVE-2026-114636](https://nvd.nist.gov/vuln/detail/CVE-2026-114636)
[^CVE-2026-114640]: [CVE-2026-114640](https://nvd.nist.gov/vuln/detail/CVE-2026-114640)
[^CVE-2026-114638]: [CVE-2026-114638](https://nvd.nist.gov/vuln/detail/CVE-2026-114638)
[^CVE-2026-115356]: [CVE-2026-115356](https://nvd.nist.gov/vuln/detail/CVE-2026-115356)
[^CVE-2026-83938]: [CVE-2026-83938](https://nvd.nist.gov/vuln/detail/CVE-2026-83938)
[^CVE-2026-113788]: [CVE-2026-113788](https://nvd.nist.gov/vuln/detail/CVE-2026-113788)
[^CVE-2026-113727]: [CVE-2026-113727](https://nvd.nist.gov/vuln/detail/CVE-2026-113727)
[^CVE-2026-77524]: [CVE-2026-77524](https://nvd.nist.gov/vuln/detail/CVE-2026-77524)
[^CVE-2026-105311]: [CVE-2026-105311](https://nvd.nist.gov/vuln/detail/CVE-2026-105311)
[^CVE-2026-105312]: [CVE-2026-105312](https://nvd.nist.gov/vuln/detail/CVE-2026-105312)
[^CVE-2026-112778]: [CVE-2026-112778](https://nvd.nist.gov/vuln/detail/CVE-2026-112778)
[^CVE-2026-53999]: [CVE-2026-53999](https://nvd.nist.gov/vuln/detail/CVE-2026-53999)
[^CVE-2026-77459]: [CVE-2026-77459](https://nvd.nist.gov/vuln/detail/CVE-2026-77459)
[^CVE-2026-103314]: [CVE-2026-103314](https://nvd.nist.gov/vuln/detail/CVE-2026-103314)
[^CVE-2026-94197]: [CVE-2026-94197](https://nvd.nist.gov/vuln/detail/CVE-2026-94197)
[^CVE-2026-65172]: [CVE-2026-65172](https://nvd.nist.gov/vuln/detail/CVE-2026-65172)
[^CVE-2026-65162]: [CVE-2026-65162](https://nvd.nist.gov/vuln/detail/CVE-2026-65162)
[^CVE-2026-102340]: [CVE-2026-102340](https://nvd.nist.gov/vuln/detail/CVE-2026-102340)
[^CVE-2026-102339]: [CVE-2026-102339](https://nvd.nist.gov/vuln/detail/CVE-2026-102339)
[^CVE-2026-103002]: [CVE-2026-103002](https://nvd.nist.gov/vuln/detail/CVE-2026-103002)
[^CVE-2026-103506]: [CVE-2026-103506](https://nvd.nist.gov/vuln/detail/CVE-2026-103506)
[^CVE-2026-88984]: [CVE-2026-88984](https://nvd.nist.gov/vuln/detail/CVE-2026-88984)
[^CVE-2026-118760]: [CVE-2026-118760](https://nvd.nist.gov/vuln/detail/CVE-2026-118760)
[^CVE-2026-91168]: [CVE-2026-91168](https://nvd.nist.gov/vuln/detail/CVE-2026-91168)
[^CVE-2026-59185]: [CVE-2026-59185](https://nvd.nist.gov/vuln/detail/CVE-2026-59185)
[^CVE-2026-127077]: [CVE-2026-127077](https://nvd.nist.gov/vuln/detail/CVE-2026-127077)
[^CVE-2026-109797]: [CVE-2026-109797](https://nvd.nist.gov/vuln/detail/CVE-2026-109797)
[^CVE-2026-119115]: [CVE-2026-119115](https://nvd.nist.gov/vuln/detail/CVE-2026-119115)
[^CVE-2026-119572]: [CVE-2026-119572](https://nvd.nist.gov/vuln/detail/CVE-2026-119572)
[^CVE-2026-119573]: [CVE-2026-119573](https://nvd.nist.gov/vuln/detail/CVE-2026-119573)
[^CVE-2026-123047]: [CVE-2026-123047](https://nvd.nist.gov/vuln/detail/CVE-2026-123047)
[^CVE-2026-123059]: [CVE-2026-123059](https://nvd.nist.gov/vuln/detail/CVE-2026-123059)
[^CVE-2026-127073]: [CVE-2026-127073](https://nvd.nist.gov/vuln/detail/CVE-2026-127073)
[^CVE-2026-127080]: [CVE-2026-127080](https://nvd.nist.gov/vuln/detail/CVE-2026-127080)
[^CVE-2026-122986]: [CVE-2026-122986](https://nvd.nist.gov/vuln/detail/CVE-2026-122986)
