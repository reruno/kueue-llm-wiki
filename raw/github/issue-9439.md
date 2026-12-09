---
kind: issue
number: 9439
title: "MultiKueue: support RayService integration"
url: "https://github.com/kubernetes-sigs/kueue/issues/9439"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-24T08:23:02Z
updated: 2026-03-19T21:36:32Z
closed: 2026-03-19T21:36:32Z
labels: ["kind/feature", "area/multikueue"]
milestone: null
assignees: ["NarayanaSabari"]
participants: ["hiboyang", "mimowo", "NarayanaSabari", "olekzabl"]
mentioned: ["hiboyang", "mimowo", "narayanasabari"]
issue_type: null
parent: null
sub_issues: []
closed_by: [10025]
reactions: 0
comments: 9
---

# Issue #9439: MultiKueue: support RayService integration

## Description

**What would you like to be added**:

Add RayService support for MultiKueue.

This requires the pre-requisite at the KubeRay side: https://github.com/ray-project/kuberay/issues/4486

However, we probably start prototyping early using the main image, or release candidate of KubeRay.

**Why is this needed**:

To allow scheduling RayService objects via MultiKueue.

## Timeline

- 2026-02-24T08:23:04Z · @mimowo labels: added `kind/feature`

### 2026-02-24T08:23:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9439#issuecomment-3949989419)

cc @hiboyang

### 2026-02-24T10:48:44Z · @NarayanaSabari commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9439#issuecomment-3950804397)

Hi, I'd like to work on this. Here's my understanding of the current state and proposed approach:

**Current state:**
- KubeRay side: `spec.managedBy` on RayService has been merged ([kuberay#4491](https://github.com/ray-project/kuberay/pull/4491)), release planned for March 15
- Kueue side: RayService as a top-level job was merged via [#9102](https://github.com/kubernetes-sigs/kueue/pull/9102) (controller, webhook, RBAC, E2E), but without MultiKueue support
- The vendored KubeRay API in Kueue doesn't yet have `ManagedBy` on `RayServiceSpec`

**Proposed implementation plan:**

1. **Bump the vendored KubeRay dependency** to pick up the `ManagedBy` field on `RayServiceSpec` (either from `main` or an RC once available)
2. **Implement `JobWithManagedBy` interface** on `RayService` in `rayservice_controller.go` - adding `CanDefaultManagedBy()`, `ManagedBy()`, `SetManagedBy()` methods, following the RayJob pattern
3. **Create `rayservice_multikueue_adapter.go`** implementing `MultiKueueAdapter` and `MultiKueueWatcher` - following the existing RayJob adapter pattern (`SyncJob`, `DeleteRemoteObject`, `IsJobManagedByKueue`, `GVK`, `GetEmptyList`, `WorkloadKeysFor`)
4. **Register the adapter** in `IntegrationCallbacks` in the `init()` function
5. **Add unit tests** in `rayservice_multikueue_adapter_test.go`
6. **Add MultiKueue E2E tests** for RayService

One thing to note: RayService is long-running (`Finished()` always returns `false`), so the adapter will continuously sync status rather than waiting for completion.

I plan to raise a PR for this. Let me know if there are any concerns or if I'm missing anything.

### 2026-02-24T10:49:31Z · @NarayanaSabari commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9439#issuecomment-3950808936)

/assign

- 2026-02-24T10:49:33Z · @k8s-ci-robot assigned @NarayanaSabari

### 2026-02-24T11:15:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9439#issuecomment-3950989306)

Thank you @NarayanaSabari ! This all sounds reasonable. 

To kick off the work early we need to figure out how to build Kueue using the main KubeRay as a depedency (or a release candidate there).

### 2026-02-24T11:47:34Z · @NarayanaSabari commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9439#issuecomment-3951168756)

Thanks @mimowo! Good point on the dependency.

I see a few options for building with the `ManagedBy` field on `RayServiceSpec` before the KubeRay release:

1. **Use a Go pseudo-version pointing to KubeRay `master`** - e.g., `go get github.com/ray-project/kuberay/ray-operator@master` to get a pseudo-version like `v1.5.2-0.<timestamp>-<commit>`. This lets us build, test, and open a draft PR now, then swap to the proper release tag (v1.6.0 or an RC) before merging.

2. **Wait for a KubeRay RC** - the v1.6.0 release is planned for March 15, so an RC should be available before that. We could pin to it once available.

I think option 1 is the most practical path forward - I can open a draft PR with the pseudo-version dependency so we can iterate on the implementation, and we update to the stable KubeRay release before the final merge (Kueue release target is March 23, so timing should work).

I already have the implementation ready locally (adapter, controller changes, unit tests all passing). Happy to push the draft PR whenever you'd like. Let me know which approach you prefer!

### 2026-02-24T11:51:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9439#issuecomment-3951193410)

Yeah, (1.) is quite good, it will work for getting the new code for sure, I'm not sure if they publish images for every commit build (TBD).

### 2026-02-24T11:54:34Z · @NarayanaSabari commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9439#issuecomment-3951209468)

Good question. I checked the KubeRay CI - their `release-image-build` workflow only triggers on tags, so there are no per-commit images published to `quay.io/kuberay/operator`.

For the E2E tests, I think the approach would be:
1. **For unit tests and the draft PR** - the pseudo-version is sufficient, no operator image needed
2. **For E2E tests** - we can either build the KubeRay operator image locally from `master` (their Makefile supports `make docker-image`), or defer E2E tests until an RC image is published

Since the unit tests cover the MultiKueue adapter logic thoroughly, I'll open a draft PR with the pseudo-version + unit tests first, and we can add E2E tests once a KubeRay RC is available (or build from source if we want them sooner).

I'll get the draft PR up shortly!

- 2026-02-24T11:57:27Z · @NarayanaSabari referenced in PR [#9449](https://github.com/kubernetes-sigs/kueue/pull/9449)

### 2026-02-24T17:20:51Z · @hiboyang commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9439#issuecomment-3953591019)

Thanks @NarayanaSabari for working on this!

### 2026-03-05T09:26:25Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9439#issuecomment-4003621048)

/area multikueue

- 2026-03-05T09:26:27Z · @k8s-ci-robot labels: added `area/multikueue`
- 2026-03-16T08:56:17Z · @NarayanaSabari referenced in PR [#9882](https://github.com/kubernetes-sigs/kueue/pull/9882)
- 2026-03-16T09:47:06Z · @NarayanaSabari referenced in PR [#9885](https://github.com/kubernetes-sigs/kueue/pull/9885)
- 2026-03-16T09:47:16Z · @NarayanaSabari referenced in PR [#9886](https://github.com/kubernetes-sigs/kueue/pull/9886)
- 2026-03-19T16:17:19Z · @hiboyang referenced in PR [#10025](https://github.com/kubernetes-sigs/kueue/pull/10025)
- 2026-03-19T21:36:32Z · @k8s-ci-robot closed this (completed)
- 2026-03-19T22:05:27Z · @hiboyang referenced in kubernetes/org issue [#6228](https://github.com/kubernetes/org/issues/6228)
