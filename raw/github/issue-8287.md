---
kind: issue
number: 8287
title: "TrainJob integration: eliminate the post-processing code for Trainer helpers to handle numNodes correctly"
url: "https://github.com/kubernetes-sigs/kueue/issues/8287"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-12-17T08:03:11Z
updated: 2026-09-03T15:40:31Z
closed: 2026-09-03T15:40:31Z
labels: ["good first issue", "help wanted", "priority/important-soon", "kind/cleanup"]
milestone: null
assignees: ["kaisoz", "NarayanaSabari", "SatishChoudhary642"]
participants: ["andreyvelich", "kaisoz", "mimowo", "NarayanaSabari", "SatishChoudhary642"]
mentioned: ["andreyvelich", "h0pers", "kaisoz", "mimowo", "narayanasabari", "satishchoudhary642", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [15129]
reactions: 0
comments: 26
---

# Issue #8287: TrainJob integration: eliminate the post-processing code for Trainer helpers to handle numNodes correctly

## Description

**What would you like to be cleaned**:

I would like to eliminate the special handling of numNodes inside Kueue code: https://github.com/kubernetes-sigs/kueue/pull/8135/changes#diff-eb30173c6ca84a779cd005d1c147a311b18a077bd35205dc64942fd824ffb3e4R181-R187

**Why is this needed**:

I think the correct numbers of Pods (and PodSets)  should already be returned by Kubeflow helpers. Other projects using the helpers will need to do the same

## Timeline

- 2025-12-17T08:03:12Z · @mimowo labels: added `kind/cleanup`

### 2025-12-17T08:04:44Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8287#issuecomment-3664138943)

cc @kaisoz @NarayanaSabari ptal. Feel free to collab on this. It also will require an issue in Kubeflow I think, opened: https://github.com/kubeflow/trainer/issues/3042

- 2025-12-17T08:07:53Z · @mimowo referenced in kubeflow/trainer issue [#3042](https://github.com/kubeflow/trainer/issues/3042)
- 2025-12-17T08:11:26Z · @mimowo changed the title from "TrainJob integration:"

### 2025-12-17T08:11:39Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8287#issuecomment-3664160139)

cc @tenzen-y @andreyvelich

### 2025-12-17T13:48:39Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8287#issuecomment-3665439232)

> cc [@kaisoz](https://github.com/kaisoz) [@NarayanaSabari](https://github.com/NarayanaSabari) ptal. Feel free to collab on this. It also will require an issue in Kubeflow I think, opened: [kubeflow/trainer#3042](https://github.com/kubeflow/trainer/issues/3042)

Sorry for not following this up earlier as I said I would. I'll chime in in the Trainer issue

### 2025-12-19T09:28:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8287#issuecomment-3674274926)

/priority important-soon

- 2025-12-19T09:28:19Z · @k8s-ci-robot labels: added `priority/important-soon`

### 2025-12-24T10:36:38Z · @NarayanaSabari commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8287#issuecomment-3689391731)

/assign

- 2025-12-24T10:36:40Z · @k8s-ci-robot assigned @NarayanaSabari
- 2025-12-24T11:02:46Z · @NarayanaSabari referenced in kubeflow/trainer PR [#3057](https://github.com/kubeflow/trainer/pull/3057)
- 2026-03-24T10:57:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8287#issuecomment-4117263824)
- 2026-03-24T10:57:25Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-07T21:12:03Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8287#issuecomment-4202234591)

/remove-lifecycle stale

- 2026-04-07T21:12:07Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-06-25T16:04:26Z · @h0pers referenced in kubeflow/trainer PR [#3651](https://github.com/kubeflow/trainer/pull/3651)
- 2026-07-06T21:32:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8287#issuecomment-4897808825)
- 2026-07-06T21:33:00Z · @kubernetes-prow labels: added `lifecycle/stale`

### 2026-07-13T13:56:53Z · @andreyvelich commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8287#issuecomment-4958721696)

We have this PR which should address this problem: https://github.com/kubeflow/trainer/pull/3651
Appreciate your feedback on the approach!

### 2026-07-22T17:21:36Z · @andreyvelich commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8287#issuecomment-5049264847)

Given that this PR is merged, we can refactor Kueue integration to eliminate post-processing code: https://github.com/kubeflow/trainer/pull/3651
cc @kaisoz @h0pers

### 2026-07-22T17:22:12Z · @andreyvelich commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8287#issuecomment-5049270589)

/remove-lifecycle stale
/good-first-issue

- 2026-07-22T17:22:14Z · @kubernetes-prow (bot): @andreyvelich: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there… · [link](https://github.com/kubernetes-sigs/kueue/issues/8287#issuecomment-5049271008)
- 2026-07-22T17:22:14Z · @kubernetes-prow labels: added `good first issue`, `help wanted`; removed `lifecycle/stale`

### 2026-08-12T03:26:38Z · @SatishChoudhary642 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8287#issuecomment-5261913621)

/assign

- 2026-08-12T03:26:41Z · @kubernetes-prow assigned @SatishChoudhary642

### 2026-08-12T08:04:24Z · @SatishChoudhary642 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8287#issuecomment-5264017418)

Hi @mimowo @andreyvelich, I'd like to take this on.

Traced how the fix in kubeflow/trainer#3651 reaches Kueue: SyncParallelCount only runs via the framework's RunComponentBuilderPlugins path, but Kueue's getChildJobSet() calls NewBuilder().Trainer().Build() directly, bypassing that path entirely. Confirmed empirically too deleting Kueue's manual loop and running TestReconciler fails the .Spec.Trainer.NumNodes case, so the sync logic genuinely never reaches Kueue's path.

Planning to have Kueue explicitly call SyncParallelCount as part of getChildJobSet() instead of keeping the hand-rolled loop, matching the framework's intended flow.

Will comment here if I get stuck.
Or do you have discord ?

### 2026-08-12T16:32:49Z · @andreyvelich commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8287#issuecomment-5269590957)

Thank you for your help @SatishChoudhary642!
Please take a look at the latest PR where we introduce `PreComponentBuilder` phase: https://github.com/kubeflow/trainer/pull/3889
It has the `SyncParallelCount()` step now.

That should allow you to construct an appropriate Info object which contains the JobSet template needed for Kueue.

You can reach out to us on CNCF Slack: [#kubeflow-trainer](https://cloud-native.slack.com/archives/C0742LDFZ4K)

cc @kaisoz

### 2026-08-12T18:04:12Z · @SatishChoudhary642 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8287#issuecomment-5270685684)

Thanks for the pointer to kubeflow/trainer#3889!

Updated plan: bump Kueue's dependency to trainer v2.4 (once released), then delete the manual loop in getChildJobSet() 
RuntimeInfo() will call PreBuildSync() automatically and return an already-correct Info object. 

Will follow up here when v2.4 is out.

### 2026-08-12T18:17:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8287#issuecomment-5270909791)

Thank you for making progress on this one 👍

### 2026-08-12T18:55:24Z · @andreyvelich commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8287#issuecomment-5271350457)

>Updated plan: bump Kueue's dependency to trainer v2.4 (once released), then delete the manual loop in getChildJobSet()
RuntimeInfo() will call PreBuildSync() automatically and return an already-correct Info object.

Sounds good, in the meantime @SatishChoudhary642 you can bump the dependency to the master branch of `kubeflow/trainer`, so your PR is ready for review.

### 2026-08-15T10:18:37Z · @SatishChoudhary642 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8287#issuecomment-5301783570)

Started working on the dependency bump

- 2026-08-15T11:05:15Z · @tenzen-y referenced in issue [#14479](https://github.com/kubernetes-sigs/kueue/issues/14479)
- 2026-08-15T11:43:30Z · @SatishChoudhary642 referenced in PR [#14495](https://github.com/kubernetes-sigs/kueue/pull/14495)

### 2026-08-15T15:01:55Z · @SatishChoudhary642 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8287#issuecomment-5302804766)

It's not good first time issue lol, 
Until someone bump the dependency I give up on this one till then, lol

### 2026-08-26T14:44:19Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8287#issuecomment-5427021277)

Sorry for not chiming in earlier

@SatishChoudhary642 I agree with you, this one might be a bit intimidating since it needs some controller-side changes. Would you be OK with me taking it over? Thanks for picking it up in the first place!

cc @andreyvelich @mimowo

### 2026-08-26T16:46:11Z · @SatishChoudhary642 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8287#issuecomment-5428241309)

Thanks @kaisoz! Happy to hand it over :)

### 2026-08-26T16:51:04Z · @andreyvelich commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8287#issuecomment-5428294824)

/assign @kaisoz

- 2026-08-26T16:51:07Z · @kubernetes-prow assigned @kaisoz

### 2026-08-31T16:32:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8287#issuecomment-5481340430)

Hi folks, what is the status here? I'm asking because the history looks rather messy. IIUC https://github.com/kubernetes-sigs/kueue/pull/14504 was merged so we already use the new code which allows to finalize the fix?

Actually, I'm even concerned that since we bumped the dependency and didn't remove the workaround now we might be overcounting the quota, wdyt?

cc @kaisoz @SatishChoudhary642

### 2026-08-31T19:31:19Z · @SatishChoudhary642 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8287#issuecomment-5483434836)

Hi @mimowo, #14504 upgraded trainer to v2.3.0 but it still uses the old code (RuntimeInfo() doesn't call SyncParallelCount), so the manual loop is still the only thing setting Parallelism/Completions on Kueue's path  and no double counting. Removing it now would actually break numNodes. The fix needs trainer v2.4 which will contain the new code. 
As far as I can tell, we can't do anything until v2.4 is released.

Fix is really simple just delete few lines once we get new trainer code.

### 2026-09-03T08:07:43Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8287#issuecomment-5522616672)

@SatishChoudhary642 

Fortunately, `SyncParallelCount` is callable in `v2.3.0`. It is part of the [ComponentBuilderPlugin](https://github.com/kubeflow/trainer/blob/658725bdae5c7e3a0854d93ac6ff492e109a22ab/pkg/runtime/framework/interface.go#L62) interface  which the `Jobset` implements, so we just need to call it instead of doing the loop.  Then when we move to `v2.4.0` we just need to delete the code.

I've tested this locally and tests pass. I'll push a PR shortly

cc @mimowo

- 2026-09-03T15:08:36Z · @kaisoz referenced in PR [#15129](https://github.com/kubernetes-sigs/kueue/pull/15129)
- 2026-09-03T15:40:31Z · @kubernetes-prow closed this (completed)
