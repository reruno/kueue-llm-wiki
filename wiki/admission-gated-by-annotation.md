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
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go
  - id: pkg-controller-jobframework-reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/reconciler.go
  - id: pkg-util-webhook-validation_admissiongatedby.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/webhook/validation_admissiongatedby.go
  - id: pkg-controller-jobframework-validation.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/validation.go
  - id: pkg-controller-core-workload_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/workload_controller.go
  - id: pkg-workload-workload.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/workload/workload.go
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T15:32:07Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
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

The value is a comma-separated list of gate names. The webhook ([`validateAdmissionGatedByAnnotationFormat`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/webhook/validation_admissiongatedby.go#L92)) applies these rules to each name[^pkg-util-webhook-validation_admissiongatedby.go]:

- The name is a domain-prefixed path, for example `example.com/mygate`. Kubernetes uses the same check for `spec.managedBy` of a Job.
- The name has 63 characters or fewer (`MaxGateNameLengthForAdmissionGatedBy`).
- The list has no empty names and no duplicate names.

## Constraints

The update rule is in [`ValidateAdmissionGatedByAnnotationOnUpdate`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/webhook/validation_admissiongatedby.go#L45)[^pkg-util-webhook-validation_admissiongatedby.go]:

- Set the annotation when you create the object. If the old value is empty and the new value is not empty, the webhook rejects the update ("cannot add admission gate after creation").
- After creation, remove gate names or remove the full annotation. If the new list has a name that the old list does not have, the webhook rejects the update.

The webhooks call these checks only when the `AdmissionGatedBy` gate is on. These webhooks use them: the generic `jobframework` validation (all job integrations), the Workload webhook, and the webhooks of Deployment, StatefulSet, LeaderWorkerSet and DisaggregatedSet[^pkg-controller-jobframework-validation.go].

## Conditions and events

The Workload controller sets the condition in [`mayUpdateConditionForAdmissionGatedBy`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/workload_controller.go#L1475)[^pkg-controller-core-workload_controller.go]:

1. If the Workload has the annotation and no gated condition, the controller sets `QuotaReserved=False` with the reason `AdmissionGated`. The message names the gates. The controller sends the event `AdmissionGated`.
2. If the annotation is gone and the condition still has the reason `AdmissionGated`, the controller sets `QuotaReserved=False` with the reason `PendingEvaluation`. This reason needs the `UnadmittedWorkloadsObservability` feature gate (Beta, on by default since v0.20). When that gate is off, the reason is `Pending`.[^pkg-workload-workload.go][^pkg-features-kube_features.go] The controller sends the event `AdmissionGateCleared`. The scheduler can then reserve quota.
3. If the Workload is on hold (`OnHold`), the controller does not change the condition. The job integration owns that hold. The annotation still blocks admission after the hold ends.

## Use case: resource prediction controller

```
1. ML researcher creates a job without resource requests + kueue.x-k8s.io/admission-gated-by: "example.com/predictor"
2. The prediction controller picks up the job, runs the model (~1s), patches resource requests.
3. The prediction controller removes "example.com/predictor" from the annotation.
4. Kueue admits the workload with the correct resource requests.
```

[^keps-6915-scheduling-gated-by-annotation-README.md]

## How it propagates

The job reconciler copies the annotation from the job to its Workload with [`PropagateAdmissionGatedByAnnotation`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/reconciler.go#L1656). If the job has no annotation, the function removes it from the Workload. `UpdateAdmissionGatedBy` patches an existing Workload and records the event `UpdatedWorkload` on the job[^pkg-controller-jobframework-reconciler.go]. The Pod group, StatefulSet, LeaderWorkerSet and DisaggregatedSet reconcilers call the same function.

[`IsAdmissible`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/workload/workload.go#L1390) returns `false` while [`HasAdmissionGate`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/workload/workload.go#L1396) is true. Thus the queue manager does not put a gated Workload in a queue. `HasAdmissionGate` returns `false` when the feature gate is off, so the annotation has no effect then[^pkg-workload-workload.go].

## Related pages

- [workload](workload.md)
- [admission](admission.md)
- [admission-check](admission-check.md)
- [webhooks](webhooks.md)
- [feature-gates](feature-gates.md)

[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go#L1397)
[^keps-6915-scheduling-gated-by-annotation-README.md]: [`keps/6915-scheduling-gated-by-annotation/README.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/6915-scheduling-gated-by-annotation/README.md)
[^pkg-util-webhook-validation_admissiongatedby.go]: [`pkg/util/webhook/validation_admissiongatedby.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/webhook/validation_admissiongatedby.go)
[^pkg-controller-jobframework-validation.go]: [`pkg/controller/jobframework/validation.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/validation.go#L108)
[^pkg-controller-core-workload_controller.go]: [`pkg/controller/core/workload_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/workload_controller.go#L1475)
[^pkg-controller-jobframework-reconciler.go]: [`pkg/controller/jobframework/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/reconciler.go#L1625)
[^pkg-workload-workload.go]: [`pkg/workload/workload.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/workload/workload.go#L1390)
