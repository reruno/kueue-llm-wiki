---
type: Reference
title: KEP index
description: A table of every Kueue Enhancement Proposal (KEP) folder in keps/, with the status and stage from kep.yaml and the wiki page that describes it.
tags: [reviewers-and-code-quality]
sources:
  - id: keps
    resource: https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps
  - id: keps-NNNN-template-kep.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/NNNN-template/kep.yaml#L5-L32
  - id: keps-1432-admission-check-per-resource-flavor-kep.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/1432-admission-check-per-resource-flavor/kep.yaml
  - id: keps-1714-fair-sharing-kep.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/1714-fair-sharing/kep.yaml
  - id: keps-973-workload-priority-kep.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/973-workload-priority/kep.yaml#L15-L26
  - id: pr-20942
    resource: https://github.com/kubernetes-sigs/kueue/pull/20942
  - id: keps-168-pending-workloads-visibility-kep.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/168-pending-workloads-visibility/kep.yaml#L22-L24
  - id: keps-3122-expose-flavors-in-localqueue-status-kep.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/3122-expose-flavors-in-localqueue-status/kep.yaml#L25-L27
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T15:55:40Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# KEP index

A Kueue Enhancement Proposal (KEP) describes a new API or a new mechanism before the code. Each KEP is one folder in `keps/` with a `README.md` (the design) and a `kep.yaml` (the metadata). The repository has 77 KEP folders and one template, `NNNN-template`[^keps]. This page lists all 77.

## How to read the table

A script generated the table from the `kep.yaml` files at commit `272f3f31d`. An audit then compared all rows with the files at commit `0d9e89905`. The columns are:

- **KEP**: the `kep-number` field, with a link to the folder.
- **Title**: the `title` field. If the field is empty or still says "KEP Template", the table uses the first heading of `README.md` and marks it "(title from README)".
- **Status**: the `status` field. The template allows `provisional`, `implementable`, `implemented`, `deferred`, `rejected`, `withdrawn` and `replaced`[^keps-NNNN-template-kep.yaml].
- **Stage**: the `stage` field: `alpha`, `beta` or `stable`. Some KEPs also use `deprecated` or `removed`.
- **Latest milestone**: the `latest-milestone` field.
- **Stage milestones**: the `milestone` map (the release of each stage).
- **Wiki page**: the main wiki page for the feature. The script does not read it from the KEP. The wiki maintains this mapping.

## Caution about the metadata

Do not use the `status` and `stage` fields as the truth about a feature. Authors often do not update `kep.yaml` after the KEP merges. Use the feature gate table in [feature-gates](feature-gates.md) and the wiki page of the feature instead. Examples at commit `0d9e89905`:

- KEP-83 (Workload Preemption) and KEP-79 (Hierarchical Cohorts) have the stage `stable`, but the status is still `provisional`.
- Only 2 KEPs have the status `implemented`, although many features are GA.
- KEP-1714 (Fair Sharing) has the stage `alpha`, but its milestone map says beta in v0.8[^keps-1714-fair-sharing-kep.yaml].
- Three KEPs (693 MultiKueue, 1145 additional labels, 1714 Fair Sharing) use the status `draft`. The template does not list this value.
- The folder `1432-admission-check-per-resource-flavor` has `kep-number: 1913` and no `stage`[^keps-1432-admission-check-per-resource-flavor-kep.yaml]. The table uses 1913.
- KEP-582, KEP-77, KEP-79 and KEP-1833 have no real title in `kep.yaml`.

Counts at commit `0d9e89905`:

| Field | Values |
| :--- | :--- |
| Status | implementable 37, provisional 33, draft 3, implemented 2, replaced 2 |
| Stage | alpha 30, beta 26, stable 17, deprecated 2, removed 1, none 1 |

## Table

| KEP | Title | Status | Stage | Latest milestone | Stage milestones | Wiki page |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [77](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/77-dynamically-sized-jobs) | Dynamically Sized Jobs (title from README) | provisional | alpha | v0.21 | alpha v0.13, beta v0.18 | [elastic-jobs](elastic-jobs.md) |
| [78](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/78-dynamically-reclaiming-resources) | Dynamically Reclaiming Resources | implementable | beta | v0.15 | - | [workload](workload.md) |
| [79](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/79-hierarchical-cohorts) | Hierarchical Cohorts (title from README) | provisional | stable | v0.17 | alpha v0.7, beta v0.8, stable v0.17 | [cohort](cohort.md) |
| [83](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/83-workload-preemption) | Workload Preemption | provisional | stable | v0.3 | stable v0.3 | [preemption](preemption.md) |
| [168-2](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/168-2-pending-workloads-visibility) | On-demand Kueue visibility | implementable | beta | v0.17 | alpha v0.6, beta v0.9 | [visibility-api](visibility-api.md) |
| [168](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/168-pending-workloads-visibility) | Pending workloads visibility | provisional | deprecated | v0.9 | alpha v0.5, deprecated v0.9[^keps-168-pending-workloads-visibility-kep.yaml] | [visibility-api](visibility-api.md) |
| [349](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/349-all-or-nothing) | All-or-nothing semantics for workload resource assignment | provisional | stable | v0.3 | stable v0.3 | [wait-for-pods-ready](wait-for-pods-ready.md) |
| [369](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/369-job-interface) | Add job interface to help integrating Kueue with other job-like applications | implementable | stable | v0.3 | stable v0.3 | [job-framework-interface](job-framework-interface.md) |
| [420](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/420-partial-admission) | Allow partial admission of jobs | implementable | beta | v0.5 | alpha v0.4, beta v0.5 | [scheduler-internals](scheduler-internals.md) |
| [487](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/487-kubectl-plugin) | Kubectl plugin for listing objects | replaced | stable | v0.5 | stable v0.5 | [kueuectl](kueuectl.md) |
| [582](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/582-preempt-based-on-flavor-order) | Preempt Based On Flavor Order (title from README) | provisional | beta | 0.5 | beta 0.5 | [preemption](preemption.md) |
| [693](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/693-multikueue) | MultiKueue | draft | beta | v0.21 | alpha v0.6, beta v0.8 | [multikueue](multikueue.md) |
| [973](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/973-workload-priority) | workload priority | implementable | stable | v0.7 | alpha v0.5, beta v0.6, stable v0.7[^keps-973-workload-priority-kep.yaml] | [workload-priority](workload-priority.md) |
| [975](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/975-partial-preemption) | Partial Preemption of Elastic Workloads | provisional | alpha | v0.21 | alpha v0.21 | [preemption](preemption.md) |
| [976](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/976-plain-pods) | Plain Pods | provisional | beta | v0.5 | beta v0.5 | [integration-plain-pod](integration-plain-pod.md) |
| [993](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/993-two-phase-admission) | Two Stage Admission Process | implementable | beta | v0.8 | beta v0.5 | [admission-check](admission-check.md) |
| [1136](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/1136-provisioning-request-support) | ProvisioningRequest support | implemented | stable | v0.14 | beta v0.5, stable v0.14 | [provisioning-request](provisioning-request.md) |
| [1145](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/1145-additional-labels) | Additional labels, annotations, tolerations and selector | draft | beta | v0.5 | beta v0.5 | [resource-flavor](resource-flavor.md) |
| [1224](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/1224-lending-limit) | Introducing lendingLimit to help reserve guaranteed resources | implementable | stable | v0.17 | alpha v0.6, beta v0.9, stable v0.17 | [borrowing-and-lending](borrowing-and-lending.md) |
| [1282](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/1282-pods-ready-requeue-strategy) | Pods Ready Requeue Strategy | provisional | beta | v0.6 | beta v0.6 | [wait-for-pods-ready](wait-for-pods-ready.md) |
| [1284](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/1284-cluster-queue-stop) | Add a mechanism to stop a ClusterQueue | implementable | beta | v0.6 | beta v0.6 | [cluster-queue](cluster-queue.md) |
| [1337](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/1337-preempt-within-cohort-while-borrowing) | Preempt within cohort while borrowing | implementable | beta | v0.6 | beta v0.6 | [preemption](preemption.md) |
| [1913](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/1432-admission-check-per-resource-flavor) | AdmissionCheck per ResourceFlavor | implementable | - | v0.7 | - | [admission-check](admission-check.md) |
| [1618](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/1618-optional-gc-of-workloads) | Optional garbage collection of finished and deactivated Workloads | implementable | stable | v0.17 | alpha v0.12, beta v0.13, stable v0.17 | [workload-garbage-collection](workload-garbage-collection.md) |
| [1714](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/1714-fair-sharing) | Fair Sharing | draft | alpha | v0.7 | alpha v0.7, beta v0.8 | [fair-sharing](fair-sharing.md) |
| [1788](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/1788-pass-parameters-to-ProvReq) | Pass parameters to ProvisioningRequest | implementable | alpha | v0.7 | alpha v0.7 | [provisioning-request](provisioning-request.md) |
| [1833](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/1833-metrics-for-local-queue) | Enable Prometheus Metrics for Local Queues (title from README) | provisional | beta | - | alpha v0.9, beta v0.17 | [metrics](metrics.md) |
| [1834](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/1834-copy-labels-into-workload) | Copy labels into workload | implementable | stable | v0.17 | alpha v0.7, beta v0.7, stable v0.17 | [job-framework-interface](job-framework-interface.md) |
| [2076](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/2076-kueuectl) | Kueuectl | implementable | alpha | v0.8 | alpha v0.8, beta v0.9 | [kueuectl](kueuectl.md) |
| [2349](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/2349-multikueue-external-custom-job-support) | MultiKueue external custom Job support | implementable | beta | v0.15 | alpha v0.14, beta v0.15 | [multikueue](multikueue.md) |
| [2724](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/2724-topology-aware-scheduling) | Topology Aware Scheduling | provisional | beta | v0.20 | alpha v0.9, beta v0.14 | [topology-aware-scheduling](topology-aware-scheduling.md) |
| [2936](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/2936-local-queue-defaulting) | LocalQueue defaulting | implementable | stable | v0.17 | alpha v0.10, beta v0.12, stable v0.17 | [local-queue-defaulting](local-queue-defaulting.md) |
| [2937](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/2937-resource-transformer) | Configurable Resource Transformers | implementable | stable | v0.14 | alpha v0.9, beta v0.10, stable v0.14 | [resource-transformer](resource-transformer.md) |
| [2941](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/2941-DRA) | DRA Support in Kueue | implementable | beta | v0.21 | alpha v0.14, beta v0.18 | [dra](dra.md) |
| [3122](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/3122-expose-flavors-in-localqueue-status) | Expose Flavors in LocalQueue Status | implementable | deprecated | v0.15 | beta v0.9, deprecated v0.15[^keps-3122-expose-flavors-in-localqueue-status-kep.yaml] | [local-queue](local-queue.md) |
| [3125](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/3125-maximum-execution-time) | Workload Maximum Execution Time | implementable | stable | v0.19 | beta v0.9, stable v0.19 | [workload-max-execution-time](workload-max-execution-time.md) |
| [3258](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/3258-delayed-admission-check-retries) | Delayed Admission Check Retries | implementable | beta | v0.15 | alpha v0.15, beta v0.15 | [admission-check](admission-check.md) |
| [3589](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/3589-manage-jobs-selectively) | Uniformly filter manageJobsWithoutQueueNames by namespace | implementable | stable | v0.19 | beta v0.15, stable v0.19 | [manage-jobs-selectively](manage-jobs-selectively.md) |
| [3899](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/3899-remove-finalizers-with-strict-patch) | Remove finalizers using strict patch | implementable | stable | v0.21 | beta v0.17, stable v0.21 | [feature-gates](feature-gates.md) |
| [4136](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/4136-admission-fair-sharing) | Admission fair sharing | implementable | beta | v0.20 | alpha v0.12, beta v0.15 | [admission-fair-sharing](admission-fair-sharing.md) |
| [4377](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/4377-metrics-tls) | Certificate Support for Metrics | implementable | stable | v0.11 | - | [metrics](metrics.md) |
| [4803](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/4803-workload-level-wait-for-pods-ready) | Workload-level WaitForPodsReady | implementable | alpha | v0.20 | alpha v0.20 | [wait-for-pods-ready](wait-for-pods-ready.md) |
| [5133](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/5133-capacity-buffer-support) | CapacityBuffer support | provisional | alpha | v0.21 | alpha v0.21 | [provisioning-request](provisioning-request.md) |
| [5993](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/5993-kueueviz-authentication) | KueueViz Authentication | provisional | alpha | v0.17 | alpha v0.17, beta v0.18, stable v0.19 | [dashboard](dashboard.md) |
| [6143](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/6143-pod-quota-release-strategy) | Quota Release Strategy | provisional | alpha | v0.17 | alpha v0.17, beta v0.18 | [cluster-queue](cluster-queue.md) |
| [6757](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/6757-failure-recovery) | Failure Recovery | provisional | alpha | v0.15 | alpha v0.15 | [failure-recovery](failure-recovery.md) |
| [6915](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/6915-scheduling-gated-by-annotation) | AdmissionGatedBy annotation to prevent admission immediately after creation | implementable | beta | v0.19 | alpha v0.17, beta v0.19 | [admission-gated-by-annotation](admission-gated-by-annotation.md) |
| [7066](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/7066-custom-metric-labels) | Custom Metadata Labels for Kueue Metrics | provisional | beta | v0.21 | alpha v0.17, beta v0.21 | [metrics](metrics.md) |
| [7513](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/7513-quota-check-strategy) | Quota check strategy | provisional | alpha | v0.19 | alpha v0.18, beta v0.19 | [cluster-queue](cluster-queue.md) |
| [7610](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/7610-config-population) | Config Population | provisional | alpha | v0.15 | alpha v0.15 | [manage-jobs-selectively](manage-jobs-selectively.md) |
| [7990](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/7990-priority-boost) | Support Workload Priority Boost By External Controllers | implementable | alpha | v0.21 | alpha v0.17, beta v0.22 | [preemption-cost](preemption-cost.md) |
| [8190](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/8190-tls-security-profiles) | TLS Security Profile Support | implementable | stable | 0.20 | beta 0.16, stable 0.20 | [security-authn-authz](security-authn-authz.md) |
| [8303](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/8303-multikueue-orchestrated-preemption) | MultiKueue Orchestrated Preemption | implementable | beta | v0.20 | alpha v0.17, beta v0.20 | [multikueue-orchestrated-preemption](multikueue-orchestrated-preemption.md) |
| [8691](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/8691-concurrent-admission) | Concurrent Admission | implementable | alpha | v0.18 | alpha v0.18 | [concurrent-admission](concurrent-admission.md) |
| [9270](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/9270-multikueue-incremental-step-size) | Introduce configuration for the MultiKueue Incremental Dispatcher | provisional | beta | v0.19 | beta v0.19 | [multikueue](multikueue.md) |
| [9694](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/9694-scheduling-equivalence-hashing) | Scheduling Equivalence Hashing | implemented | beta | v0.20 | beta v0.17 | [scheduler-internals](scheduler-internals.md) |
| [9988](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/9988-multikueue-manager-quota-automation) | MultiKueue Manager Quota Automation | replaced | removed | v0.21 | alpha v0.18 | [dynamic-quota-orchestration](dynamic-quota-orchestration.md) |
| [10076](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/10076-quota-release-strategy) | Quota Release Strategy | provisional | alpha | v0.20 | alpha v0.20 | [cluster-queue](cluster-queue.md) |
| [10270](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/10270-dqo-local-capacity-provider) | Local Capacity Provider for Dynamic Quota Orchestration | provisional | alpha | v0.21 | alpha v0.21 | [dynamic-quota-orchestration](dynamic-quota-orchestration.md) |
| [10765](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/10765-workload-priority-class-defaulting) | WorkloadPriorityClass defaulting | implementable | beta | v0.20 | alpha v0.18, beta v0.20 | [workload-priority](workload-priority.md) |
| [10852](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/10852-inadmissible-workloads-observability) | Inadmissible workloads observability | implementable | beta | v0.20 | alpha v0.19, beta v0.20 | [unadmitted-workloads-observability](unadmitted-workloads-observability.md) |
| [11143](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/11143-kueueviz-authorization) | KueueViz Authorization | provisional | alpha | v0.20 | alpha v0.20 | [dashboard](dashboard.md) |
| [11952](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/11952-disaggregatedset-integration) | DisaggregatedSet Integration | provisional | alpha | v0.21 | alpha v0.21 | [integration-leaderworkerset](integration-leaderworkerset.md) |
| [12100](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/12100-partial-scaleup-for-elasticjob) | Partial Replica ScaleUp for ElasticJob | provisional | alpha | v0.21 | alpha v0.20 | [elastic-jobs](elastic-jobs.md) |
| [12382](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/12382-dynamic-quota-orchestration) | Dynamic Quota Orchestration | provisional | alpha | v0.21 | alpha v0.20 | [dynamic-quota-orchestration](dynamic-quota-orchestration.md) |
| [13243](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/13243-multikueue-worker-cluster-autoscaling) | MultiKueue Worker-Cluster Side Autoscaling for Elastic Jobs | provisional | alpha | v0.20 | alpha v0.20 | [multikueue](multikueue.md) |
| [13396](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/13396-configurable-preemptions) | Configurable Preemptions | provisional | alpha | v0.21 | alpha v0.20 | [configurable-preemptions](configurable-preemptions.md) |
| [13502](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/13502-unscheduled-pods-timeout) | Unscheduled Pods Timeout | implementable | alpha | v0.20 | alpha v0.20 | [wait-for-pods-ready](wait-for-pods-ready.md) |
| [13746](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/13746-tas-topology-spreading) | TAS Topology Spreading | provisional | alpha | v0.20 | alpha v0.20 | [topology-aware-scheduling](topology-aware-scheduling.md) |
| [14596](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/14596-fair-sharing-refill) | Scheduling Cycle Refill | provisional | alpha | v0.20 | alpha v0.20 | [scheduler-internals](scheduler-internals.md) |
| [14615](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/14615-elastic-jobs-provisioning-request-scope) | Elastic Workloads with ProvisioningRequests | provisional | alpha | v0.20 | alpha v0.20 | [elastic-jobs](elastic-jobs.md) |
| [15423](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/15423-wait-for-pods-ready-max-not-ready) | WaitForPodsReady Maximum Not-Ready Pods | implementable | alpha | v0.20 | alpha v0.20 | [wait-for-pods-ready](wait-for-pods-ready.md) |
| [16029](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/16029-metrics-access-control) | Metrics access control | implementable | alpha | v0.21 | alpha v0.21 | [security-authn-authz](security-authn-authz.md) |
| [16450](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/16450-configurable-inadmissible-workload-requeuer) | Configurable Inadmissible Workload Requeue Batch Period | implementable | beta | v0.21 | beta v0.21 | [scheduler-internals](scheduler-internals.md) |
| [16471](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/16471-copy-annotations-into-workload) | Copy annotations into workload | provisional | beta | v0.21 | beta v0.21 | [job-framework-interface](job-framework-interface.md) |
| [16925](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/16925-preemption-limits) | Preemption Limits | provisional | alpha | v0.21 | alpha v0.21 | [configurable-preemptions](configurable-preemptions.md) |
| [17401](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/17401-dqo-multikueue-provider) | MultiKueue Capacity Provider | provisional | alpha | v0.21 | alpha v0.21 | [dynamic-quota-orchestration](dynamic-quota-orchestration.md) |

## Related pages

- [review-practices](review-practices.md): reviewers ask for a KEP before an API change or a large new mechanism.
- [code-quality](code-quality.md): the process bar for a change.
- [feature-gates](feature-gates.md): the real maturity of each feature.
- [release-process](release-process.md): how features move between stages across releases.

[^keps]: [`keps/`](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps)
[^keps-NNNN-template-kep.yaml]: [`keps/NNNN-template/kep.yaml` L5-L32](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/NNNN-template/kep.yaml#L5-L32)
[^keps-1432-admission-check-per-resource-flavor-kep.yaml]: [`keps/1432-admission-check-per-resource-flavor/kep.yaml`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/1432-admission-check-per-resource-flavor/kep.yaml)
[^keps-1714-fair-sharing-kep.yaml]: [`keps/1714-fair-sharing/kep.yaml`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/1714-fair-sharing/kep.yaml)
[^keps-973-workload-priority-kep.yaml]: [`keps/973-workload-priority/kep.yaml` L15-L26](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/973-workload-priority/kep.yaml#L15-L26). [PR #20942](https://github.com/kubernetes-sigs/kueue/pull/20942) changed the stage to `stable` and the latest milestone to `v0.7`.
[^keps-168-pending-workloads-visibility-kep.yaml]: [`keps/168-pending-workloads-visibility/kep.yaml` L22-L24](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/168-pending-workloads-visibility/kep.yaml#L22-L24)
[^keps-3122-expose-flavors-in-localqueue-status-kep.yaml]: [`keps/3122-expose-flavors-in-localqueue-status/kep.yaml` L25-L27](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/3122-expose-flavors-in-localqueue-status/kep.yaml#L25-L27)
