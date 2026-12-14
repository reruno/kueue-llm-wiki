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
  - id: pr-10898
    resource: https://github.com/kubernetes-sigs/kueue/pull/10898
  - id: pkg-controller-jobs-appwrapper-appwrapper_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/appwrapper/appwrapper_controller.go
  - id: go.mod
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/go.mod
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T14:07:47Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Integration: AppWrapper

## Code map

The table lists the code that implements this integration.[^pkg-controller-jobs-appwrapper-appwrapper_controller.go]

All links are at commit `0d9e8990`.

| Item | Code |
| :--- | :--- |
| Package | `pkg/controller/jobs/appwrapper` (framework `workload.codeflare.dev/appwrapper`) |
| Feature gate | None for the integration. |
| Interfaces | `GenericJob`, `JobWithManagedBy` ([`appwrapper_controller.go:99`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/appwrapper/appwrapper_controller.go#L99)) |
| PodSets | One PodSet for each PodSet of each component, in component order ([`PodSets`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/appwrapper/appwrapper_controller.go#L126)). The name is `<appwrapper-name>-<index>`. The count comes from the AppWrapper PodSet `replicas`. When the `TopologyAwareScheduling` gate (Beta, on by default) is on, TAS reads the Pod index label, subgroup index label and subgroup count from AppWrapper PodSet annotations. |
| Suspend | `spec.suspend: true` ([`appwrapper_controller.go:118`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/appwrapper/appwrapper_controller.go#L118)). |
| Resume | [`RunWithPodSetsInfo`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/appwrapper/appwrapper_controller.go#L201) stores the PodSetInfos in `spec.components[].podSetInfos`. It does not change the component templates. With TAS on, it defaults the Pod index offset for grouped PyTorchJob and JobSet components. Then it sets `suspend: false`. |
| Restore | [`RestorePodSetsInfo`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/appwrapper/appwrapper_controller.go#L274) clears the stored PodSetInfos. |
| Finished | Phase `Succeeded`, or phase `Failed` after the resources are deleted (`ResourcesDeployed` not `True`) ([`appwrapper_controller.go:278`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/appwrapper/appwrapper_controller.go#L278)). |
| PodsReady | The AppWrapper `PodsReady` condition ([`appwrapper_controller.go:293`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/appwrapper/appwrapper_controller.go#L293)). |
| IsActive | The AppWrapper `QuotaReserved` condition ([`appwrapper_controller.go:114`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/appwrapper/appwrapper_controller.go#L114)). |
| MultiKueue | [`multiKueueAdapter.SyncJob`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/appwrapper/appwrapper_multikueue_adapter.go#L42). Kueue defaults `spec.managedBy` when the `MultiKueue` gate (Beta, on by default) is on and `spec.managedBy` is empty or the AppWrapper controller name ([`appwrapper_controller.go:297`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/appwrapper/appwrapper_controller.go#L297)). |
| Elastic | Not supported. |
| Dependency | `github.com/project-codeflare/appwrapper` v1.2.3 in `go.mod`. |

## What it's for

If you want to run an arbitrary workload through Kueue but the underlying CRD doesn't have a first-class Kueue integration (e.g. a bespoke training CRD), wrap it in an AppWrapper. AppWrapper itself is Kueue-aware, so the outer object gets suspended and scheduled; when admitted, the inner components are instantiated.

"Document using AppWrappers to manage unsupported types with Kueue" ([issue #3975](https://github.com/kubernetes-sigs/kueue/issues/3975)) is the explicit marker that this is the intended escape hatch.

## Lifecycle

- AppWrapper suspended until Kueue admits.
- On admission, Kueue writes the PodSetInfos (node selectors, tolerations, labels, annotations, scheduling gates) into `spec.components[].podSetInfos` and sets `suspend: false`. The AppWrapper controller then creates the components and applies the PodSetInfos to them[^pkg-controller-jobs-appwrapper-appwrapper_controller.go].
- On Workload eviction, components are torn down.

## MultiKueue

"Implement multi-kueue adapter for appwrapper integration" ([issue #3989](https://github.com/kubernetes-sigs/kueue/issues/3989)) — the AppWrapper-specific adapter for dispatching wrapped workloads to worker clusters. Associated flaky E2E tests show the maturity progression ([issue #4376](https://github.com/kubernetes-sigs/kueue/issues/4376), [issue #4378](https://github.com/kubernetes-sigs/kueue/issues/4378), [issue #4477](https://github.com/kubernetes-sigs/kueue/issues/4477), [issue #8970](https://github.com/kubernetes-sigs/kueue/issues/8970), [issue #9608](https://github.com/kubernetes-sigs/kueue/issues/9608)).

## TAS

AppWrapper + TAS ([issue #4495](https://github.com/kubernetes-sigs/kueue/issues/4495) — Flaky test: TopologyAwareScheduling for AppWrapper when Creating an AppWrapper Should place pods) is supported. Annotations on each AppWrapper PodSet give the Pod index label, the subgroup index label and the subgroup count for TAS[^pkg-controller-jobs-appwrapper-appwrapper_controller.go].

## Value validation quirk

"workload.codeflare.dev/appwrapper unsupported value" ([issue #4215](https://github.com/kubernetes-sigs/kueue/issues/4215)) — label-value validation specifics that the integration needed to accept.

## Integration list inclusion

"Add AppWrapper to the lists of integrations consistently" ([issue #4024](https://github.com/kubernetes-sigs/kueue/issues/4024)) — a meta-issue ensuring the integration appears in every documented integration list.

## AppWrapper version pin

History: [PR #10898](https://github.com/kubernetes-sigs/kueue/pull/10898) (milestone v0.18) updated AppWrapper from v1.2.0 to **v1.2.1** on main.[^pr-10898] The PR description says that v1.2.1 is a dependency-only patch: it bumps `go.opentelemetry.io/otel/sdk` to 1.43.0, `google.golang.org/grpc` to 1.79.3, and the Go toolchain to 1.26. The Kueue code cannot confirm this. At commit `0d9e8990`, `go.mod` has **v1.2.3**[^go.mod].

## Queue-name changes are validated on update

These webhooks did not re-run create-time validation on update, so a suspended job could switch `kueue.x-k8s.io/queue-name` to a valid label value that is not a valid LocalQueue name (for example `Bad_Queue`). The job reconciler then failed on every retry. Since #16221 a changed, non-empty value is validated (shipped in **v0.20.2** via pr-16972 and **v0.19.9** via pr-16973, per raw/kueue/CHANGELOG/CHANGELOG-0.20.md and CHANGELOG-0.19.md). See [job-framework-interface: Queue-name format is validated on update](job-framework-interface.md#queue-name-format-is-validated-on-update)[^pr-16973].

## Implicit TAS and `podSetInfos` (pr-18600)

AppWrapper stores PodSetInfos in `spec.components[].podSetInfos` instead of merging them into the Pod templates. With implicit TAS (TAS-only ClusterQueue, no TAS annotations), Kueue adds `kueue.x-k8s.io/podset-unconstrained-topology: "true"` to the PodSetInfo; `AppWrapper.PodSets` did not reflect it, `EquivalentToWorkload` saw a mismatch and the AppWrapper was suspended right after start, admitted again, suspended again (a prebuilt Workload was finished `OutOfSync`; with MultiKueue the manager could also stop re-dispatching, #14736). `PodSets` now sets `TopologyRequest.Unconstrained` when the matching PodSetInfo carries the annotation, under the same condition as `FromAssignment` (`IsUnconstrainedByDefault`, `pkg/util/tas`)[^pr-18600]. See [job-framework-interface](job-framework-interface.md).

## Related pages

- [integrations](integrations.md) — integration mechanics.
- [multikueue](multikueue.md) — AppWrapper adapter for MultiKueue.
- [job-framework-interface](job-framework-interface.md)

[^pr-16973]: [PR #16973](https://github.com/kubernetes-sigs/kueue/pull/16973)
[^pr-10898]: [PR #10898](https://github.com/kubernetes-sigs/kueue/pull/10898)
[^pr-18600]: [PR #18600](https://github.com/kubernetes-sigs/kueue/pull/18600)
[^pkg-controller-jobs-appwrapper-appwrapper_controller.go]: [`pkg/controller/jobs/appwrapper/appwrapper_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/appwrapper/appwrapper_controller.go)
[^go.mod]: [`go.mod`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/go.mod)
