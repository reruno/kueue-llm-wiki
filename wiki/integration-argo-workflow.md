---
type: Integration
title: "Integration: Argo Workflows"
description: "Argo Workflows runs multi-step DAGs where each step is a Pod. The Kueue integration gates the workflow at the Pod level, using Pod scheduling gates rather than `.spec.suspend` (Argo Workflows doesn't have a native suspend-the-whole-workflow semantics that matches Kueue's model)."
tags: [integrations]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-17910
    resource: https://github.com/kubernetes-sigs/kueue/pull/17910
generated: { by: kueue-llm-wiki/agent, at: "2026-11-24T00:00:00Z" }
---

# Integration: Argo Workflows

## Why Pod-level gating

A Workflow is not one object Kueue can toggle. Each step's Pod is what actually consumes quota; gating happens per Pod. Kueue attaches a scheduling gate to each step's Pod and removes it once a Workload has been admitted for that step.

This makes Argo Workflow integration a close relative of the [integration-plain-pod](integration-plain-pod.md) path — both use scheduling gates.

## Quota per-step vs per-workflow

A design choice: the integration handles quota at the step (Pod) level. Each step becomes its own Workload. This is simpler but means fair-share at the workflow level isn't built in — if a workflow has 100 steps, they queue independently.

## Adoption

Argo Workflow support was added to Kueue's integration list more recently than JobSet / batch Job; representative tracking issues focus on consistent inclusion in documentation and MultiKueue support.

## Which templates create Pods (pr-17910, docs correction)

The Argo guide wrongly said `suspend`, `http` and `resource` templates create no Pods. Checked against Argo Workflows v4.1.6: a `resource` template runs `argoexec resource` in a Pod of its own; `http` and `plugin` templates run in one agent Pod per Workflow. That agent Pod gets labels only from `spec.podMetadata` (none from the templates), so a queue set in `spec.podMetadata` also covers it; only a `suspend` template creates no Pod. Only the current English docs page was changed[^pr-17910].

## Related pages

- [integration-plain-pod](integration-plain-pod.md) — same scheduling-gate mechanism.
- [integrations](integrations.md) — integration mechanics.
- [workload](workload.md) — one Workload per step.

[^pr-17910]: [PR #17910](https://github.com/kubernetes-sigs/kueue/pull/17910)
