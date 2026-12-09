---
type: Feature
title: Admission Gated By Annotation
description: "The `kueue.x-k8s.io/admission-gated-by` annotation lets external controllers delay Kueue's admission of a job until the controller has finished preparing it, without requiring a webhook or blocking job creation."
tags: [admission-and-scheduling]
sources:
  - id: keps-6915-scheduling-gated-by-annotation-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/6915-scheduling-gated-by-annotation/README.md
  - id: keps-6915-scheduling-gated-by-annotation-kep.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/6915-scheduling-gated-by-annotation/kep.yaml
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go
  - id: pkg-controller-jobframework-reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/reconciler.go
generated: { by: kueue-llm-wiki/agent, at: "2026-10-21T00:00:00Z" }
---

# Admission Gated By Annotation

> **Stage: Beta** — Feature gate `AdmissionGatedBy`, **enabled by default since v0.19** (Alpha/off in 0.17–0.18)[^pkg-features-kube_features.go]. **Correction (2026-10-21)**: this page said Alpha, disabled by default; that came from the KEP's original `kep.yaml` and is outdated.

## Problem

Once Kueue observes a managed job, it immediately creates a [workload](workload.md) and starts admission. An external controller that needs to patch the job first (e.g., adjust resource requests based on a prediction model) has a race condition: Kueue may admit the job before the patch is applied.[^keps-6915-scheduling-gated-by-annotation-README.md]

## Solution

Annotate the job at creation time with the names of controllers that must clear their gate before admission proceeds:

```yaml
metadata:
  annotations:
    kueue.x-k8s.io/admission-gated-by: "example.com/predictor,example.com/resource-optimizer"
```

- **While the annotation is present**: Kueue creates the Workload but does not admit it. The Workload's `QuotaReserved` condition is `False` with reason `AdmissionGated`.
- **When the annotation is removed** (or a controller name is removed from the list): Kueue re-evaluates and admits normally.

[^keps-6915-scheduling-gated-by-annotation-README.md]

## Annotation format

A comma-separated list of controller names. Each name must be in the form `<subdomain>/<label>` (RFC 1123 subdomain, RFC 3986 path), e.g. `example.com/mygate`.[^keps-6915-scheduling-gated-by-annotation-README.md]

## Constraints

- The annotation can only be set **at job creation time**. Adding it after creation is rejected by the validation webhook.
- After creation, the annotation can only be **reduced** (controllers removed) or **fully removed**. It cannot be added to or have new controllers appended.
- Applies to all Kueue-managed job types (batch/v1 Job, JobSet, etc.).

[^keps-6915-scheduling-gated-by-annotation-README.md]

## Observability

Kueue emits events on the Workload:
- `AdmissionGated` — when the workload is created with a non-empty `admission-gated-by` annotation.
- `AdmissionGateCleared` — when the annotation is removed and the workload proceeds to admission.

[^keps-6915-scheduling-gated-by-annotation-README.md]

## Use case: resource prediction controller

```
1. ML researcher creates a job without resource requests + kueue.x-k8s.io/admission-gated-by: "example.com/predictor"
2. The prediction controller picks up the job, runs the model (~1s), patches resource requests.
3. The prediction controller removes "example.com/predictor" from the annotation.
4. Kueue admits the workload with the correct resource requests.
```

[^keps-6915-scheduling-gated-by-annotation-README.md]

## How it propagates

The job reconciler copies the `kueue.x-k8s.io/admission-gated-by` annotation from the job to the corresponding Workload. The Workload's `IsAdmissible()` check returns `false` while the annotation is present.[^keps-6915-scheduling-gated-by-annotation-README.md]

## Related pages

- [workload](workload.md)
- [admission](admission.md)
- [admission-check](admission-check.md)
- [webhooks](webhooks.md)
- [feature-gates](feature-gates.md)

[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go)
[^keps-6915-scheduling-gated-by-annotation-README.md]: [`keps/6915-scheduling-gated-by-annotation/README.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/6915-scheduling-gated-by-annotation/README.md)
