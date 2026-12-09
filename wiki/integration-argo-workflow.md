---
type: Integration
title: "Integration: Argo Workflows"
description: "Kueue has no Argo Workflows integration code; with the `pod` integration on, Kueue gates and admits each Pod of a Workflow as a plain Pod."
tags: [integrations]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-17910
    resource: https://github.com/kubernetes-sigs/kueue/pull/17910
  - id: site-content-en-docs-tasks-run-external_workloads-argo_workflow.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/site/content/en/docs/tasks/run/external_workloads/argo_workflow.md
generated: { by: kueue-llm-wiki/claude, at: "2026-12-09T20:41:00Z" }
---

# Integration: Argo Workflows

## Code map

Kueue has **no Argo Workflows integration code**. There is no package under `pkg/controller/jobs` and no framework name for Argo. The [Argo Workflow guide](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/site/content/en/docs/tasks/run/external_workloads/argo_workflow.md) tells users to enable the `pod` integration. Kueue then manages each Pod that Argo creates as a plain Pod, through [integration-plain-pod](integration-plain-pod.md). Kueue does not read or change the `Workflow` object[^site-content-en-docs-tasks-run-external_workloads-argo_workflow.md].

| Item | Value |
| :--- | :--- |
| Package | None. Uses `pkg/controller/jobs/pod`. |
| Feature gate | None. Enable the `pod` framework. |
| PodSets | One single-Pod Workload for each step Pod (PodSet `main`, `count: 1`). |
| Suspend and resume | The Pod webhook gate, as for any plain Pod. Kueue does not use the Workflow `suspend` flag. |
| Queue | `spec.podMetadata` labels for the whole Workflow, or `spec.templates[].metadata` labels for one template. |
| MultiKueue, TAS, elastic | As for plain Pods. There is no Workflow-level support. |

## Why Pod-level gating

A Workflow is not one object that Kueue can suspend. Each step Pod uses the quota. The Pod webhook of the `pod` integration adds the scheduling gate to each step Pod. Kueue removes the gate after it admits the Workload of that Pod. Kueue does not read or change the `Workflow` object[^site-content-en-docs-tasks-run-external_workloads-argo_workflow.md].

This makes Argo Workflow integration a close relative of the [integration-plain-pod](integration-plain-pod.md) path — both use scheduling gates.

## Quota per-step vs per-workflow

A design choice: the integration handles quota at the step (Pod) level. Each step becomes its own Workload. This is simpler but means fair-share at the workflow level isn't built in — if a workflow has 100 steps, they queue independently.

## Adoption

Argo Workflows is not a framework in `integrations.frameworks`. The docs describe it as an external workload that uses the `pod` integration[^site-content-en-docs-tasks-run-external_workloads-argo_workflow.md]. **Correction (2026-12-09)**: this section said that Argo Workflows is in the integration list.

## Which templates create Pods (pr-17910, docs correction)

The Argo guide wrongly said `suspend`, `http` and `resource` templates create no Pods. Checked against Argo Workflows v4.1.6: a `resource` template runs `argoexec resource` in a Pod of its own; `http` and `plugin` templates run in one agent Pod per Workflow. That agent Pod gets labels only from `spec.podMetadata` (none from the templates), so a queue set in `spec.podMetadata` also covers it; only a `suspend` template creates no Pod. Only the current English docs page was changed[^pr-17910].

## Related pages

- [integration-plain-pod](integration-plain-pod.md) — same scheduling-gate mechanism.
- [integrations](integrations.md) — integration mechanics.
- [workload](workload.md) — one Workload per step.
- [pod-group](pod-group.md) — the Pod integration can also admit a set of Pods as one Workload.

[^pr-17910]: [PR #17910](https://github.com/kubernetes-sigs/kueue/pull/17910)
[^site-content-en-docs-tasks-run-external_workloads-argo_workflow.md]: [`site/content/en/docs/tasks/run/external_workloads/argo_workflow.md`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/site/content/en/docs/tasks/run/external_workloads/argo_workflow.md)
