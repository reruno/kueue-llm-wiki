---
type: Guide
title: "Security — Best Practices Checklist for Kueue"
description: "Actionable checklist a Kueue contributor or reviewer can apply to a PR. Distilled from the `Mitigation` sections of `raw/cve/` and adapted to Kueue's code shape (controller-runtime, webhooks, scheduler cache)."
tags: [code-security]
sources:
  - id: cve-corpus
    resource: CVE records of the Kubernetes ecosystem in raw/cve of the kueue-llm-wiki repository
    title: Kubernetes ecosystem CVE corpus
  - id: CVE-2026-92393
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-92393
  - id: CVE-2026-101919
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-101919
  - id: CVE-2026-106487
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-106487
  - id: CVE-2026-26287
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-26287
  - id: CVE-2026-7767
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-7767
  - id: CVE-2026-86671
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-86671
  - id: CVE-2026-109358
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-109358
  - id: pr-17143
    resource: https://github.com/kubernetes-sigs/kueue/pull/17143
  - id: pr-17249
    resource: https://github.com/kubernetes-sigs/kueue/pull/17249
  - id: pr-17246
    resource: https://github.com/kubernetes-sigs/kueue/pull/17246
  - id: pr-17088
    resource: https://github.com/kubernetes-sigs/kueue/pull/17088
  - id: pr-16035
    resource: https://github.com/kubernetes-sigs/kueue/pull/16035
  - id: pr-17207
    resource: https://github.com/kubernetes-sigs/kueue/pull/17207
  - id: pr-14142
    resource: https://github.com/kubernetes-sigs/kueue/pull/14142
  - id: pr-17736
    resource: https://github.com/kubernetes-sigs/kueue/pull/17736
  - id: CVE-2026-102649
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-102649
  - id: CVE-2026-114638
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-114638
  - id: CVE-2026-115356
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-115356
  - id: CVE-2026-113727
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-113727
  - id: CVE-2026-113708
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-113708
  - id: CVE-2026-77524
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-77524
  - id: CVE-2026-102340
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-102340
  - id: CVE-2026-88984
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-88984
  - id: CVE-2026-91168
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-91168
  - id: CVE-2026-122310
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-122310
  - id: CVE-2026-62284
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-62284
  - id: CVE-2026-63121
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-63121
  - id: CVE-2026-126643
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-126643
  - id: CVE-2026-123047
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-123047
  - id: CVE-2026-120306
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-120306
  - id: CVE-2026-120307
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-120307
  - id: pkg-controller-core-workload_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/workload_controller.go#L157
  - id: apis-kueue-v1beta2-clusterqueue_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/clusterqueue_types.go#L116
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T16:14:25Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Security — Best Practices Checklist for Kueue

## Pre-flight checklist (paste into PR review)

### Input handling

- [ ] Every field a user can set on a Kueue CR has webhook validation (length, regex, parse). New optional fields default safely.
- [ ] Reconciler code does *not* re-parse fields that the webhook already validated — but does guard nil-checked optional fields.
- [ ] No `fmt.Sprintf` building YAML/JSON. Marshal a typed struct.
- [ ] No string concatenation building label selectors, field paths, or URLs from user data. Use the typed client and `labels.SelectorFromSet`.
- [ ] No `os/exec`, no `http.Get` to user-supplied URLs, no file path from user-supplied names.

### Resource bounds

- [ ] Every outbound API call has a `context.WithTimeout` deadline (or inherits one from the reconcile context bounded by the manager).
- [ ] Every loop over a user-supplied slice (`PodSets`, `ResourceGroups`, `Flavors`, cohort children) has a cap or a documented invariant from the webhook.
- [ ] No `make([]T, n)` where `n` comes from user data without a sanity cap.
- [ ] New metrics have bounded label cardinality — no `workload_name`, no `pod_name`, no annotation values.

### Errors and logs

- [ ] Use the `logr` logger from the context (`ctrl.LoggerFrom(ctx)`, then `log.Info` / `log.Error`) with `klog.KObj(obj)` for identifiers. Never use `%+v` of a Kubernetes object. Kueue code does not use `klog.InfoS` or `klog.ErrorS`.[^pkg-controller-core-workload_controller.go]
- [ ] Log level discipline per [code-quality: 7. Logging policy and verbosity](code-quality.md#7-logging-policy-and-verbosity): V(2) default summaries; V(3) per-object reconcile and scheduler-cycle progress; V(4) decision details; V(5) traces; V(6+) state dumps.
- [ ] No webhook response includes a full request body. Error messages are user-actionable but field-scoped.
- [ ] No event includes a secret-bearing field.

### Authentication and RBAC

- [ ] If a new CR or sub-resource is added, the bundled `config/components/rbac/role.yaml` change uses the minimum verbs needed. No wildcard verbs or resources.
- [ ] New webhooks register with `failurePolicy: Fail` unless there's a documented reason for `Ignore`.
- [ ] Any read of a `Secret` is via `resourceNames`, not a blanket verb on `secrets`.
- [ ] [multikueue](multikueue.md) kubeconfigs: never logged, never echoed in status, never with `insecure-skip-tls-verify: true`.

### Nil-safety and crash resistance

- [ ] Every deref of an optional pointer field (`workload.Status.Admission`, `cq.Spec.FairSharing`, optional sub-structs) is guarded. `cq.Spec.CohortName` is a string, not a pointer: check it for the empty value.[^apis-kueue-v1beta2-clusterqueue_types.go]
- [ ] Reconcile errors that come from invalid CR content terminate the reconcile *without* re-enqueue. Status records the error; the controller does not crash-loop on bad input.
- [ ] Goroutines launched outside the controller-runtime workqueue have a deferred recover or a documented panic-policy.

### Guard coverage and identity (added 2026-09-29)

- [ ] Any cluster-scoped object created from a namespaced object includes the namespace or UID in its name; a name collision cannot overwrite another tenant's object ([security-authn-authz](security-authn-authz.md)).
- [ ] Every path to a protected operation applies the same check: each integration adapter, each selector operator (`In`, `NotIn`, `!=`), each RPC kind. Negated and sibling forms have tests.
- [ ] `ValidateUpdate(old, new)` validates `new`; a test with a valid old and invalid new value exists for each new field. Copy-pasted validators read the intended field.
- [ ] Webhook rules name the exact plural resource and subresource; an integration test proves the webhook fires.
- [ ] A conflict or missing configuration falls back to the **stricter** behaviour, and an unset trust anchor or secret never disables verification.
- [ ] An exemption or exclusion applies at the granularity it was written (one object, not the whole namespace).
- [ ] A destructive action driven by a tenant-writable compound key verifies ownership of every part of the key; use UID preconditions on delete.
- [ ] After a permission-denied outcome, anything already granted (finalizer, copied Secret, binding) is revoked.
- [ ] Size fields taken from untrusted archives, headers, or URL-fetched payloads are capped **before** allocation; decompressors are wrapped in `io.LimitReader`; webhook bodies use `http.MaxBytesReader`.
- [ ] Optional fields are nil-guarded even when a `recover()` exists: a persistent poison object re-panics on every reconcile.
- [ ] No fixed log leak without a test that greps captured logs for the secret.
- [ ] Single-use tokens or approvals use an optimistic-concurrency write (`resourceVersion`), not read-then-write.

### Update path, credentials and defaults (added 2026-10-21)

- [ ] Each `ValidateCreate` check on a queue, priority, prebuilt-workload or pod-group field has a `ValidateUpdate` twin, and "is this job managed?" on update considers the old object as well as the new one (CVE-2026-92393; Kueue #13293) ([security-authn-authz](security-authn-authz.md)).
- [ ] Any new credential source (kubeconfig, ClusterProfile, token) is validated like MultiKueue's `validateKubeconfig`: no exec plugins, auth providers, token or CA file paths, basic auth, or `insecure-skip-tls-verify` (CVE-2026-101919).
- [ ] A missing or unsupported credential configuration is an error. Nothing falls back to `rest.InClusterConfig()` (CVE-2026-106487).
- [ ] Defaulting and multi-phase setup never overwrite a security-relevant value set earlier. A test asserts the final effective configuration (CVE-2026-26287).
- [ ] HTTP clients that carry credentials do not follow cross-host redirects. URLs from config or CRs pass a scheme allow-list before the host check (CVE-2026-7767, CVE-2026-86671).
- [ ] New file writes use `0600`/`0644` and `0700`/`0755`, never world-writable (CVE-2026-109358).

### Modes, cache keys and authorization scope (added 2026-10-21)

- [ ] Security-relevant modes (auth mode, access-control mode) are enums validated at startup; an unknown value is an error (Kueue pr-17143).
- [ ] Cache keys that represent an identity use a length-prefixed or structured encoding, hashed; no delimiter joins of groups or extra values (Kueue pr-17249).
- [ ] Every resource kind whose data appears in a response is authorized for the caller; an authorizer error denies; live streams require `watch` (Kueue pr-17246, pr-17088).
- [ ] Ownership checks read the stored object, not the request body (CVE-2026-113727).
- [ ] Commands built from input use `--` before positional arguments (CVE-2026-113708).
- [ ] No CR or config field can direct Kueue's own ServiceAccount token to an endpoint (CVE-2026-77524).
- [ ] An "authentication off" option is feature-gated, limited to loopback, keeps TLS and logs a warning, as `metrics.accessControlMode: None` does (pr-16035).

### Streams, derived keys and deploy-time controls (added 2026-10-28)

- [ ] Every informer or watch whose events reach a caller is authorized with `watch` for that resource, separately from the route's primary check; an authorizer error closes the stream (Kueue pr-17207).
- [ ] Long-lived sessions re-validate the original credential on a bounded interval and treat an error as revoked. KueueViz WebSockets re-run TokenReview every 30 s (CVE-2026-115356).
- [ ] An empty or unset secret or security field never means "skip the check" (CVE-2026-102649).
- [ ] Names or keys derived by normalization (dot-to-dash, lower-casing, truncation, short hashes) are checked for collisions before they carry permissions, quota or config (CVE-2026-114638).
- [ ] Additive deploy-time controls (NetworkPolicy rules, aggregated RBAC) ship opt-in unless they are proven not to widen existing policy. A new or moved listener port updates `config/components/networkpolicy` and the Helm port helper (Kueue pr-14142).

### Supply chain

- [ ] No new direct dependency without a one-line justification in the PR body.
- [ ] No `replace` directive in `go.mod` without a tracked issue and target removal version.
- [ ] No `curl | sh` in any added script or Dockerfile.
- [ ] CI workflow additions pin actions to a SHA.
- [ ] A workflow that runs repository code with a write token uses `pull_request` (not `pull_request_target`), keeps actor/author checks, and never serves forks (Kueue pr-17736; see [security-supply-chain: CI workflows that write to PR branches (2026-10)](security-supply-chain.md#ci-workflows-that-write-to-pr-branches-2026-10)).

## Kueue-specific guardrails

These are not in the CVE corpus mitigation text but follow from Kueue's design:

1. **Status updates are at-least-once.** A bug that publishes secret-bearing data into status leaks every retry. Audit *before* you write to `.status`.
2. **The scheduler cache is per-cycle.** A panic in cache construction wedges the entire scheduling loop. The [6-phase cycle](scheduler-internals.md) should fail closed on a single bad object, not abort the whole snapshot. [code-quality](code-quality.md) lists this concern too.
3. **Feature gates open new attack surface.** A feature gated to alpha should have its security-relevant assumptions documented. The [feature-gate lifecycle](feature-gates.md) doesn't currently require this; treat it as best practice.
4. **Integrations import third-party SDKs.** Each adapter in `pkg/controller/jobs/<framework>/` brings the framework's CRD types. Audit when those types contain credential-like fields (`RayCluster` head-node secret refs, `SparkApplication` driver env).
5. **The `kueue.x-k8s.io/` annotation namespace is reserved.** Anything reading or writing annotations should be specific about which keys it touches. Generic loops over `obj.Annotations` are a footgun.

## Suggested review commands

Run from a Kueue checkout against a PR branch:

```bash
# Logging hygiene
git grep -nE '%\+v|%#v' pkg/

# Forbidden surfaces
git grep -n 'os/exec\|InsecureSkipVerify' pkg/

# Bounded label-selector construction
git grep -nE 'fmt\.Sprintf.*kueue\.x-k8s\.io' pkg/

# Wildcard RBAC
grep -nE "verbs:\s*\['\*'\]|resources:\s*\['\*'\]" config/components/rbac/role.yaml

# Webhook failure policy
grep -n 'failurePolicy' config/components/webhook/manifests.yaml
```

These complement the [test pyramid](testing.md) — they don't replace integration tests but catch the patterns no test will exercise.

## When in doubt

The CVE corpus has no Kueue-specific entries as of 2026-09. Use the most-similar Kubernetes CVE as a template. Two starting points:

- For DoS-class concerns: `raw/cve/CVE-2019-11253.md` (API server YAML/JSON), `raw/cve/CVE-2022-39272.md` (Flux invalid `.spec.interval`).
- For RBAC concerns: `raw/cve/CVE-2018-16886.md` (etcd RBAC), `raw/cve/CVE-2019-11247.md` (cross-namespace CR access).

## Checklist additions (2026-11-24)

Add these to the pre-flight list above.

- [ ] **Namespace from the request**: every handler that accepts a namespace runs a SubjectAccessReview for it, and the empty-namespace form fails closed (CVE-2026-102340, CVE-2026-88984).
- [ ] **Authorization caches** are keyed by immutable UID, evicted on close or deletion, and time-bounded (CVE-2026-91168).
- [ ] **A cached or merged result** is re-authorised like a fresh one; conflicts deny rather than fall back (CVE-2026-119572, CVE-2026-119573).
- [ ] **Same string validated and used**: no `Clean` then use-raw; `#`, `?` and `..` rejected in path segments (CVE-2026-122310).
- [ ] **Kubeconfig and client config from a CR**: `exec`, `auth-provider`, file paths and `server` all validated (CVE-2026-62284).
- [ ] **Hostnames lower-cased** before comparison; allow-lists preferred over reject-lists (CVE-2026-63121).
- [ ] **Cache keys include namespace**; tenant-writable annotations are not trusted (CVE-2026-88982).
- [ ] **No secret values** in ConfigMaps, CRs, Helm templates or status (CVE-2026-126643, CVE-2026-123047).
- [ ] **File paths from tenant data** use `os.OpenRoot` or equivalent (CVE-2026-120307); privileged pods share no namespace with tenant-controlled steps (CVE-2026-120306).
- [ ] **Feature-gated or Alpha APIs** get the same authz tests as stable ones (CVE-2026-103506).
- [ ] **Validation endpoints** have no side effects (CVE-2026-120091).

## Related pages

- [security](security.md)
- [security-code-patterns](security-code-patterns.md)
- [security-denial-of-service](security-denial-of-service.md)
- [security-authn-authz](security-authn-authz.md)
- [security-information-disclosure](security-information-disclosure.md)
- [security-injection-and-input-validation](security-injection-and-input-validation.md)
- [security-supply-chain](security-supply-chain.md)
- [code-quality](code-quality.md)

[^pkg-controller-core-workload_controller.go]: [pkg/controller/core/workload_controller.go#L157](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/workload_controller.go#L157)
[^apis-kueue-v1beta2-clusterqueue_types.go]: [apis/kueue/v1beta2/clusterqueue_types.go#L116](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/clusterqueue_types.go#L116) (`CohortName CohortReference`) and [#L175](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/clusterqueue_types.go#L175) (`FairSharing *FairSharing`)
