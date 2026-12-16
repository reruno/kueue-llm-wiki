---
kind: issue
number: 8296
title: "TrainJob integration: Job should be unsuspended and updated in a single API request"
url: "https://github.com/kubernetes-sigs/kueue/issues/8296"
state: open
author: mimowo
author_association: MEMBER
created: 2025-12-17T10:05:10Z
updated: 2026-12-15T17:00:13Z
closed: null
labels: ["kind/bug", "priority/important-soon", "lifecycle/stale", "kind/cleanup"]
milestone: null
assignees: ["NarayanaSabari"]
participants: ["andreyvelich", "henry3260", "kaisoz", "mimowo", "NarayanaSabari", "tenzen-y"]
mentioned: ["andreyvelich", "astefanutti", "j-skiba", "kaisoz", "mimowo", "narayanasabari", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 21
---

# Issue #8296: TrainJob integration: Job should be unsuspended and updated in a single API request

## Description

/kind bug
I think this is also a small performance bug.

**What would you like to be cleaned**:

Currently when we are starting a TrainJob instance we need to send two API requests to start it:
1. to set unsupend=false
2. to inject the NodeSelectors

**Why is this needed**:

1. To avoid race conditions as the one found here: https://github.com/kubernetes-sigs/kueue/pull/8255#discussion_r2626391001
2. To optimize the number of API request sent to the API server

## Timeline

- 2025-12-17T10:05:12Z · @mimowo labels: added `kind/cleanup`
- 2025-12-17T10:05:13Z · @k8s-ci-robot labels: added `kind/bug`

### 2025-12-17T10:05:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8296#issuecomment-3664610852)

cc @kaisoz @j-skiba @NarayanaSabari

- 2025-12-17T10:05:51Z · @mimowo referenced in PR [#8255](https://github.com/kubernetes-sigs/kueue/pull/8255)

### 2025-12-17T13:45:41Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8296#issuecomment-3665428033)

The Trainjob admission webhook [requires the Trainjob to be suspended to modify the podTemplateOverrides](https://github.com/kubeflow/trainer/blob/eaa3d859d313824374badbf4c327802639b9fc40/pkg/runtime/framework/plugins/jobset/jobset.go#L167). This is why we first call the API server to update the podTemplateOverrides and then unsuspend the job.

I don't think doing just one API call is possible without Trainer modifications... I remember asking the maintainers about the reason.. let me open an issue in there

### 2025-12-17T13:51:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8296#issuecomment-3665450044)

Thank you for the context. It seems reasonable to me to discuss this more under Kubeflow issue.

- 2025-12-17T14:21:54Z · @kaisoz referenced in kubeflow/trainer issue [#3043](https://github.com/kubeflow/trainer/issues/3043)

### 2025-12-17T14:22:24Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8296#issuecomment-3665586106)

Issue in Trainer: https://github.com/kubeflow/trainer/issues/3043

### 2025-12-19T08:31:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8296#issuecomment-3674094780)

/priority important-soon

- 2025-12-19T08:32:00Z · @k8s-ci-robot labels: added `priority/important-soon`

### 2026-01-22T08:47:12Z · @NarayanaSabari commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8296#issuecomment-3783232737)

/assign

- 2026-01-22T08:47:15Z · @k8s-ci-robot assigned @NarayanaSabari
- 2026-01-24T05:30:07Z · @NarayanaSabari referenced in kubeflow/trainer PR [#3122](https://github.com/kubeflow/trainer/pull/3122)
- 2026-04-22T09:16:37Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8296#issuecomment-4295017176)
- 2026-04-22T09:16:39Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-22T09:26:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8296#issuecomment-4295072533)

/remove-lifecycle stale
cc @kaisoz any progress here?

- 2026-04-22T09:26:10Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-04-23T19:11:17Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8296#issuecomment-4307124342)

> /remove-lifecycle stale
> cc @kaisoz any progress here?

So I talked with @andreyvelich offline and given that the `podTemplateOverrides` API was replaced by the `RuntimePatches` API, we'll need to adjust the Trainer PR.

@NarayanaSabari since you are the author of that PR, would you have time to take care of this? I can review it as soon as it's ready ☺️. Otherwise I can draft a PR for next week

### 2026-04-25T09:50:09Z · @NarayanaSabari commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8296#issuecomment-4318675882)

Sounds good, I’ll take care of updating the PR to use the RuntimePatches API. I’ll have it ready by tomorrow EOD and will tag you for review once it’s up 👍

- 2026-04-30T06:06:52Z · @NarayanaSabari referenced in kubeflow/trainer PR [#3469](https://github.com/kubeflow/trainer/pull/3469)

### 2026-04-30T06:09:24Z · @NarayanaSabari commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8296#issuecomment-4350089096)

Quick status update - apologies for the delay past my earlier ETA.

PR is up on the Trainer side, ported to the new `RuntimePatches` API: kubeflow/trainer#3469.

Summary of what's in it:
- Relaxes `checkRuntimePatchesImmutability` to consult `oldObj.Spec.Suspend` instead of `newObj.Spec.Suspend`, mirroring the [k/k Job validation pattern](https://github.com/kubernetes/kubernetes/blob/86b66f6f333a/pkg/registry/batch/job/strategy.go#L191) - same approach as the closed #3122, just on the new API surface.
- The downstream JobSet activity check (`Active > 0`) is preserved, so updates while pods are running still fail.
- Split into 3 bisect-friendly commits (validation + unit test, new unit case for the atomic transition, integration test against envtest).
- Locally: `make fmt`/`vet` clean, full `make test-integration` passes (46/46).

Once the Trainer PR lands, follow-up on the Kueue side will collapse the two-step update at [`trainjob_controller.go#L305-L309`](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/jobs/trainjob/trainjob_controller.go#L305-L309) into a single atomic `client.Update`, which closes this issue.

cc @kaisoz @mimowo

### 2026-04-30T06:13:19Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8296#issuecomment-4350107200)

Thank you @NarayanaSabari for the status update and the PR 👍 Let me check that

EDIT: left review comments there.

### 2026-05-05T09:47:15Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8296#issuecomment-4378157319)

FYI we have already the TrainJob fix merged: https://github.com/kubeflow/trainer/pull/3469, and are waiting for the cherrypick to 2.2 branch: https://github.com/kubeflow/trainer/pull/3469 and patch release. Once we have that we can update Kueue.

### 2026-05-05T16:57:18Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8296#issuecomment-4381333341)

> FYI we have already the TrainJob fix merged: [kubeflow/trainer#3469](https://github.com/kubeflow/trainer/pull/3469), and are waiting for the cherrypick to 2.2 branch: [kubeflow/trainer#3469](https://github.com/kubeflow/trainer/pull/3469) and patch release. Once we have that we can update Kueue.

@mimowo The patch version release is not planned at this time. So, could we (Kueue) use 2.2 branch for a while?

### 2026-05-05T17:15:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8296#issuecomment-4381460865)

> @mimowo The patch version release is not planned at this time. So, could we (Kueue) use 2.2 branch for a while?

We could certainly use the branch for prototyping, but I'm not sure we can merge and release Kueue against branch build of TrainJob, because users of TrainJob (I assume) would use what is released, and that would not be compatible with the new runtime of Kueue.

### 2026-05-06T15:46:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8296#issuecomment-4389756156)

> > [@mimowo](https://github.com/mimowo) The patch version release is not planned at this time. So, could we (Kueue) use 2.2 branch for a while?
> 
> We could certainly use the branch for prototyping, but I'm not sure we can merge and release Kueue against branch build of TrainJob, because users of TrainJob (I assume) would use what is released, and that would not be compatible with the new runtime of Kueue.

Uhm, that's a good point, indeed. In that case, resolving this problem probably be delayed due to KF trainer release capabilities...

### 2026-05-06T21:50:01Z · @andreyvelich commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8296#issuecomment-4392444547)

If this is critical bug for Kueue to support Trainer v2.2, we can release patch version v2.2.1
Thoughts @astefanutti @tenzen-y @kaisoz ?

### 2026-05-07T21:55:01Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8296#issuecomment-4401477785)

> If this is critical bug for Kueue to support Trainer v2.2, we can release patch version v2.2.1 Thoughts [@astefanutti](https://github.com/astefanutti) [@tenzen-y](https://github.com/tenzen-y) [@kaisoz](https://github.com/kaisoz) ?

I don't think is that critical since the current implementation, although suboptimal, does the job, and there's a workaround for the race condition (please @mimowo correct me if I'm wrong)

- 2026-08-10T14:30:49Z · @kapil27 referenced in kubeflow/trainer issue [#3888](https://github.com/kubeflow/trainer/issues/3888)
- 2026-08-10T15:34:05Z · @kapil27 referenced in kubeflow/trainer PR [#3890](https://github.com/kubeflow/trainer/pull/3890)

### 2026-09-16T15:41:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8296#issuecomment-5700256482)

@kaisoz @andreyvelich we have a PR which makes now the Stop idempotent as the 2-request flow is tricky: https://github.com/kubernetes-sigs/kueue/pull/15652

Is this maybe already supported to suspend and edit nodeSelectors in one request? That could potentially simplify the PR.

- 2026-09-16T15:42:49Z · @mimowo referenced in PR [#15652](https://github.com/kubernetes-sigs/kueue/pull/15652)

### 2026-09-16T16:08:24Z · @henry3260 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8296#issuecomment-5700641996)

> [@kaisoz](https://github.com/kaisoz) [@andreyvelich](https://github.com/andreyvelich) we have a PR which makes now the Stop idempotent as the 2-request flow is tricky: [#15652](https://github.com/kubernetes-sigs/kueue/pull/15652)
> 
> Is this maybe already supported to suspend and edit nodeSelectors in one request? That could potentially simplify the PR.

IIUC Trainer already allows it: checkRuntimePatchesImmutability blocks the change
only when the TrainJob stays fully unsuspended before *and* after the update, and
the comment there says it exists precisely so "external controllers (e.g. Kueue)
update RuntimePatches and toggle spec.suspend in a single API request".

Two caveats though:

1. That relaxation landed in kubeflow/trainer#3469, so the earliest release with it
   is v2.2.1 — v2.2.0 only looks at the post-update state, which lets a stop
   (false -> true) through but rejects an unsuspend (true -> false). So a
   single-request start would need a Trainer minimum of v2.2.1 (related: #14819).

2. On the stop path the same check also rejects RuntimePatches changes while the
   child JobSet still has active pods. Clearing RuntimePatches requires the pods to
   be gone, and the only way to get them gone is to persist `suspend=true` first, so
   the two writes are separated by a real wait rather than a saveable round trip
   that's what the I`sActive() `guard in Stop is for. They only land in the same call
   once the TrainJob is already inactive.

   The start path has no such constraint, so that's where the redundant request
   actually is.

- 2026-12-15T17:00:10Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8296#issuecomment-7742929195)
- 2026-12-15T17:00:13Z · @kubernetes-prow labels: added `lifecycle/stale`
