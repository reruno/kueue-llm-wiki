---
type: Guide
title: "Security — Injection, Input Validation, Path Traversal, and Code Execution"
description: "Combined coverage for Injection (27), Path Traversal (13), and Code Execution (236) CVE categories — they share the same root cause (untrusted input crossing a parse/exec boundary) and the same mitigations (validate at boundary, allowlist, type-safe builders)."
tags: [code-security]
sources:
  - id: cve-corpus
    resource: CVE records of the Kubernetes ecosystem in raw/cve of the kueue-llm-wiki repository
    title: Kubernetes ecosystem CVE corpus
  - id: CVE-2018-17450
    resource: https://nvd.nist.gov/vuln/detail/CVE-2018-17450
  - id: CVE-2019-10165
    resource: https://nvd.nist.gov/vuln/detail/CVE-2019-10165
  - id: CVE-2019-11246
    resource: https://nvd.nist.gov/vuln/detail/CVE-2019-11246
  - id: CVE-2019-1002101
    resource: https://nvd.nist.gov/vuln/detail/CVE-2019-1002101
  - id: CVE-2021-25741
    resource: https://nvd.nist.gov/vuln/detail/CVE-2021-25741
  - id: CVE-2022-23524
    resource: https://nvd.nist.gov/vuln/detail/CVE-2022-23524
  - id: CVE-2025-15613
    resource: https://nvd.nist.gov/vuln/detail/CVE-2025-15613
  - id: CVE-2026-80352
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-80352
  - id: CVE-2026-77180
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-77180
  - id: CVE-2026-52831
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-52831
  - id: CVE-2026-53713
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-53713
  - id: CVE-2026-84721
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-84721
  - id: CVE-2026-59341
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-59341
  - id: CVE-2026-55797
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-55797
  - id: CVE-2026-18529
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-18529
  - id: CVE-2026-108546
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-108546
  - id: CVE-2026-86671
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-86671
  - id: CVE-2026-7767
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-7767
  - id: CVE-2026-55252
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-55252
  - id: CVE-2026-105985
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-105985
  - id: CVE-2026-108570
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-108570
  - id: CVE-2026-113708
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-113708
  - id: CVE-2026-113672
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-113672
  - id: CVE-2026-113709
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-113709
  - id: CVE-2026-92982
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-92982
  - id: CVE-2026-47218
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-47218
  - id: CVE-2026-77934
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-77934
  - id: CVE-2026-113788
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-113788
  - id: CVE-2025-30050
    resource: https://nvd.nist.gov/vuln/detail/CVE-2025-30050
  - id: CVE-2026-122310
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-122310
  - id: CVE-2026-121374
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-121374
  - id: CVE-2026-123810
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-123810
  - id: CVE-2026-62284
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-62284
  - id: CVE-2026-97373
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-97373
  - id: CVE-2026-120307
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-120307
  - id: CVE-2026-120091
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-120091
  - id: CVE-2026-63121
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-63121
  - id: CVE-2026-79754
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-79754
  - id: CVE-2026-100839
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-100839
  - id: CVE-2026-92568
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-92568
  - id: CVE-2026-86590
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-86590
  - id: CVE-2026-45723
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-45723
  - id: CVE-2026-86503
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-86503
  - id: CVE-2026-47680
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-47680
  - id: CVE-2026-93537
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-93537
  - id: CVE-2026-19444
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-19444
  - id: CVE-2026-100838
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-100838
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go#L1337
  - id: pkg-controller-admissionchecks-multikueue-multikueuecluster.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L1318
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T16:12:58Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Security — Injection, Input Validation, Path Traversal, and Code Execution

## Why this matters for Kueue

Kueue's controller does not execute user-supplied code or shell out (the only `os/exec` is `kueuectl` passthrough, `cmd/kueuectl/app/passthrough/passthrough.go`). It reads files only from admin-controlled paths: the Configuration file (`pkg/config/config.go`) and MultiKueue `locationType: Path` kubeconfigs, which are prefix-confined to `/etc/multikueue/kubeconfigs/` by the `MultiKueueKubeConfigPathValidation` feature gate (`pkg/controller/admissionchecks/multikueue/multikueuecluster.go`). The gate is Beta and on by default since v0.20 (Alpha, off, in v0.19). When an admin disables the gate, the controller accepts any path.[^pkg-features-kube_features.go][^pkg-controller-admissionchecks-multikueue-multikueuecluster.go] That keeps CWE-78 command injection and CWE-22 path traversal low, not absent. Four lower-impact attack surfaces remain:

1. **Constructed API requests.** Building label selectors, field paths, or URLs from `workload.Name` or annotation values.
2. **Template rendering.** Anywhere Kueue formats an output by interpolating a user-supplied string — webhook responses, events, log messages, or future Helm-style template fields.
3. **Decoded payloads.** YAML/JSON re-parsing of embedded strings (e.g. an integration's nested `template` field).
4. **The [KueueViz UI](dashboard.md).** A standard web UI surface: XSS (CWE-79), CSRF (CWE-352), open redirect (CWE-601).

## Patterns to flag in review

### Injection (CWE-74, CWE-77, CWE-78, CWE-89, CWE-94, CWE-918)

From the corpus:

- **Building API server URLs from user-controlled namespace/name fields.** Mitigation: use the typed Kubernetes client (`client.Get(ctx, types.NamespacedName{...}, obj)`), never construct REST paths by string concatenation. Kueue already follows this pattern; the rule kicks in only if someone adds direct HTTP code.
- **SSRF via container image URLs or init-container pull specs (CWE-918).** Kueue does not fetch URLs server-side, but [admission-check](admission-check.md) implementations might. Validate that any new admission check doesn't dereference user-supplied URLs from the controller pod.
- **An endpoint named in a CR, dialled with cluster data in the body (CWE-918).** `CVE-2025-15613` (Kyverno < 1.13.4, CVSS 6.5, `PR:L`): a user who may create `(Cluster)Policies` puts an external URL in a policy's `apiCall`/`service` configuration. The feature is documented for in-cluster Services but resolves external addresses too, and the policy *context* — which can include Secret contents — travels in the request, so a low-privilege author exfiltrates cluster data to a server they control. Two rules for Kueue: an "in-cluster only" endpoint field must be **enforced**, not just documented (resolve and reject non-cluster addresses); and never attach object context to an outbound request whose destination the requester chose.
- **Using `fmt.Sprintf` to construct YAML/JSON payloads.** Always marshal a typed struct; never string-build YAML.
- **Executing user-supplied strings via `exec.Command` without allowlist (CWE-78).** Kueue contains no `os/exec` calls in `pkg/`; verify on review.
- **Template injection in labels/annotations rendered server-side (CWE-94).** If a feature renders `Sprintf(format, userInput)` where `format` could be tenant-supplied, both the format string and the args are untrusted — use `%q` for safe quoting or fixed format strings only.

### Input validation (CWE-20)

The corpus's CWE-20 entries cluster around two patterns:

1. **Field-format validation missing in the webhook.** Anything the controller parses (durations, IPs, selectors, label keys) must be validated in [the validating webhook](webhooks.md) before the controller sees it. The Flux CVE-2022-39272 pattern is in [security-denial-of-service](security-denial-of-service.md) for a reason — invalid input that survives admission causes DoS.
2. **Missing length / regex bounds.** Label values, annotation keys, and the controller's own annotation namespace (`kueue.x-k8s.io/...`) should have explicit length caps in webhook validation.

### Path traversal (CWE-22, CWE-61, CWE-363)

Limited Kueue surface, but applies if anyone adds:

- File-path construction from CR fields (`filepath.Join(base, userName)` without `filepath.Clean` + prefix check).
- TAR/ZIP extraction (the `kubectl cp` family of CVEs — never extract entries with `..` in their path).
- Symlink-following file reads.

### Code execution and deserialization (CWE-94, CWE-502)

- **`yaml.Unmarshal(data, &interface{})`** with the permissive YAML scheme allows constructor injection in some libraries. Use the typed scheme via `sigs.k8s.io/yaml` or `runtime.Decode`.
- **`encoding/gob`** is not safe on untrusted input. Don't use it on the boundary.
- **`text/template` / `html/template`** rendering a template whose body is user-supplied — pin to safe-only constructs or refuse.

### XSS / CSRF / Open Redirect (CWE-79, CWE-352, CWE-601)

Applies to [KueueViz](dashboard.md). The CVE corpus has 11 XSS, 6 CSRF, and 1 open-redirect entries — most against Kubernetes Dashboard / ArgoCD / Jenkins UIs. Standard mitigations:

- Render values server-side with proper escaping (`html/template`, not `text/template`).
- CSRF tokens on state-changing requests.
- Validate any `?redirect=` parameter against an allowlist of internal paths.

## Mitigation pattern in CVE corpus

> Validate and sanitize all user-supplied namespace, name, and label values before using them to construct API requests or YAML payloads. Use the Kubernetes API typed clients rather than string-built URLs. Never pass user-supplied data to `exec.Command` or shell evaluation. Use a strict allowlist for any image or binary references.

For Kueue, the simplified rule is: **validate at the webhook boundary, then trust the typed object thereafter.** Re-validation in the reconciler is fine for defense-in-depth but cannot replace webhook validation, because some objects bypass webhooks (existing CRs at upgrade, or objects written while the webhook is not registered). Note: `kubectl --validate=false` turns off only schema validation; admission webhooks still run.

## Specific checks during PR review

- `git grep -nE 'fmt\.Sprintf.*yaml|fmt\.Sprintf.*json' pkg/` — flag every hit.
- `git grep -n 'os/exec' pkg/` — should be empty.
- `git grep -n 'http\.Get\|http\.Post' pkg/` — flag every hit; verify the URL is not derived from CR content.
- `git grep -n 'filepath\.Join' pkg/` — verify the second arg is not user-supplied.

## Connection strings and file paths built from CR fields

Two 2026 entries sharpen the "untrusted input crossing a parse boundary" rule for controllers that act on CR fields:

- `CVE-2026-53572` (KEDA, CWE-74/89): `pkg/scalers/postgresql_scaler.go` builds libpq connection strings from tenant-controlled `host`, `port`, `userName`, `dbName`, `sslmode` and `password`, while `escapePostgreConnectionParameter()` only quotes values containing a **literal space**. Tabs, newlines, carriage returns, form feeds, vertical tabs, quotes and backslashes therefore create additional key-value tokens when `pgx` parses the string, letting an attacker who can write a `TriggerAuthentication` or `ScaledObject` redirect the connection to their own server or turn off TLS. **Escaping that enumerates "the delimiter" is almost always wrong** — use a structured builder (`url.Values`, `pgx.ConnConfig`) instead.
- `CVE-2026-75889` (Grafana Alloy, CWE-552): `ServiceMonitor.bearerTokenFile` lets anyone with ServiceMonitor write access name an **arbitrary local file**, which Alloy reads and sends as a bearer token to an attacker-controlled scrape endpoint — including its own projected ServiceAccount token. Any CR field that names a path on the controller's filesystem is a credential-exfiltration primitive; Kueue should keep file paths confined to the operator Configuration and never accept one from a CR.

## 2026-09 additions: injection into generated config, commands and manifests

The new entries fall into four sub-patterns. None is a Kueue CVE; the reviewer rule is stated for each.

### Text-built configuration, commands and manifests

| CVE | Product / versions | CWE, CVSS | Mechanism |
| --- | --- | --- | --- |
| CVE-2026-80352 | Apache Camel K 2.0.0-2.9.2, 2.10.0-2.10.1 (fixed 2.9.3, 2.10.2, 2.11.0) | CWE-94, 9.8 Critical | YAML injection in CR configuration lets a CR author inject arbitrary Kubernetes objects created with the operator's privileges[^CVE-2026-80352] |
| CVE-2026-77180 | NGINX Ingress Controller | CWE-76, 8.3 | annotation values written unsanitised into generated NGINX config; attacker injects directives, creates or deletes files[^CVE-2026-77180] |
| CVE-2026-52831 | Nuclio < 1.16.4 | CWE-78, 8.0 | controller builds `/bin/sh -c "curl ..."` for a CronJob from `event.headers` keys and `event.body`[^CVE-2026-52831] |
| CVE-2026-79754 | Nuclio 1.6.19-1.17.1 | CWE-77, no CVSS | `spec.build.tempDir` spliced into a shell command in the Kaniko builder; dashboard ServiceAccount has wildcard access[^CVE-2026-79754] |
| CVE-2026-53713 | Envoy Gateway < 1.7.4 / 1.8.1 | CWE-20, 9.1 Critical | Lua validator's path normaliser did not collapse `//`, so a deny-list of critical paths was bypassed by `//etc/...`[^CVE-2026-53713] |
| CVE-2026-100839 | Contrast < 1.18.0 | CWE-94, 8.4 | "BadAML": host-supplied ACPI/AML bytecode executed by the guest kernel[^CVE-2026-100839] |

**Reviewer rules.** (1) Never render a CR or annotation value into a config file, shell string or YAML by `fmt.Sprintf` or `text/template`; build a typed object and marshal it. This restates the existing rule with three fresh 8.0+ examples, and Camel K shows the payload is not only commands but *whole manifests* created under the operator's identity. (2) A **deny-list** of paths or tokens is bypassed by any alternate spelling (`//`, `..`, case, encodings); canonicalise with `filepath.Clean` and prefer an allow-list, and compare only after canonicalisation. (3) Data from the layer below you (host to guest, tenant to operator) is untrusted even when the schema is well formed. Kueue currently has no `os/exec` or template rendering in `pkg/`, so these are guard-rails for future features (for example templated AdmissionCheck parameters).

### SSRF: controller dials a tenant-chosen destination

- **Ansible Automation Platform automation-controller, CVE-2026-84721** (CWE-918, 6.4): SMTP host and port from a notification template are dialled without blocking loopback, link-local or reserved ranges; connection errors are reflected in the notification record, giving an open/closed/filtered port-scan oracle, and a shared template's stored SMTP password can be sent to an attacker host[^CVE-2026-84721].
- **MLRun <= 1.11.0, CVE-2026-92568** (CWE-918, 5.4): a run's `WebhookNotification` sends HTTP requests from the API server to internal addresses or cloud metadata on terminal state[^CVE-2026-92568].
- **Eclipse Che 7.79.0-7.121.0, CVE-2026-86590** (CWE-918, no CVSS): `POST /dashboard/api/data/resolver` GETs any caller-supplied URL, reaching `169.254.169.254` and in-cluster Services; the operator allow-list was not applied[^CVE-2026-86590].
- **Omni < 1.6.6 / 1.7.3, CVE-2026-45723** (CWE-20/22/918, 2.7): `TalosVersion` unvalidated and joined with `url.URL.JoinPath`, whose normalisation turns `..` segments into requests to unintended paths on the image-factory host[^CVE-2026-45723].
- **JetBrains IntelliJ IDEA < 2026.2.2, CVE-2026-86503** (CWE-918, 3.3): opening an untrusted project triggers Kubernetes spec-source URL fetches[^CVE-2026-86503].

These extend the existing `CVE-2025-15613`, `CVE-2026-71208` and `CVE-2026-73263` entries. Two new refinements: **an error message that distinguishes connect outcomes is itself a scanning oracle**, so status conditions for an unreachable MultiKueue worker or AdmissionCheck endpoint should carry a generic reason; and **URL-joining helpers normalise `..`**, so a path segment from a CR must be validated as a version or name before `JoinPath`.

### Path traversal and unsafe archive/file reads

- **Flux source-controller 0.0.17-1.8.4, CVE-2026-47680** (CWE-23, no CVSS): object keys in a `Bucket` write fetched data outside the per-reconciliation working directory[^CVE-2026-47680].
- **Rancher Fleet 0.12-0.16 (fixed 0.16.2, 0.15.7, 0.14.11, 0.13.16, 0.12.20), CVE-2026-93537** (CWE-23, 6.5): bundle content from a Git repository makes Fleet read files from the processing environment, including Helm registry credentials, into the generated `Bundle`[^CVE-2026-93537].
- **kubectl `cp` on Windows, CVE-2026-19444** (CWE-22, 6.5): a malicious `tar` in the container writes to arbitrary local paths[^CVE-2026-19444]. Another instance of the `CVE-2019-11246` family; `kueuectl` does not extract archives.
- **Contrast < 1.19.1, CVE-2026-100838** (CWE-59, 8.1): a flawed CopyFile policy allowed arbitrary writes to the guest root filesystem[^CVE-2026-100838].

**Rule:** any name arriving from a remote listing (object key, tar entry, chart file name) must be resolved with `filepath.Join(root, name)` followed by a check that the result has the prefix `root + separator`; symlinks need `os.Root` or `EvalSymlinks`. Prefer Go 1.24's `os.Root` for any future Kueue code that writes files.

### Side channel through templates

**Sealed Secrets, CVE-2026-59341** (CWE-203, 4.2): the unauthenticated `POST /v1/verify` and `/v1/rotate` handlers unsealed a secret and then rendered Go templates from `spec.template.data`, which was **not bound into the AEAD label**. An attacker copies a victim's metadata and ciphertext, swaps in `{{ if eq (substr 0 1 .password) "S" }}ok{{ else }}{{ fail "x" }}{{ end }}` and reads HTTP 200 versus 409 as one bit per request[^CVE-2026-59341]. Rules: every field that influences interpretation of ciphertext must be inside the authenticated data; never evaluate tenant templates in a context that contains decrypted data; and do not map internal errors to distinguishable status codes on unauthenticated endpoints.

## 2026-10 additions

None is a Kueue CVE; Kueue has no `os/exec`, template rendering or tenant-URL fetch in `pkg/`, so these strengthen existing rules for future features ([security: 2026-10 wave: what the 26 new CVEs add](security.md#2026-10-wave-what-the-26-new-cves-add)).

### Shell commands built from config fields

- **Argo CD 2.11.0 to before 3.3.15 / 3.4.10 / 3.5.4 / 3.6.0-rc2, CVE-2026-55797** (CWE-78, 8.8): when the repo-server cloned an SSH Git repository with a proxy URL, it embedded the proxy host and port in an SSH `ProxyCommand` run through a shell without neutralising metacharacters. Anyone who can create or update a repository or repository-credential template ran commands in the repo-server and read its Git, Helm and OCI credentials[^CVE-2026-55797].
- **IBM Maximo Location Service for Esri 9.0-9.2, CVE-2026-18529** (CWE-78, 8.7): a user-controlled value was passed to a shell command in a Kubernetes operator task[^CVE-2026-18529].
- **Spotweb <= 1.5.8, CVE-2026-108546** (CWE-78, 7.5): a spot title was substituted unescaped for `$SPOTTITLE` and passed to `exec()`[^CVE-2026-108546]. Not Kubernetes; same rule.

The Argo CD case shows the field need not look like a command: a **proxy host** became shell text. Kueue analogue: a MultiKueue kubeconfig's `proxy-url` is consumed by client-go as a URL, not through a shell. Any future feature that turns a host, port or path into an `ssh`/`sh -c` argument must use `exec.Command` with an argv slice and validate the host as a hostname.

### SSRF via scheme and redirect

- **Eclipse Che >= 7.29.0, CVE-2026-86671** (CWE-73/522/918, no CVSS, no fix available): `/api/scm/resolve` and `/api/factory/resolver` passed an attacker URL to `new URL(url).openConnection()` with no scheme or host allow-list and returned the body. The `file://` scheme read the pod's ServiceAccount token at `/var/run/secrets/kubernetes.io/serviceaccount/token`. HTTP reached `169.254.169.254`. The user's stored SCM token was attached as `Authorization` to a host of the attacker's choosing[^CVE-2026-86671]. This extends the SSRF list above with the **scheme** dimension: an allow-list of hosts is not enough if `file://` (or `gopher://`, `unix://`) is accepted.
- **GitLab CE/EE 13.11 to before 19.2.8 / 19.3.5 / 19.4.2, CVE-2026-7767** (CWE-601, 5.8): a user controlling a Kubernetes agent could make the Kubernetes proxy send authentication tokens to an unintended server through improper redirect validation[^CVE-2026-7767].
- **OpenRun < 0.17.7, CVE-2026-55252** (CWE-601): redirect-URL restrictions were bypassable, an open redirect[^CVE-2026-55252].

**Rules:** (1) URLs from a CR or config are parsed, then the scheme is checked against an allow-list (`https`, and `http` only where documented) before any host check. (2) A client that attaches credentials must not follow redirects to another host. Go's `http.Client` drops `Authorization` on a cross-domain redirect only when the header was set on the original request. Credentials added by a wrapping `RoundTripper` (as client-go auth transports do) are added again on every hop, so set `CheckRedirect` to stop or allow same-host only. (3) [dashboard](dashboard.md) and any future Kueue UI must not take a post-login or "return to" URL from a query parameter without same-origin validation.

### Template injection

**Craft CMS 5.10.13.2, CVE-2026-105985** (CWE-1336, 8.8): request-controlled component classes and property overrides made `renderObjectTemplate()` evaluate attacker Twig outside a sandbox, reaching `system()`. **Furion <= 4.9.9.95, CVE-2026-108570** (CWE-1336, 6.3): `ViewEngine.RunCompile` compiled attacker-supplied template content[^CVE-2026-105985][^CVE-2026-108570]. Both are outside Kubernetes and restate the existing rule: never evaluate a tenant-supplied string as a template. In Go, `text/template` with a FuncMap that reaches `os`/`exec` is the equivalent.

## 2026-10-21 additions

None is a Kueue CVE ([security: 2026-10-21 wave: what the 20 new CVEs add](security.md#2026-10-21-wave-what-the-20-new-cves-add)). Kueue still has no `os/exec` in `pkg/`. The only `os/exec` in the shipped Go code is `cmd/kueuectl/app/passthrough/passthrough.go`, which runs `kubectl` for passthrough subcommands, and the only template package is `html/template` in the docs generator `cmd/kueuectl-docs` (`raw/kueue` grep).

### Argument injection: missing end-of-options separator

**Argo CD 2.7.0 until 3.3.15 / 3.4.10 / 3.5.4, CVE-2026-113708** (CWE-88, 9.9): Kustomize passed the `ref`/`version` query value of a remote resource URL to `git fetch` without a `--` separator. A value starting with `-` was parsed as `--upload-pack=<cmd>` and ran a command in the repo-server when the remote used a local transport such as `file://`. Blocking egress did not help because the transport never left the Pod[^CVE-2026-113708]. **Rule:** argv-slice `exec.Command` prevents shell injection but **not option injection**. Put `--` before positional arguments taken from input, or reject values starting with `-`. This applies to `kueuectl` passthrough and to release scripts under `hack/` that pass refs, versions or branch names to `git`, `gh` or `kubectl`. A 2026-10-28 reinforcement: Lagoon's core `ssh` service, CVE-2026-113788 (CWE-78), let any Lagoon user run arbitrary code, up to administrative permissions, through crafted command arguments. Exploitation shows up as `too many arguments` in the service log[^CVE-2026-113788]. Note on `kueuectl` passthrough: it `syscall.Exec`s `kubectl` with the user's own `os.Args` on the user's machine, so it crosses no privilege boundary. The rule matters for code that builds argv from cluster objects or PR metadata, for example `hack/cherry_pick_pull.sh`, which passes PR numbers and fetched SHAs to `git` and `gh`.

Also reinforcing only: CGM CLININET, CVE-2025-30050 (CWE-94), imported a module **named by a query parameter** and ran it as root[^CVE-2025-30050]. Kueue has no plugin loading by name. Keep it that way for any future extension point: select from a compiled-in registry, as the job-framework integrations do, never by a user-supplied path or module name.

### File reads and plugins under a repository's control

- **Argo CD, CVE-2026-113672** (CWE-22, 9.9): the jsonnet importer did not confine `import`, `importstr` and `importbin` to the repo root (absolute paths, `..`, symlinks), so manifests could read `/proc/self/environ`, SA tokens and keys[^CVE-2026-113672].
- **Argo CD, CVE-2026-113709** (CWE-829, 9.9): `helmGlobals.configHome` pointed Helm's config and data directories into the repo, and Helm loaded a downloader plugin from `<configHome>/.data/plugins` without an install step[^CVE-2026-113709].

**Rule:** a tool run on tenant content must have its search paths, config directories and plugin directories fixed by the controller, never by the content. Confine includes with a resolved-path prefix check after `filepath.EvalSymlinks`.

### Template injection in operators

**Ansible Operator Plugins, CVE-2026-92982** (CWE-1336, 8.5): CR spec values were rendered by Ansible, so embedded Jinja2 expressions ran in the operator Pod with its cluster-wide ServiceAccount[^CVE-2026-92982]. Same rule as the 2026-10 template entries; it is the operator-framework version.

### Trusted-artefact bypass

**runwasi < 0.6.1, CVE-2026-47218** (CWE-502): `containerd-shim-wasmtime-v1` treated Wasmtime precompiled bytes found in an OCI image layer as a trusted precompile-cache artefact and deserialized them as native code, skipping WebAssembly validation[^CVE-2026-47218]. **Rule:** data that arrives with untrusted input must never be read through the code path meant for the component's own cache. Kueue analogue: anything Kueue reads back from an object annotation it normally writes itself (for example `kueue.x-k8s.io/workload` on Pods and Pod templates) must be validated on read, because a tenant can write the same annotation on objects they create.

### Denylist "sandboxes"

**Coze Studio < 0.5.0, CVE-2026-77934** (CWE-1188, 8.8): a regex filter on Python imports was bypassed with `__import__('subprocess')`[^CVE-2026-77934]. Filtering code text is not isolation.

## 2026-11-24 additions

> Kueue relevance: none of the products is a Kueue dependency. The rules below apply to code that formats tenant-controlled strings.

| CVE | Product | Class | Lesson for Kueue |
| --- | --- | --- | --- |
| CVE-2026-122310 | Kyverno 1.19.1, fixed 1.19.2 (9.9) | CWE-436, path validated after `path.Clean` but executed raw; `#`/`?` hid `../` | Validate the exact string that is used. Reject `#`, `?` and `..` in segments that become URL paths, or build the URL from parts[^CVE-2026-122310] |
| CVE-2026-121374 | Checkmk Kubernetes agent | CWE-88, node role value injected into command arguments, writing arbitrary files | Pass `--` before user data, validate against `validation.IsValidLabelValue`[^CVE-2026-121374] |
| CVE-2026-123810 | Dynatrace MCP server <2.1.1 | CWE-89, DQL injection broke a read-only tool contract | A "read-only" label is enforced by the query builder, not by the caller; use parameterised or typed APIs[^CVE-2026-123810] |
| CVE-2026-62284 | OSAC operator | CWE-94/918, kubeconfig `exec` plus `server` SSRF | See [security-authn-authz: Kubeconfigs from Secrets run code](security-authn-authz.md#kubeconfigs-from-secrets-run-code); validate `server` as well as `exec`[^CVE-2026-62284] |
| CVE-2026-97373 | draw.io <30.3.8 | CWE-918, SSRF block-list missed `100.64.0.0/10` | Use an allow-list plus resolved-IP checks[^CVE-2026-97373] |
| CVE-2026-120307 | Beta9 worker (9.9) | CWE-22/59, `filepath.Join` after prefix check, symlinks followed | `os.OpenRoot` confines parent-directory and symlink lookups[^CVE-2026-120307] |
| CVE-2026-120091 | Temporal Server (no CVSS) | CWE-78/749, a provider built a Kubernetes client from the caller's request config and ran a command during read-only validation | A client config supplied in a request is code, as with kubeconfig `exec`; a validation endpoint must have no side effects[^CVE-2026-120091] |
| CVE-2026-63121 | Kubewarden `trusted-repos-policy` | CWE-178, case-sensitive registry host match | Normalise case before comparing hostnames[^CVE-2026-63121] |

**Checklist additions:** (1) after normalising an input, use only the normalised form; (2) put `--` before user data in argv; (3) lower-case hostnames before comparing; (4) for every file API, confine with `os.OpenRoot`; (5) treat any client-config struct from a CR as executable.

## Related pages

- [security](security.md)
- [security-code-patterns](security-code-patterns.md)
- [webhooks](webhooks.md)
- [admission](admission.md)
- [dashboard](dashboard.md)

[^pkg-features-kube_features.go]: [pkg/features/kube_features.go](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go#L1337)
[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go]: [validateKubeConfigPath](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L1318)
[^CVE-2026-80352]: [CVE-2026-80352](https://nvd.nist.gov/vuln/detail/CVE-2026-80352)
[^CVE-2026-77180]: [CVE-2026-77180](https://nvd.nist.gov/vuln/detail/CVE-2026-77180)
[^CVE-2026-52831]: [CVE-2026-52831](https://nvd.nist.gov/vuln/detail/CVE-2026-52831)
[^CVE-2026-79754]: [CVE-2026-79754](https://nvd.nist.gov/vuln/detail/CVE-2026-79754)
[^CVE-2026-53713]: [CVE-2026-53713](https://nvd.nist.gov/vuln/detail/CVE-2026-53713)
[^CVE-2026-100839]: [CVE-2026-100839](https://nvd.nist.gov/vuln/detail/CVE-2026-100839)
[^CVE-2026-84721]: [CVE-2026-84721](https://nvd.nist.gov/vuln/detail/CVE-2026-84721)
[^CVE-2026-92568]: [CVE-2026-92568](https://nvd.nist.gov/vuln/detail/CVE-2026-92568)
[^CVE-2026-86590]: [CVE-2026-86590](https://nvd.nist.gov/vuln/detail/CVE-2026-86590)
[^CVE-2026-45723]: [CVE-2026-45723](https://nvd.nist.gov/vuln/detail/CVE-2026-45723)
[^CVE-2026-86503]: [CVE-2026-86503](https://nvd.nist.gov/vuln/detail/CVE-2026-86503)
[^CVE-2026-47680]: [CVE-2026-47680](https://nvd.nist.gov/vuln/detail/CVE-2026-47680)
[^CVE-2026-93537]: [CVE-2026-93537](https://nvd.nist.gov/vuln/detail/CVE-2026-93537)
[^CVE-2026-19444]: [CVE-2026-19444](https://nvd.nist.gov/vuln/detail/CVE-2026-19444)
[^CVE-2026-100838]: [CVE-2026-100838](https://nvd.nist.gov/vuln/detail/CVE-2026-100838)
[^CVE-2026-59341]: [CVE-2026-59341](https://nvd.nist.gov/vuln/detail/CVE-2026-59341)
[^CVE-2026-55797]: [CVE-2026-55797](https://nvd.nist.gov/vuln/detail/CVE-2026-55797)
[^CVE-2026-18529]: [CVE-2026-18529](https://nvd.nist.gov/vuln/detail/CVE-2026-18529)
[^CVE-2026-108546]: [CVE-2026-108546](https://nvd.nist.gov/vuln/detail/CVE-2026-108546)
[^CVE-2026-86671]: [CVE-2026-86671](https://nvd.nist.gov/vuln/detail/CVE-2026-86671)
[^CVE-2026-7767]: [CVE-2026-7767](https://nvd.nist.gov/vuln/detail/CVE-2026-7767)
[^CVE-2026-55252]: [CVE-2026-55252](https://nvd.nist.gov/vuln/detail/CVE-2026-55252)
[^CVE-2026-105985]: [CVE-2026-105985](https://nvd.nist.gov/vuln/detail/CVE-2026-105985)
[^CVE-2026-108570]: [CVE-2026-108570](https://nvd.nist.gov/vuln/detail/CVE-2026-108570)
[^CVE-2026-113708]: [CVE-2026-113708](https://nvd.nist.gov/vuln/detail/CVE-2026-113708)
[^CVE-2026-113788]: [CVE-2026-113788](https://nvd.nist.gov/vuln/detail/CVE-2026-113788)
[^CVE-2025-30050]: [CVE-2025-30050](https://nvd.nist.gov/vuln/detail/CVE-2025-30050)
[^CVE-2026-113672]: [CVE-2026-113672](https://nvd.nist.gov/vuln/detail/CVE-2026-113672)
[^CVE-2026-113709]: [CVE-2026-113709](https://nvd.nist.gov/vuln/detail/CVE-2026-113709)
[^CVE-2026-92982]: [CVE-2026-92982](https://nvd.nist.gov/vuln/detail/CVE-2026-92982)
[^CVE-2026-47218]: [CVE-2026-47218](https://nvd.nist.gov/vuln/detail/CVE-2026-47218)
[^CVE-2026-77934]: [CVE-2026-77934](https://nvd.nist.gov/vuln/detail/CVE-2026-77934)
[^CVE-2026-122310]: [CVE-2026-122310](https://nvd.nist.gov/vuln/detail/CVE-2026-122310)
[^CVE-2026-121374]: [CVE-2026-121374](https://nvd.nist.gov/vuln/detail/CVE-2026-121374)
[^CVE-2026-123810]: [CVE-2026-123810](https://nvd.nist.gov/vuln/detail/CVE-2026-123810)
[^CVE-2026-62284]: [CVE-2026-62284](https://nvd.nist.gov/vuln/detail/CVE-2026-62284)
[^CVE-2026-97373]: [CVE-2026-97373](https://nvd.nist.gov/vuln/detail/CVE-2026-97373)
[^CVE-2026-120307]: [CVE-2026-120307](https://nvd.nist.gov/vuln/detail/CVE-2026-120307)
[^CVE-2026-120091]: [CVE-2026-120091](https://nvd.nist.gov/vuln/detail/CVE-2026-120091)
[^CVE-2026-63121]: [CVE-2026-63121](https://nvd.nist.gov/vuln/detail/CVE-2026-63121)
