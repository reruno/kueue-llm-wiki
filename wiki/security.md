---
type: Concept
title: Security in Kueue
description: "Landing page for code-security guidance applied to Kueue. Synthesizes 855 Kubernetes-ecosystem CVEs (`raw/cve/`) into the vulnerability classes and review patterns that matter for a Kueue contributor or reviewer."
tags: [code-security]
sources:
  - id: cve-corpus
    resource: CVE records of the Kubernetes ecosystem in raw/cve of the kueue-llm-wiki repository
    title: Kubernetes ecosystem CVE corpus
  - id: CVE-2026-101919
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-101919
  - id: CVE-2026-103413
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-103413
  - id: CVE-2026-103546
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-103546
  - id: CVE-2026-105216
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-105216
  - id: CVE-2026-105223
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-105223
  - id: CVE-2026-105985
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-105985
  - id: CVE-2026-106487
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-106487
  - id: CVE-2026-106561
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-106561
  - id: CVE-2026-106563
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-106563
  - id: CVE-2026-107446
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-107446
  - id: CVE-2026-108546
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-108546
  - id: CVE-2026-108570
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-108570
  - id: CVE-2026-109358
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-109358
  - id: CVE-2026-18517
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-18517
  - id: CVE-2026-18529
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-18529
  - id: CVE-2026-18533
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-18533
  - id: CVE-2026-18537
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-18537
  - id: CVE-2026-26287
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-26287
  - id: CVE-2026-55252
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-55252
  - id: CVE-2026-55797
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-55797
  - id: CVE-2026-71895
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-71895
  - id: CVE-2026-7767
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-7767
  - id: CVE-2026-86671
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-86671
  - id: CVE-2026-92393
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-92393
  - id: CVE-2026-95837
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-95837
  - id: CVE-2026-95838
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-95838
  - id: pkg-controller-admissionchecks-multikueue-multikueuecluster.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/admissionchecks/multikueue/multikueuecluster.go
  - id: pkg-controller-jobframework-validation.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/validation.go
  - id: CVE-2026-103314
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-103314
  - id: CVE-2026-105311
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-105311
  - id: CVE-2026-105312
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-105312
  - id: CVE-2026-110248
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-110248
  - id: CVE-2026-112778
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-112778
  - id: CVE-2026-113672
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-113672
  - id: CVE-2026-113708
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-113708
  - id: CVE-2026-113709
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-113709
  - id: CVE-2026-113727
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-113727
  - id: CVE-2026-47218
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-47218
  - id: CVE-2026-53999
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-53999
  - id: CVE-2026-65162
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-65162
  - id: CVE-2026-65172
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-65172
  - id: CVE-2026-77459
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-77459
  - id: CVE-2026-77524
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-77524
  - id: CVE-2026-77564
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-77564
  - id: CVE-2026-77934
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-77934
  - id: CVE-2026-87354
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-87354
  - id: CVE-2026-92982
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-92982
  - id: CVE-2026-94197
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-94197
  - id: go.mod
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/go.mod
  - id: pr-17088
    resource: https://github.com/kubernetes-sigs/kueue/pull/17088
  - id: pr-17143
    resource: https://github.com/kubernetes-sigs/kueue/pull/17143
  - id: pr-17246
    resource: https://github.com/kubernetes-sigs/kueue/pull/17246
  - id: pr-17249
    resource: https://github.com/kubernetes-sigs/kueue/pull/17249
  - id: pr-16035
    resource: https://github.com/kubernetes-sigs/kueue/pull/16035
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: CVE-2025-30050
    resource: https://nvd.nist.gov/vuln/detail/CVE-2025-30050
  - id: CVE-2026-102649
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-102649
  - id: CVE-2026-113788
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-113788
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
  - id: pr-14142
    resource: https://github.com/kubernetes-sigs/kueue/pull/14142
  - id: pr-17207
    resource: https://github.com/kubernetes-sigs/kueue/pull/17207
  - id: pr-17736
    resource: https://github.com/kubernetes-sigs/kueue/pull/17736
  - id: pr-17729
    resource: https://github.com/kubernetes-sigs/kueue/pull/17729
  - id: issue-17728
    resource: https://github.com/kubernetes-sigs/kueue/issues/17728
  - id: cmd-kueueviz-backend-handlers-websocket_handler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/cmd/kueueviz/backend/handlers/websocket_handler.go
  - id: config-components-networkpolicy
    resource: https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/config/components/networkpolicy
  - id: CVE-2026-102339
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-102339
  - id: CVE-2026-102340
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-102340
  - id: CVE-2026-103002
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-103002
  - id: CVE-2026-103506
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-103506
  - id: CVE-2026-109797
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-109797
  - id: CVE-2026-116472
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-116472
  - id: CVE-2026-118760
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-118760
  - id: CVE-2026-119115
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-119115
  - id: CVE-2026-119572
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-119572
  - id: CVE-2026-119573
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-119573
  - id: CVE-2026-120091
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-120091
  - id: CVE-2026-120306
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-120306
  - id: CVE-2026-120307
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-120307
  - id: CVE-2026-121374
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-121374
  - id: CVE-2026-122310
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-122310
  - id: CVE-2026-122986
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-122986
  - id: CVE-2026-123047
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-123047
  - id: CVE-2026-123059
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-123059
  - id: CVE-2026-123810
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-123810
  - id: CVE-2026-126643
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-126643
  - id: CVE-2026-126802
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-126802
  - id: CVE-2026-127073
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-127073
  - id: CVE-2026-127077
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-127077
  - id: CVE-2026-127080
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-127080
  - id: CVE-2026-59185
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-59185
  - id: CVE-2026-62284
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-62284
  - id: CVE-2026-63121
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-63121
  - id: CVE-2026-88982
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-88982
  - id: CVE-2026-88984
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-88984
  - id: CVE-2026-91163
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-91163
  - id: CVE-2026-91168
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-91168
  - id: CVE-2026-97373
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-97373
  - id: CVE-2026-100975
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-100975
  - id: CVE-2026-100976
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-100976
  - id: CVE-2026-102884
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-102884
  - id: CVE-2026-112788
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-112788
  - id: CVE-2026-129235
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-129235
  - id: CVE-2026-129236
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-129236
  - id: CVE-2026-130007
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-130007
  - id: CVE-2026-130622
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-130622
  - id: CVE-2026-130623
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-130623
  - id: CVE-2026-132239
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-132239
  - id: CVE-2026-132896
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-132896
  - id: CVE-2026-132947
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-132947
  - id: CVE-2026-133173
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-133173
  - id: CVE-2026-134360
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-134360
  - id: CVE-2026-18491
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-18491
  - id: CVE-2026-61581
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-61581
  - id: CVE-2026-68903
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-68903
  - id: CVE-2026-95839
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-95839
  - id: CVE-2026-96298
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-96298
  - id: CVE-2026-97187
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-97187
  - id: CVE-2026-136451
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-136451
  - id: CVE-2026-102735
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-102735
  - id: CVE-2026-135150
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-135150
  - id: CVE-2026-137480
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-137480
  - id: CVE-2026-137566
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-137566
  - id: CVE-2026-137573
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-137573
  - id: CVE-2026-64845
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-64845
  - id: CVE-2026-53713
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-53713
  - id: CVE-2026-85594
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-85594
  - id: CVE-2026-55225
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-55225
  - id: go.mod-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/go.mod#L37
  - id: pr-21108
    resource: https://github.com/kubernetes-sigs/kueue/pull/21108
  - id: pkg-controller-jobframework-reconciler.go-ancestor-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobframework/reconciler.go#L1193-L1220
  - id: cmd-kueueviz-backend-handlers-websocket_handler.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/cmd/kueueviz/backend/handlers/websocket_handler.go#L115-L145
  - id: CVE-2026-124275
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-124275
  - id: CVE-2026-126533
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-126533
  - id: CVE-2026-147155
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-147155
  - id: CVE-2026-137447
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-137447
  - id: CVE-2026-133570
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-133570
  - id: CVE-2026-127317
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-127317
  - id: CVE-2026-77624
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-77624
  - id: CVE-2026-71860
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-71860
  - id: CVE-2026-133354
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-133354
  - id: CVE-2026-4740
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-4740
  - id: CVE-2026-150026
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-150026
  - id: CVE-2026-147639
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-147639
  - id: CVE-2026-149665
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-149665
  - id: config-components-rbac-role.yaml-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/config/components/rbac/role.yaml
  - id: config-components-networkpolicy-manager-ingress.yaml-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/config/components/networkpolicy/manager-ingress.yaml
  - id: pkg-config-config.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/config/config.go#L79-L84
  - id: pkg-features-kube_features.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/features/kube_features.go#L1580-L1583
  - id: pkg-controller-admissionchecks-multikueue-multikueuecluster.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L1150-L1297
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T13:44:20Z" }
x-code-commit: "a3b839e52762f045b814769e0ea8cf9434a12a34"
---

# Security in Kueue

## Why this section exists

Kueue is a privileged in-cluster controller. Its ClusterRole gives full write access (`update`, `patch`, `delete`) to the integrated job kinds and to Pods, not only to `.spec.suspend`. RBAC cannot limit a write to one field. The ClusterRole also gives write access to Workloads and to the status of the other Kueue objects[^config-components-rbac-role.yaml-a3b8]. Its [webhooks](webhooks.md) sit in the admission path. A bug in Kueue can:

- Crash-loop the cluster's batch-scheduling surface ([DoS](security-denial-of-service.md))
- Leak the contents of jobs across tenants ([info disclosure](security-information-disclosure.md))
- Let a low-privileged tenant escape their [ClusterQueue](cluster-queue.md) or [cohort](cohort.md) quota ([authn/authz](security-authn-authz.md))
- Be exploited by a malicious workload spec that the [admission flow](admission.md) doesn't validate ([injection](security-injection-and-input-validation.md))

The CVE corpus in `raw/cve/` is not a list of *Kueue* CVEs — Kueue has not had a published CVE as of 2026-12-01 (none of the 882 entries is a Kueue advisory). The corpus is a curated set of vulnerabilities from the broader Kubernetes ecosystem that teach the *patterns* a reviewer should flag in Kueue code. Every CVE file shares the same structure and ends with a `Security Code Patterns` checklist scoped by `Category`.

## Threat model for Kueue

Three classes of attacker matter:

1. **Authenticated low-privileged tenant** — can submit a [workload](workload.md) and read their own namespace. Largest realistic attack surface because every Kueue user holds this role. Most CVEs in this corpus map here (CWE-863, CWE-20, CWE-400, CWE-770).
2. **Compromised neighbouring controller** — another in-cluster controller (Argo Workflows, Flux, RayOperator, etc.) is malicious or buggy and writes adversarial input into resources Kueue watches. The CVE-2022-39272-class issues (Flux crash on bad `.spec.interval`) live here.
3. **Cluster admin with stolen credentials** — out of scope for Kueue-level mitigation; relevant only via [supply chain](security-supply-chain.md) (image pinning, signing).

External attackers without cluster credentials are *not* a direct Kueue threat: Kueue does not expose a public network endpoint. Kueue does not limit the webhook port to the API server. Without a NetworkPolicy, each Pod in the cluster can reach it. The opt-in manager NetworkPolicy allows ports 9443 (webhooks), 8082 (visibility API), 8443 (metrics) and 8081 (probes) from any peer. It limits the ports, not the peers[^config-components-networkpolicy-manager-ingress.yaml-a3b8].

## CVE corpus shape

| Category | Count | Primary CWEs |
| --- | --- | --- |
| Code Execution | 236 | CWE-94, CWE-78, CWE-502 |
| Information Disclosure | 163 | CWE-200, CWE-532, CWE-522, CWE-552 |
| Denial of Service | 101 | CWE-400, CWE-770, CWE-476 |
| Other | 79 | mixed |
| Privilege Escalation | 75 | CWE-269, CWE-266, CWE-276 |
| Authentication Bypass | 44 | CWE-287, CWE-306, CWE-352 |
| Unauthorized Write Access | 41 | CWE-863, CWE-285 |
| Injection | 28 | CWE-74, CWE-77, CWE-89, CWE-918 |
| RBAC Misconfiguration | 15 | CWE-284, CWE-862, CWE-863 |
| Path Traversal | 13 | CWE-22, CWE-61, CWE-363 |
| Supply Chain | 8 | CWE-295, CWE-494 |

Recomputed 2026-11-24 for severity (see the 2026-11-24 wave below for category counts of the 32 newest entries); category counts here were last computed 2026-10-28 on 803 files. The 2026-10-28 data-collection added 8 files: 2 Authentication Bypass, 2 Privilege Escalation, and one each of Information Disclosure, Injection, Other and Unauthorized Write Access. By severity they are 2 Critical, 3 High, 1 Medium and 2 Unknown. The previous recount (2026-09-29) covered 749 files, 67 of them added by the 2026-09-29 data-collection. The 2026-10 data-collection added 26 more (775 total): 11 Code Execution, 9 Information Disclosure, 2 Other, and one each of Authentication Bypass, Privilege Escalation, Supply Chain and Unauthorized Write Access; 14 High, 7 Medium, 1 Low, 4 Unknown. The 2026-10-21 data-collection added 20 (795 total): 7 Code Execution, 5 Information Disclosure, 2 Other, 2 Privilege Escalation, and one each of Authentication Bypass, Denial of Service, Path Traversal and Unauthorized Write Access; 7 Critical, 8 High, 2 Medium, 1 Low, 2 Unknown. Publication years skew recent (counts as of 2026-09-29): 320 entries published in 2026, 103 in 2025, and 326 across 2018–2024. The `Category` label is assigned by the data collector and is often wrong for the real bug class (for example Traefik authz bypasses and Envoy Gateway DoS bugs are tagged `Code Execution`); read the CWE and description, not the category.

Severity skews High (331) and Medium (323); Critical (124); Low (32); plus 69 Unknown and 3 None (882 files after CVE-2026-102735 added one High; the 881-file count, recounted 2026-12-01 after five more entries: 3 High, 1 Medium, 1 Unknown; the 876-file count was High 327, Medium 322, Unknown 68; the 875-file count was Medium 321, recounted 2026-11-24 after the second batch; the 855-file count was High 318, Medium 314, Critical 124, Low 32, Unknown 64, None 3; the 803-file count was Medium 298, High 297, Critical 119, Low 30, Unknown 56, None 3, recounted 2026-10-28; the 795-file count was Medium 297, High 293, Critical 117, Low 30, Unknown 55, None 3. The same collection rescored the earlier Traefik entry CVE-2026-112778 from Unknown to High 8.8, which is why High rose by 4 and Unknown by only 1; the 749-file baseline before the two October waves was Medium 288, High 271, Critical 110, Low 28, Unknown 49, None 3). Kueue's direct exposure is concentrated in **DoS**, **info disclosure**, and **unauthorized write access** — categories where the controller-pattern code patterns map almost one-for-one onto Kueue's reconciler, scheduler, and webhook code.

## Where each topic lives

- [security-code-patterns](security-code-patterns.md) — master checklist of patterns to flag in code review, grouped by category and CWE.
- [security-denial-of-service](security-denial-of-service.md) — DoS patterns: unbounded loops, missing timeouts, large allocations from untrusted input. Highest direct relevance to [scheduler-internals](scheduler-internals.md), [webhooks](webhooks.md), and [admission](admission.md).
- [security-authn-authz](security-authn-authz.md) — Authentication bypass, RBAC misconfiguration, privilege escalation. Relevant to Kueue's controller ServiceAccount, webhook handlers, and [multikueue](multikueue.md) cross-cluster credentials.
- [security-information-disclosure](security-information-disclosure.md) — Secret leakage in logs, error responses, annotations, cross-tenant visibility. Relevant to [metrics](metrics.md), [visibility-api](visibility-api.md), and structured logging.
- [security-injection-and-input-validation](security-injection-and-input-validation.md) — Injection, path traversal, code execution via untrusted strings. Relevant to anywhere Kueue formats user-supplied labels/annotations into commands, URLs, or payloads.
- [security-supply-chain](security-supply-chain.md) — Image pinning, signature verification, dependency-bump discipline.
- [security-best-practices](security-best-practices.md) — Actionable Kueue-specific checklist a reviewer can paste into a PR.

## How this complements [code-quality](code-quality.md)

[code-quality](code-quality.md) captures *what reviewers consistently block on* in `kubernetes-sigs/kueue` PRs: upgrade safety, integration tests, naming, API versioning, scope. Security review is a separate axis that the active reviewers do not always call out explicitly — partly because Kueue has had no public CVE, partly because the project has no dedicated security reviewer in `OWNERS`. The pages here are a complement, not a replacement, and should be applied alongside the [code-quality bar](code-quality.md) during review.

## The first confirmed instance in Kueue's own code

Kueue still has no published CVE, but the 2026-08 pod-group fix ([PR #13960](https://github.com/kubernetes-sigs/kueue/pull/13960)) is a genuine, tenant-reachable **quota bypass** and is the best in-repo example of the classes on these pages. Summary:

- A Pod carrying `kueue.x-k8s.io/pod-group-name: <victim-workload-name>` — a **client-supplied string used as a cross-object primary key** — caused Kueue to mark an unrelated Workload `Finished` with reason `OwnerNotFound` and strip its `resource-in-use` finalizer.
- The victim's quota was released from the cache while its Pods kept running, and the victim's own Job reconciler then dropped the Job finalizer, so the Job ran completely untracked.
- **No privileges beyond creating one Pod** in a namespace where the plain-Pod integration is active, with no queue name, no quota reservation and no admission. Creating and deleting a single throwaway Pod was enough.

Full mechanism, reachability analysis and the two-condition fix predicate: [pod-group: PodGroup Workload adoption is guarded by `is-group-workload`](pod-group.md#podgroup-workload-adoption-is-guarded-by-is-group-workload).

Reviewer takeaway, generalised: **any lookup keyed only on a name the tenant controls needs a second, Kueue-stamped condition** (an ownership marker, an owner-reference shape, or a UID). Three more instances of the same shape landed in this window:

- `kueuectl delete workload` deleted an owner **by name**, destroying a same-named replacement object; now uses a **UID delete precondition** ([PR #14831](https://github.com/kubernetes-sigs/kueue/pull/14831)).
- Admission fair-sharing compared LocalQueues by `spec.queueName` alone, so `team-a/default` and `team-b/default` were the same queue; now namespace-qualified ([PR #14547](https://github.com/kubernetes-sigs/kueue/pull/14547)).
- The scheduling-equivalence hash consumed the client-settable `kueue.x-k8s.io/role-hash` annotation via the PodSet name ([PR #14784](https://github.com/kubernetes-sigs/kueue/pull/14784), [issue #14802](https://github.com/kubernetes-sigs/kueue/issues/14802)).
- **A second pod-group quota bypass**: a forged `kueue.x-k8s.io/role-hash` let an oversized Pod run under a cheaper role's PodSet. It is fixed at **ungate time**, not in the webhook: before a pod-group Pod is ungated Kueue checks that it fits the PodSet its role maps to, and an oversized Pod stays gated with a `PodExceedsRoleRequests` event (#13382, gate `PodIntegrationVerifyRoleRequests`, Beta/on on main; shipped in **v0.20.2 / v0.19.9** as **Alpha/off** via backports pr-17123/pr-17124, so on those releases you must enable the gate to get the check)[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]. See [integration-plain-pod](integration-plain-pod.md).

## 2026-09 wave: what the 67 new CVEs add

The 2026-09-29 batch is dominated by **Kubernetes operators and gateways that act on tenant-authored CRs with cluster-wide credentials** (Envoy Gateway, Traefik, Capsule, Strimzi, ECK, Instana Agent operator, Nuclio, Fleet, OpenTelemetry Operator, Camel K, Contrast). None is a Kueue CVE and none affects Kueue directly[^CVE-2026-53713][^CVE-2026-85594][^CVE-2026-55225]. Five generalisable rules came out of it, each recorded on the category page named:

1. **Cluster-scoped objects keyed by bare CR name** (CVE-2026-19274, CVE-2026-85596): the tenant can collide with, overwrite or delete another tenant's object. Extends the "tenant-controlled identifier" rule below. See [security-authn-authz](security-authn-authz.md).
2. **A CR field that makes the operator mint RBAC or copy Secrets in a namespace the author does not own** (CVE-2026-55225, CVE-2026-19283, CVE-2026-78609, CVE-2026-61549, CVE-2026-79767). See [security-authn-authz](security-authn-authz.md).
3. **Guard applied on one branch but not its sibling** (CVE-2026-53718, CVE-2026-53714, CVE-2026-93991, CVE-2026-61794/61795, CVE-2026-55636). See [security-code-patterns](security-code-patterns.md).
4. **Decompression, tar-header and unbounded-`io.ReadAll` size bugs on tenant-supplied URLs** (CVE-2026-53716/53717, CVE-2026-50125, CVE-2026-54247, CVE-2026-53493). See [security-denial-of-service](security-denial-of-service.md).
5. **Tenant-controlled URL or file path read with the controller's own credentials** (CVE-2026-47701, CVE-2026-84721, CVE-2026-92568, CVE-2026-86590, CVE-2026-93537). See [security-injection-and-input-validation](security-injection-and-input-validation.md) and [security-information-disclosure](security-information-disclosure.md).

Kueue's exposure is still the same: it dials only MultiKueue worker endpoints, reads no tenant URLs or files, and the manager has no HTTP endpoint besides metrics, webhooks, the visibility API, the health probes and the optional pprof listener[^pkg-config-config.go-a3b8][^config-components-networkpolicy-manager-ingress.yaml-a3b8]. The separately deployed [KueueViz](dashboard.md) backend is the other user-facing HTTP surface. The most relevant analogues are [multikueue](multikueue.md) kubeconfigs, `prebuilt-workload-name`/`pod-group-name` lookups, and the webhook validators.

## 2026-10 wave: what the 26 new CVEs add

> **Direct impact on Kueue: none.** No entry in this batch is a Kueue advisory, and none affects a module Kueue ships. The three containerd entries (CVE-2026-95837, CVE-2026-95838, CVE-2026-107446 for the overlaybd snapshotter) are node-runtime bugs; containerd does not appear in any `go.mod`/`go.sum` under `raw/kueue/` (main module, `cmd/kueueviz/backend`, `hack/tools`, `site`). The two Go TLS entries are in `go-micro` (CVE-2026-105216) and the PHP `maclof/kubernetes-client` (CVE-2026-105223), neither of which Kueue imports. Nothing touches controller-runtime, client-go, the Go standard library, `x/net`, `x/crypto` or gRPC[^CVE-2026-95837][^CVE-2026-95838][^CVE-2026-107446][^CVE-2026-105216][^CVE-2026-105223].

The batch is again dominated by operators and portals that act on tenant input with their own credentials. Seven rules come out of it, each recorded on the page named:

1. **Validation enforced on CREATE but skipped on UPDATE** (Apache YuniKorn CVE-2026-92393): a tenant changed the queue-routing ID and user annotation on UPDATE to land in a queue they were not allowed to use. Kueue had the same shape in Ray and Spark jobs, closed by #13293 behind `ValidateRayAndSparkJobUpdates`. On main, this gate is GA and locked to on (since 0.21)[^pkg-features-kube_features.go-a3b8]. See [security-authn-authz](security-authn-authz.md).
2. **A kubeconfig copied from a tenant Secret into a privileged context runs its exec plugin** (HyperShift CVE-2026-101919). Kueue's [multikueue](multikueue.md) already rejects exec plugins, auth providers, token and CA *file* paths, basic auth and `insecure-skip-tls-verify` in `validateKubeconfig`/`validateRestConfig`. Exception: a MultiKueueCluster that uses a `clusterProfileRef` can use an exec plugin, because ClusterProfile access plugins need it[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-a3b8]. See [security-authn-authz](security-authn-authz.md).
3. **Falling back to the controller's own identity when the configured auth mode is unsupported** (Backstage CVE-2026-106487). See [security-authn-authz](security-authn-authz.md).
4. **A security flag cleared by a later initialisation step** (External Secrets Operator CVE-2026-26287). See [security-code-patterns](security-code-patterns.md).
5. **Credential-bearing clients that follow redirects or accept any URL scheme** (GitLab CVE-2026-7767, Eclipse Che CVE-2026-86671). See [security-injection-and-input-validation](security-injection-and-input-validation.md).
6. **Masking and filtering applied in one endpoint but not in a deprecated or sibling one** (Backstage CVE-2026-106561, CVE-2026-106563), and kubeconfigs readable by non-admins (DolphinScheduler CVE-2026-71895). See [security-information-disclosure](security-information-disclosure.md).
7. **TLS verification off by default, or off when no CA is given** (CVE-2026-105216, CVE-2026-105223), and world-writable files written by a privileged installer (Contrast CVE-2026-109358). See [security-supply-chain](security-supply-chain.md).

Eight entries are outside Kueue's surface and are recorded only as reinforcing examples: Craft CMS (CVE-2026-105985) and Furion (CVE-2026-108570) template injection, Spotweb (CVE-2026-108546) shell injection, OpenRun open redirect (CVE-2026-55252), the IBM Maximo NetworkPolicy egress gap (CVE-2026-18517; Kueue shipped no NetworkPolicy then, and since pr-14142 ships **opt-in, ingress-only** policies, see below), and the containerd runtime bugs above.

## 2026-10-21 wave: what the 20 new CVEs add

> **Direct impact on Kueue: none.** No entry is a Kueue advisory, and none affects a module Kueue ships. The products are Argo CD (4 entries: CVE-2026-77459, CVE-2026-113672, CVE-2026-113708, CVE-2026-113709), KEDA, Traefik, F5 NGINX Ingress Controller, Radius, OpenChoreo, Talos, runwasi, Red Hat ACS, StreamsHub Console, Ansible Operator Plugins, NVIDIA AIStore (2), Amazon SageMaker Python SDK, Coze Studio and Oracle TimesTen. None of them appears in `raw/kueue/go.mod` (checked for argo, keda, traefik, nginx, radius, talos, wasm, strimzi, ansible, helm). Kueue's Argo Workflows integration does not import Argo CD code[^go.mod].

The batch is again about operators acting on tenant input with their own credentials. New rules, each on the page named:

1. **Authorize the stored object, not the submitted one** (OpenChoreo CVE-2026-113727). See [security-authn-authz](security-authn-authz.md).
2. **Never present the controller's token to a tenant-chosen endpoint** (KEDA CVE-2026-77524), and **namespace-confine every reference a CR or annotation can make** (StreamsHub CVE-2026-105311/105312, Traefik CVE-2026-112778). See [security-authn-authz](security-authn-authz.md).
3. **A tenant-writable status annotation must not select a deletion target** (Radius CVE-2026-53999). See [security-authn-authz](security-authn-authz.md) and [security-denial-of-service](security-denial-of-service.md).
4. **Option injection survives argv-slice exec** (Argo CD CVE-2026-113708, missing `--`). See [security-injection-and-input-validation](security-injection-and-input-validation.md).
5. **Search paths, config homes and plugin directories must not come from tenant content** (Argo CD CVE-2026-113672, CVE-2026-113709). See [security-injection-and-input-validation](security-injection-and-input-validation.md) and [security-supply-chain](security-supply-chain.md).
6. **Error text and support bundles leak credentials** (SageMaker CVE-2026-110248, Talos CVE-2026-77564). See [security-information-disclosure](security-information-disclosure.md).
7. **Bytes from untrusted input must not take the trusted-cache path** (runwasi CVE-2026-47218). See [security-supply-chain](security-supply-chain.md).

Kueue's own fixes in the same window teach more than the corpus does: four KueueViz authorization bugs (fail-open auth mode, delimiter-joined SAR cache keys, unauthorized secondary fields in `/ws/cohorts`, live updates without `watch` in `/ws/namespaces`) and the new opt-in, loopback-only `metrics.accessControlMode: None` (Alpha, main). See [security-authn-authz: KueueViz fixes in this window: in-repo examples](security-authn-authz.md#kueueviz-fixes-in-this-window-in-repo-examples) and [security-code-patterns](security-code-patterns.md).

## 2026-10-28 wave: what the 8 new CVEs add

> **Direct impact on Kueue: none.** No entry is a Kueue advisory. The products are Traefik's Kubernetes Ingress-NGINX provider (3 entries), Burrito (a Terraform operator), OpenBao, Lagoon, Azure Kubernetes Configuration Service and CGM CLININET. None of them appears in `raw/kueue/go.mod`, `cmd/kueueviz/backend/go.mod` or `hack/tools/go.mod` (checked for traefik, openbao, vault, burrito, `go-playground/webhooks` and lagoon; the only Azure module is the unrelated `Azure/go-ansiterm`)[^go.mod].

The new rules and reinforcements, each recorded on the page named:

1. **An empty or optional secret must not turn verification off** (Burrito CVE-2026-102649, Critical 9.9). With `webhookSecret` unset, the webhook library skipped signature checks, so anyone who could reach the endpoint could forge events. Forged fields were also never cross-checked against the object they named: the payload's branch was not compared with the real pull request. Kueue's in-repo analogue is the fail-closed `KUEUEVIZ_AUTH_MODE` validation (pr-17143). See [security-authn-authz](security-authn-authz.md).
2. **Keys derived by lossy normalization collide like delimiter-joined keys** (Traefik CVE-2026-114638). Two `auth-tls-secret` names that were equal after dot-to-dash normalization merged their client CAs. This is the same class as the KueueViz SubjectAccessReview cache-key collision (pr-17249). See [security-code-patterns](security-code-patterns.md).
3. **A generated sibling path that skips the access-control annotations** (Traefik CVE-2026-114636: the HTTP router built for ssl-passthrough Ingresses ignored `auth-*` and `whitelist-source-range`), and **client-supplied identity headers trusted on a plaintext path** (CVE-2026-114640: `Ssl-Client-Verify: SUCCESS`). Both reinforce existing rules. KueueViz's matching surface is the secondary-informer gap closed by pr-17207, and Gin's `SetTrustedProxies(nil)` in `SetupGinEngine`, which keeps forwarded headers untrusted. See [security-authn-authz](security-authn-authz.md).
4. **Renewing a session without re-checking the credential it came from** (OpenBao CVE-2026-115356). KueueViz long-lived WebSockets re-run a live TokenReview every 30 s (`tokenRevalidationInterval`). On an invalid token **or an error** they close with `ClosePolicyViolation`. See [security-authn-authz: Long-lived sessions must re-check the original credential](security-authn-authz.md#long-lived-sessions-must-re-check-the-original-credential).
5. Outside Kueue's surface, recorded only as reinforcing examples: a module name imported from a query parameter (CVE-2025-30050), shell argument injection in Lagoon's `ssh` service (CVE-2026-113788; see the option-injection rule in [security-injection-and-input-validation](security-injection-and-input-validation.md)) and a missing-authentication cloud endpoint (CVE-2026-83938).

**Kueue's own changes in this window teach more than the corpus**:

- **Opt-in ingress NetworkPolicies** for the controller-manager and KueueViz (pr-14142, main). They are off by default because NetworkPolicies are additive, and turning them on by default would widen a stricter policy a user already has. See [security-authn-authz: Opt-in NetworkPolicies (pr-14142)](security-authn-authz.md#opt-in-networkpolicies-pr-14142).
- **KueueViz secondary informers gated on cluster-wide `watch`** (pr-17207). See [dashboard: Secondary informers need cluster-wide `watch` (pr-17207)](dashboard.md#secondary-informers-need-cluster-wide-watch-pr-17207).
- **The Dependabot sync workflow moved from `pull_request_target` to `pull_request`** (pr-17736). See [security-supply-chain](security-supply-chain.md).

## 2026-11-24 wave: what the 32 new CVEs add

> **Direct impact on Kueue: none.** No entry is a Kueue advisory, and none of the affected products is a Kueue dependency. The corpus is now 855 files (803 plus the 2026-11-24 data-collection, which also added files outside this analysis). Of the 32 entries analysed here: 5 Critical, 12 High, 8 Medium, 2 Low, 5 Unknown. By collector category: 7 Code Execution, 6 Information Disclosure, 5 Authentication Bypass, 4 Other, 3 Injection, 2 each of Denial of Service, Privilege Escalation and RBAC Misconfiguration, 1 Path Traversal. Corpus-wide severity (855 files, recounted 2026-11-24): Critical 124, High 318, Medium 314, Low 32, Unknown 64, None 3.

CVEs, grouped:

- **Telepresence** CVE-2026-102339, CVE-2026-102340 (session hijack, unauthenticated namespace claim); **GPUStack** CVE-2026-103002 (proxy without per-resource authz); **Grafana** CVE-2026-103506 (feature-toggled API missing authz); **SAP astonish** CVE-2026-109797; **Warpgate** CVE-2026-91163 (verbose errors), CVE-2026-91168 (correlator keyed by username); **identrail** CVE-2026-59185. See [security-authn-authz](security-authn-authz.md).
- **Kubeflow Pipelines** CVE-2026-88982 (cache key lacks namespace), CVE-2026-88984 (empty namespace skips authz), CVE-2026-118760 (artifact routes). See [security-code-patterns](security-code-patterns.md).
- **Traefik Ingress-NGINX provider** CVE-2026-119572, CVE-2026-119573; **aws-privateca-issuer** CVE-2026-119115; **ingress-nginx** CVE-2026-116472 (`mirror-target` reaches local config API); **Kubewarden** CVE-2026-63121 (case-sensitive registry match). 
- **BuildPiper** CVE-2026-127073, CVE-2026-127077, CVE-2026-127080 (cluster-admin via manifests, cross-project cluster, hostPath `/`); **Beta9** CVE-2026-120306, CVE-2026-120307 (build and file-API escapes, 9.9 each); **Kyverno** CVE-2026-122310 (`apiCall` path fragment bypass, 9.9); **Temporal** CVE-2026-120091 (command execution via request client config); **OSAC operator** CVE-2026-62284 (kubeconfig exec/SSRF). See [security-injection-and-input-validation](security-injection-and-input-validation.md) and [security-supply-chain](security-supply-chain.md).
- **Credentials in the wrong place**: BaSyx charts CVE-2026-123047, CVE-2026-123059; AAP Gateway Operator CVE-2026-126643; NextScan CVE-2026-126802 (hardcoded). See [security-information-disclosure](security-information-disclosure.md).
- **Other injection**: Checkmk CVE-2026-121374 (argument injection), Dynatrace MCP CVE-2026-123810 (DQL injection), draw.io CVE-2026-97373 (SSRF block-list gap). Azure Kubernetes Service CVE-2026-122986 has no technical detail.

Rules worth carrying into Kueue review (full checklist in [security-best-practices](security-best-practices.md)):

1. A namespace, cluster or ID taken from the request is re-authorised; the empty form fails closed.
2. Authorization caches key on UID and are evicted on close.
3. Validate the string that is executed, not a cleaned copy.
4. Any client or kubeconfig struct from a CR is executable configuration; [multikueue](multikueue.md) already validates `exec` and file paths. It also requires a `server` host that is an IP address or a DNS-1123 name, but it does not block internal or link-local addresses[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-a3b8].
5. Never copy Secret values into ConfigMaps, CRs or status.

## 2026-11-24 second batch: what 20 more CVEs add

> **Direct impact on Kueue: none.** None is a Kueue advisory or a Kueue dependency. Corpus 855 → 875. By severity: 9 High, 7 Medium, 4 Unknown (no Critical or Low); by collector category: 5 Code Execution, 5 Other, 4 Information Disclosure, 3 Denial of Service, 2 Supply Chain, 1 Injection. Categories are collector labels and often wrong (the NVIDIA OpenShell secret-in-environment CVE is tagged DoS; the Connaisseur and Kubeshark entries are tagged Supply Chain).

- **Cross-namespace credential use (the pattern closest to Kueue):** aws-privateca-issuer before 1.12.0, CVE-2026-130622 and CVE-2026-130623 (CWE-441/639/863): a user who can create a *namespace-scoped* issuer got certificates signed with another namespace's stored AWS credentials, or with the controller's own identity. GitLab agent workspaces CVE-2026-97187 (read Secrets of other namespaces) and CVE-2026-18491 (granular PAT scope escaped through Kubernetes API proxy). TeamCity CVE-2026-132239 (project viewers used stored Kubernetes credentials). Review rule: a namespaced object must never resolve a credential, Secret or identity outside its own namespace unless the cluster-scoped owner opted in; compare with [multikueue](multikueue.md): a MultiKueueCluster is cluster-scoped, and Kueue reads its kubeconfig Secret only from the Kueue configuration namespace[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-a3b8].
- **Unauthenticated management surfaces:** k8s-mcp-server CVE-2026-130007 (SSE listener on `0.0.0.0:8080`, session ID is only a correlation value), Apache Texera CVE-2026-112788 / CVE-2026-96298 (endpoints and websocket authorised only by a gateway that some deployments lack). See [security-authn-authz](security-authn-authz.md).
- **Tenant-scoped lookup without the tenant filter:** WatchAlert CVE-2026-133173 (`dataSourceGet` omits `tenant_id`, CWE-639). Same family as the Kubeflow Pipelines cache-key entries in the previous wave.
- **Caller-controlled path or URI:** LLMKube CVE-2026-68903 (`Model.spec.source` accepts absolute paths and `file://`), Heym CVE-2026-134360 (Playwright `file://` navigation reads the ServiceAccount token), Kubeshark CVE-2026-129235 (`download_file` destination unconfined). A CR field that names a file or URL is a read primitive in the operator's identity; allow-list schemes and roots. See [security-injection-and-input-validation](security-injection-and-input-validation.md).
- **Argument injection:** Kubeshark CVE-2026-129236 (`pod_regex` appended to `kubeshark tap` without `--`, so `--set` becomes a Helm override); TeamCity CVE-2026-132896 (code execution via Kubernetes Executor settings), CVE-2026-132947 (reflected XSS in namespace/deployment choosers).
- **Secrets in process environment / identity confusion:** NVIDIA OpenShell CVE-2026-100975 (shared SSH handshake secret in a plaintext env var) and CVE-2026-100976 (proxy attributes traffic by TCP source port). Datadog `datadog-apm-inject` CVE-2026-61581 (predictable host directory, CWE-379).
- **Validation that counts the wrong thing:** Connaisseur before 3.11.1 CVE-2026-102884 counts valid signature layers instead of distinct trust roots (CWE-697). containerd CVE-2026-95839: a malformed digest in an `io.containerd.manifest.subject` annotation panics unrecovered during image pull (CWE-248), the reminder to bound and recover parsing of externally supplied descriptors.

No new Kueue-specific rule beyond the 2026-11-24 list above; the Namespace/credential rule is the one to check when reviewing any new `secretRef`-style API field.

## 2026-12-01 addition: 1 CVE

> **Direct impact on Kueue: none.** CVE-2026-136451 (Keycloak Operator, Red Hat, Medium 6.8, CWE-200, CVSS:3.1/AV:N/AC:H/PR:L): deterministic hashes derived from Kubernetes Secrets were published in generated StatefulSet metadata and in `KeycloakOIDCClient` status, so a user with read access to those objects could brute-force a low-entropy credential without any RBAC on the Secret. The collector tags it `Code Execution` and the template pattern list is about `exec.Command`; neither fits, so read the description. Reviewer rule for Kueue: never copy a hash, checksum or digest of a Secret's content into object metadata, annotations or status that has broader read access than the Secret itself[^CVE-2026-136451]. Corpus 875 → 876; corpus-wide Medium 321 → 322 (other severity counts unchanged).

## 2026-12-01 wave: five more ecosystem CVEs

> **Direct impact on Kueue: none.** None is a Kueue advisory or dependency. Corpus 876 → 881. By severity: 3 High, 1 Medium, 1 Unknown (CVE-2026-135150 not yet scored); all collector categories are approximate.

- **Header trust at a proxy boundary (pattern relevant to webhooks and KueueViz ingress):** Eclipse Ditto 1.1.0–3.9.9, CVE-2026-135150 (CWE-290/436): the shipped nginx configs forward a client-supplied `x-ditto-pre-authenticated` header on locations without authentication, and nginx routes on the normalized URI while the gateway treats `%2f` differently, so a crafted path reaches the authenticated API with an impersonated subject (bypasses the fix for CVE-2026-120753). Traefik 3.7.15–3.7.18, CVE-2026-137480 (High 8.7, CWE-290): on a host shared by several Ingresses with `auth-tls-secret`, `Ssl-Client-*` headers are built per Ingress while the TLS handshake uses the first Ingress's settings, so `Ssl-Client-Verify: SUCCESS` can be forged. Review rule: strip identity headers at the edge and never let two components disagree about path normalization or which config applied[^CVE-2026-135150][^CVE-2026-137480].
- **Path traversal in artifact drivers:** Argo Workflows (3.0.0–3.7.18, 4.0.x before 4.0.12, 4.1.x before 4.1.4), CVE-2026-137566 (High 8.8, CWE-22): object keys containing `../` in the S3, GCS and Azure Blob drivers write arbitrary files in the executor pod, giving code execution. Relevant to [integration-argo-workflow](integration-argo-workflow.md) only as an upstream dependency of the workloads Kueue admits[^CVE-2026-137566].
- **Missing authorization on cross-project or cross-user paths:** KodeRover Zadig before 5.1.0, CVE-2026-137573 (Medium 4.3, CWE-862): handlers accept arbitrary `clusterID` and `namespace`, so authenticated users enumerate other projects' clusters. KubeSphere 4.0.0–4.1.3, CVE-2026-64845 (High 8.8, CWE-862): the CertificateSigningRequest controller auto-approves requests carrying a `kubesphere.io/username` label without checking the requester, so a user who can create CSRs for the `kubernetes.io/kube-apiserver-client` signer can pick any subject. Review rule: never authorize on a user-writable label or on caller-supplied identifiers without verifying them against the authenticated requester[^CVE-2026-137573][^CVE-2026-64845].

## 2026-12-01 addition: 1 more CVE (mcp-server-kubernetes)

> **Direct impact on Kueue: none.** CVE-2026-102735 (mcp-server-kubernetes before 4.0.8, High 7.5, CWE-346, CVSS:3.1/AV:N/AC:H/PR:N/UI:R; collector category "Unauthorized Write Access"): the SSE transport did not validate the `Host` header, so DNS rebinding from a malicious web page could reach a locally bound MCP server. The fix adds an allowed-hosts list (localhost aliases with and without port, bracketed IPv6). Reviewer rule for Kueue: an HTTP/WebSocket endpoint reachable on a local or in-cluster address (for example KueueViz or a metrics endpoint) should not rely on its bind address; validate `Host`/`Origin`[^CVE-2026-102735]. Corpus 881 → 882; corpus-wide High 330 → 331.

## 2026-12-14 wave: two client-go CVEs and eleven ecosystem CVEs

> **Direct impact on Kueue: none on main.** Two entries affect `k8s.io/client-go`, which Kueue imports. The affected client-go versions are 0.37.0 through 0.37.3, 0.36.0 through 0.36.7, and 0.35.11 and earlier. On main, `go.mod`, `cmd/kueueviz/backend/go.mod`, `hack/tools/go.mod` and `test/helm/go.mod` use client-go v0.37.4, after the bump in PR #21108 (2026-12-13). The test tool `cmd/experimental/webhook-conversion-repro` still uses v0.36.1, but it does not import the JSONPath package or the client-go metadata client[^go.mod-a3b8][^pr-21108][^CVE-2026-124275][^CVE-2026-126533].

- **JSONPath data race (CVE-2026-124275, High 8.0, CWE-362).** Concurrent Table reads of a custom resource whose CRD has an `additionalPrinterColumns[].jsonPath` with the `range` keyword race in the client-go JSONPath evaluator. The race can crash kube-apiserver, and on some builds it can give code execution. Other components that share one parsed JSONPath across goroutines can also be affected. In Kueue, `kueuectl` uses the JSONPath printer of `cli-runtime` for `-o jsonpath`, one process for each command. Review rule: do not share a parsed `jsonpath.JSONPath` between goroutines[^CVE-2026-124275].
- **Owner-reference name redirects the metadata client (CVE-2026-126533, High 8.8, CWE-918).** The kube-controller-manager garbage collector looked up the owner of a user-made object through the client-go metadata client. A crafted owner name redirected the request to a `pods/proxy`, `services/proxy` or `nodes/proxy` subresource, and the collector's token leaked. Setting an owner reference needs no permission beyond the create of the object. Kueue has the same input shape: the ancestor search of the job framework reads each known owner with `client.Get`, and it uses `metav1.PartialObjectMetadata` for an owner kind that Kueue does not manage. The key is the `ownerReferences[].name` of the job[^pkg-controller-jobframework-reconciler.go-ancestor-a3b8]. Kueue then checks that the owner UID matches. The controller-runtime client usually reads such objects from an informer cache; this page does not confirm whether a request path is built from the name. Review rule: treat each owner-reference name and each namespace from a user object as untrusted input to an API call[^CVE-2026-126533].
- **Secret content copied to objects with wider read access:** Keycloak Operator CVE-2026-147155 copies proxy credentials from a Secret into the environment of the StatefulSet. NGINX Gateway Fabric CVE-2026-137447 copies credentials of one namespace into the data-plane Pods of each Gateway. This is the same rule as CVE-2026-136451 above[^CVE-2026-147155][^CVE-2026-137447].
- **Configuration injection from a tenant object:** NGINX Gateway Fabric CVE-2026-133570 (High 8.8): an internal route name from a mirror backend reference goes into the shared NGINX configuration without path validation, also when the HTTPRoute is rejected. Portworx Spec Generator CVE-2026-127317: a crafted URL adds Kubernetes resources to a generated manifest. See [security-injection-and-input-validation](security-injection-and-input-validation.md)[^CVE-2026-133570][^CVE-2026-127317].
- **Privileged service identity does the write:** Kargo CVE-2026-77624 writes Roles and RoleBindings with the server credentials after a coarse kind check, so RBAC escalation prevention checks the server, not the requester. Kubeflow Model Registry CVE-2026-71860 authorizes one namespace parameter but acts on another, with the ServiceAccount of the BFF. OLMv0 CVE-2026-133354 (Critical 9.9) aggregates operator CR permissions into built-in roles. Open Cluster Management CVE-2026-4740 approves a forged client certificate renewal. See [security-authn-authz](security-authn-authz.md)[^CVE-2026-77624][^CVE-2026-71860][^CVE-2026-133354][^CVE-2026-4740].
- **Unbounded WebSocket read:** Teleport CVE-2026-150026 calls `ReadMessage()` on a gorilla/websocket connection without a read limit. The KueueViz backend sets `conn.SetReadLimit(8192)` before its read pump, so it does not have this problem[^CVE-2026-150026][^cmd-kueueviz-backend-handlers-websocket_handler.go-a3b8].
- **Other:** Traefik CVE-2026-147639 logs provider credentials at DEBUG level. Monoscope CVE-2026-149665 skips the project membership check on telemetry routes[^CVE-2026-147639][^CVE-2026-149665].

## Related pages

- [code-quality](code-quality.md)
- [architecture](architecture.md)
- [webhooks](webhooks.md)
- [scheduler-internals](scheduler-internals.md)
- [review-practices](review-practices.md)

[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^CVE-2026-53713]: [CVE-2026-53713](https://nvd.nist.gov/vuln/detail/CVE-2026-53713)
[^CVE-2026-85594]: [CVE-2026-85594](https://nvd.nist.gov/vuln/detail/CVE-2026-85594)
[^CVE-2026-55225]: [CVE-2026-55225](https://nvd.nist.gov/vuln/detail/CVE-2026-55225)
[^CVE-2026-95837]: [CVE-2026-95837](https://nvd.nist.gov/vuln/detail/CVE-2026-95837)
[^CVE-2026-95838]: [CVE-2026-95838](https://nvd.nist.gov/vuln/detail/CVE-2026-95838)
[^CVE-2026-107446]: [CVE-2026-107446](https://nvd.nist.gov/vuln/detail/CVE-2026-107446)
[^CVE-2026-105216]: [CVE-2026-105216](https://nvd.nist.gov/vuln/detail/CVE-2026-105216)
[^CVE-2026-105223]: [CVE-2026-105223](https://nvd.nist.gov/vuln/detail/CVE-2026-105223)
[^go.mod]: [`go.mod`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/go.mod)
[^CVE-2026-136451]: [CVE-2026-136451](https://nvd.nist.gov/vuln/detail/CVE-2026-136451)
[^CVE-2026-135150]: [CVE-2026-135150](https://nvd.nist.gov/vuln/detail/CVE-2026-135150)
[^CVE-2026-137480]: [CVE-2026-137480](https://nvd.nist.gov/vuln/detail/CVE-2026-137480)
[^CVE-2026-137566]: [CVE-2026-137566](https://nvd.nist.gov/vuln/detail/CVE-2026-137566)
[^CVE-2026-137573]: [CVE-2026-137573](https://nvd.nist.gov/vuln/detail/CVE-2026-137573)
[^CVE-2026-64845]: [CVE-2026-64845](https://nvd.nist.gov/vuln/detail/CVE-2026-64845)
[^CVE-2026-102735]: [CVE-2026-102735](https://nvd.nist.gov/vuln/detail/CVE-2026-102735)
[^go.mod-a3b8]: [`go.mod`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/go.mod#L37)
[^pr-21108]: [PR #21108](https://github.com/kubernetes-sigs/kueue/pull/21108)
[^pkg-controller-jobframework-reconciler.go-ancestor-a3b8]: [`pkg/controller/jobframework/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobframework/reconciler.go#L1193-L1220)
[^cmd-kueueviz-backend-handlers-websocket_handler.go-a3b8]: [`cmd/kueueviz/backend/handlers/websocket_handler.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/cmd/kueueviz/backend/handlers/websocket_handler.go#L115-L145)
[^CVE-2026-124275]: [CVE-2026-124275](https://nvd.nist.gov/vuln/detail/CVE-2026-124275)
[^CVE-2026-126533]: [CVE-2026-126533](https://nvd.nist.gov/vuln/detail/CVE-2026-126533)
[^CVE-2026-147155]: [CVE-2026-147155](https://nvd.nist.gov/vuln/detail/CVE-2026-147155)
[^CVE-2026-137447]: [CVE-2026-137447](https://nvd.nist.gov/vuln/detail/CVE-2026-137447)
[^CVE-2026-133570]: [CVE-2026-133570](https://nvd.nist.gov/vuln/detail/CVE-2026-133570)
[^CVE-2026-127317]: [CVE-2026-127317](https://nvd.nist.gov/vuln/detail/CVE-2026-127317)
[^CVE-2026-77624]: [CVE-2026-77624](https://nvd.nist.gov/vuln/detail/CVE-2026-77624)
[^CVE-2026-71860]: [CVE-2026-71860](https://nvd.nist.gov/vuln/detail/CVE-2026-71860)
[^CVE-2026-133354]: [CVE-2026-133354](https://nvd.nist.gov/vuln/detail/CVE-2026-133354)
[^CVE-2026-4740]: [CVE-2026-4740](https://nvd.nist.gov/vuln/detail/CVE-2026-4740)
[^CVE-2026-150026]: [CVE-2026-150026](https://nvd.nist.gov/vuln/detail/CVE-2026-150026)
[^CVE-2026-147639]: [CVE-2026-147639](https://nvd.nist.gov/vuln/detail/CVE-2026-147639)
[^CVE-2026-149665]: [CVE-2026-149665](https://nvd.nist.gov/vuln/detail/CVE-2026-149665)
[^config-components-rbac-role.yaml-a3b8]: [`config/components/rbac/role.yaml`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/config/components/rbac/role.yaml)
[^config-components-networkpolicy-manager-ingress.yaml-a3b8]: [`config/components/networkpolicy/manager-ingress.yaml`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/config/components/networkpolicy/manager-ingress.yaml)
[^pkg-config-config.go-a3b8]: [`pkg/config/config.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/config/config.go#L79-L84)
[^pkg-features-kube_features.go-a3b8]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/features/kube_features.go#L1580-L1583)
[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-a3b8]: [`pkg/controller/admissionchecks/multikueue/multikueuecluster.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L1150-L1297)
