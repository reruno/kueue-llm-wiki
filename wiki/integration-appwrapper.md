---
type: Integration
title: "Integration: AppWrapper"
description: "AppWrapper (a Project CodeFlare CRD) wraps one or more component objects — Jobs, Deployments, custom CRDs — into a single gated unit. Kueue's AppWrapper integration is the escape hatch for running Kueue-aware gating against job types that don't have a dedicated Kueue integration yet."
tags: [integrations]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-16972
    resource: https://github.com/kubernetes-sigs/kueue/pull/16972
  - id: pr-16973
    resource: https://github.com/kubernetes-sigs/kueue/pull/16973
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: pr-18600
    resource: https://github.com/kubernetes-sigs/kueue/pull/18600
generated: { by: kueue-llm-wiki/agent, at: "2026-11-24T00:00:00Z" }
---

# Integration: AppWrapper

## What it's for

If you want to run an arbitrary workload through Kueue but the underlying CRD doesn't have a first-class Kueue integration (e.g. a bespoke training CRD), wrap it in an AppWrapper. AppWrapper itself is Kueue-aware, so the outer object gets suspended and scheduled; when admitted, the inner components are instantiated.

"Document using AppWrappers to manage unsupported types with Kueue" ([issue #3975](https://github.com/kubernetes-sigs/kueue/issues/3975)) is the explicit marker that this is the intended escape hatch.

## Lifecycle

- AppWrapper suspended until Kueue admits.
- On admission, AppWrapper materializes its components.
- On Workload eviction, components are torn down.

## MultiKueue

"Implement multi-kueue adapter for appwrapper integration" ([issue #3989](https://github.com/kubernetes-sigs/kueue/issues/3989)) — the AppWrapper-specific adapter for dispatching wrapped workloads to worker clusters. Associated flaky E2E tests show the maturity progression ([issue #4376](https://github.com/kubernetes-sigs/kueue/issues/4376), [issue #4378](https://github.com/kubernetes-sigs/kueue/issues/4378), [issue #4477](https://github.com/kubernetes-sigs/kueue/issues/4477), [issue #8970](https://github.com/kubernetes-sigs/kueue/issues/8970), [issue #9608](https://github.com/kubernetes-sigs/kueue/issues/9608)).

## TAS

AppWrapper + TAS ([issue #4495](https://github.com/kubernetes-sigs/kueue/issues/4495) — Flaky test: TopologyAwareScheduling for AppWrapper when Creating an AppWrapper Should place pods) is supported but shares topology assignment through the inner components.

## Value validation quirk

"workload.codeflare.dev/appwrapper unsupported value" ([issue #4215](https://github.com/kubernetes-sigs/kueue/issues/4215)) — label-value validation specifics that the integration needed to accept.

## Integration list inclusion

"Add AppWrapper to the lists of integrations consistently" ([issue #4024](https://github.com/kubernetes-sigs/kueue/issues/4024)) — a meta-issue ensuring the integration appears in every documented integration list.

## AppWrapper version pin

Kueue v0.18.0 ships against **AppWrapper v1.2.1** ([PR #10898](https://github.com/kubernetes-sigs/kueue/pull/10898)). v1.2.1 is a dependency-only patch over v1.2.0: bumps `go.opentelemetry.io/otel/sdk` to 1.43.0, `google.golang.org/grpc` to 1.79.3, and the Go toolchain to 1.26. No behavior change in the integration itself.

## Queue-name changes are validated on update

These webhooks did not re-run create-time validation on update, so a suspended job could switch `kueue.x-k8s.io/queue-name` to a valid label value that is not a valid LocalQueue name (for example `Bad_Queue`). The job reconciler then failed on every retry. Since #16221 a changed, non-empty value is validated (shipped in **v0.20.2** via pr-16972 and **v0.19.9** via pr-16973, per raw/kueue/CHANGELOG/CHANGELOG-0.20.md and CHANGELOG-0.19.md). See [job-framework-interface: Queue-name format is validated on update](job-framework-interface.md#queue-name-format-is-validated-on-update)[^pr-16973].

## Implicit TAS and `podSetInfos` (pr-18600)

AppWrapper stores PodSetInfos in `spec.components[].podSetInfos` instead of merging them into the Pod templates. With implicit TAS (TAS-only ClusterQueue, no TAS annotations), Kueue adds `kueue.x-k8s.io/podset-unconstrained-topology: "true"` to the PodSetInfo; `AppWrapper.PodSets` did not reflect it, `EquivalentToWorkload` saw a mismatch and the AppWrapper was suspended right after start, admitted again, suspended again (a prebuilt Workload was finished `OutOfSync`; with MultiKueue the manager could also stop re-dispatching, #14736). `PodSets` now sets `TopologyRequest.Unconstrained` when the matching PodSetInfo carries the annotation, under the same condition as `FromAssignment` (`IsUnconstrainedByDefault`, `pkg/util/tas`)[^pr-18600]. See [job-framework-interface](job-framework-interface.md).

## Related pages

- [integrations](integrations.md) — integration mechanics.
- [multikueue](multikueue.md) — AppWrapper adapter for MultiKueue.
- [job-framework-interface](job-framework-interface.md)

[^pr-16973]: [PR #16973](https://github.com/kubernetes-sigs/kueue/pull/16973)
[^pr-18600]: [PR #18600](https://github.com/kubernetes-sigs/kueue/pull/18600)
