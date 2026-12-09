---
kind: issue
number: 3878
title: "Documentation page on using Kueue to run Notebook"
url: "https://github.com/kubernetes-sigs/kueue/issues/3878"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-12-18T06:17:43Z
updated: 2026-07-20T16:48:38Z
closed: 2026-07-20T16:48:38Z
labels: ["kind/documentation"]
milestone: null
assignees: []
participants: ["andreyvelich", "jrleslie", "kannon92", "MichalZylinski", "mimowo", "tenzen-y", "varshaprasad96"]
mentioned: ["andreyvelich", "andyatmiami", "christian-heusel", "kannon92", "michalzylinski", "mimowo", "tenzen-y", "thesuperzapper", "varshaprasad96", "xiongzubiao"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 32
---

# Issue #3878: Documentation page on using Kueue to run Notebook

## Description

**What would you like to be added**:

A documentation page under https://kueue.sigs.k8s.io/docs/tasks/run/ showing how to use Kueue to run Kubeflow Notebook.

Then we should also update the main README and reference the page from the "Features overview / Integrations" point.

This is a follow up to https://github.com/kubernetes-sigs/kueue/issues/3352

**Why is this needed**:

To showcase Kueue is supporting the running of Notebook. To guide users how to do it.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-12-18T06:17:43Z · @mimowo labels: added `kind/feature`
- 2024-12-18T06:18:50Z · @mimowo referenced in issue [#3352](https://github.com/kubernetes-sigs/kueue/issues/3352)

### 2024-12-18T06:19:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-2550450875)

cc @xiongzubiao  @varshaprasad96 @tenzen-y

- 2025-01-15T10:58:24Z · @mimowo referenced in PR [#3897](https://github.com/kubernetes-sigs/kueue/pull/3897)

### 2025-01-29T20:51:21Z · @varshaprasad96 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-2622821051)

Since the "kueue. x-k8s. io/ queue-name" label is not being added by the notebook-controller to STS, the notebook integration is not working out of the box.

Just tested it out, and looks like a small update in NB controller is needed.

I'll create a PR with NB controller to add NB CR labels to SS, and once it is done can create a doc PR in here.

### 2025-01-30T06:30:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-2623625585)

Awesome, thanks!

- 2025-02-03T18:20:30Z · @varshaprasad96 referenced in kubeflow/kubeflow PR [#7674](https://github.com/kubeflow/kubeflow/pull/7674)

### 2025-02-05T13:32:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-2636865133)

/kind documentation
/remove-kind feature

- 2025-02-05T13:32:08Z · @k8s-ci-robot labels: added `kind/documentation`; removed `kind/feature`
- 2025-05-06T14:19:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-2854756355)
- 2025-05-06T14:19:19Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-07T15:03:53Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-2858957850)

/remove-lifecycle stale

- 2025-05-07T15:03:55Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-07-09T11:27:06Z · @jiridanek referenced in opendatahub-io/kubeflow PR [#646](https://github.com/opendatahub-io/kubeflow/pull/646)

### 2025-08-03T17:57:05Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-3148602311)

This is still relevant.

### 2025-09-09T16:15:06Z · @jrleslie commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-3271404313)

hi @varshaprasad96 @kannon92 - we're interested in the notebooks integration, but trying to understand where it stands. Does this integration work today or does the https://github.com/kubeflow/kubeflow/pull/7674 PR still need to be merged?

- 2025-12-08T17:03:31Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-3628061305)
- 2025-12-08T17:03:33Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-12-08T17:08:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-3628086860)

/remove-lifecycle stale

- 2025-12-08T17:08:43Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-12-08T17:46:15Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-3628257138)

> hi [@varshaprasad96](https://github.com/varshaprasad96) [@kannon92](https://github.com/kannon92) - we're interested in the notebooks integration, but trying to understand where it stands. Does this integration work today or does the [kubeflow/kubeflow#7674](https://github.com/kubeflow/kubeflow/pull/7674) PR still need to be merged?

Sad. It seems that still needs to merge. I'll open that up.

Opened up https://github.com/kubeflow/notebooks/pull/788.

- 2025-12-08T17:50:59Z · @kannon92 referenced in kubeflow/notebooks PR [#788](https://github.com/kubeflow/notebooks/pull/788)
- 2026-03-08T18:38:43Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-4019750718)
- 2026-03-08T18:38:45Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-07T18:47:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-4201430500)
- 2026-04-07T18:47:24Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-05-07T19:42:42Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-4400507568)
- 2026-05-07T19:42:47Z · @k8s-ci-robot closed this (not_planned)
- 2026-05-07T19:42:48Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-4400508354)

### 2026-05-07T19:44:45Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-4400523034)

/remove-lifecycle rotten
/reopen

- 2026-05-07T19:44:51Z · @k8s-ci-robot reopened this
- 2026-05-07T19:44:52Z · @k8s-ci-robot (bot): @kannon92: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-4400523796)
- 2026-05-07T19:44:53Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2026-07-20T12:42:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-5022348148)

@kannon92 @varshaprasad96 what is the status here? Is this working and just lacking documentation (as I initially thought), or there is more to do?

### 2026-07-20T13:00:24Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-5022511608)

It doesn't work. Kubeflow notebooks v1 doesn't propagate the labels to the statefulset. I proposed https://github.com/kubeflow/notebooks/pull/788 to fix it but the community isn't really trying to fix v1 api for notebooks right now.

We have a fork of this for Openshift where the patch did land. There is work to add a proper Kueue integration for notebooks v2.

### 2026-07-20T13:11:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-5022615414)

Should we talk to mainainers to move forward with https://github.com/kubeflow/notebooks/pull/788 ? I don't see any comments like "not a good idea", it rather looks like it slipped the maintainer's attention. Should we maybe re-open and ping maintainers on slack?

### 2026-07-20T13:14:07Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-5022643961)

> Should we talk to mainainers to move forward with [kubeflow/notebooks#788](https://github.com/kubeflow/notebooks/pull/788) ? I don't see any comments like "not a good idea", it rather looks like it slipped the maintainer's attention. Should we maybe re-open and ping maintainers on slack?

I've had some conversations via slack and there are concerns merging this integration as its a new feature for v1.

### 2026-07-20T13:15:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-5022657555)

> I've had some conversations via slack and there are concerns merging this integration as its a new feature for v1.

Could we mitigate the concerns by some additional API to drive the copying, or FG? For example the labels are copied are only if the StatefulSet has an annotation "kubeflow/copy-labels".

### 2026-07-20T13:18:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-5022692307)

Who was this discussed with specifically, @andreyvelich ? Surely doing the PR unconditionally as currently may be not best, but I'm sure there should be ways to do this as opt-in, for example by the "kubeflow/copy-labels" annotation.

### 2026-07-20T15:27:58Z · @andreyvelich commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-5023998743)

Notebooks WG is focusing on V2 version right now.
We need @christian-heusel @thesuperzapper @andyatmiami to prioritize integration with Kueue as part of the next release.

### 2026-07-20T15:41:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-5024133038)

I see so the main problem is that notebook V1 is no longer maintained, right?

### 2026-07-20T15:42:48Z · @andreyvelich commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-5024147787)

Yes, as far as I know, the Notebooks v1 is deprecated and be removed in the future versions.

### 2026-07-20T15:45:39Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-5024175277)

But notebooks v2 is not yet out either. Its not a great situation imo.

### 2026-07-20T15:46:39Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-5024185068)

@mimowo are you asking because you have customer demand for notebooks? Or just want to check status of this ticket?

### 2026-07-20T15:46:44Z · @andreyvelich commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-5024185873)

I let maintainers to comment here, but previously they target GA right before the KubeCon NA 2026.

### 2026-07-20T15:52:43Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-5024242599)

Actually, I was asked about the status by our PM @MichalZylinski (might be user request or backlog cleanup). I will let Michal clearify.

### 2026-07-20T16:39:02Z · @MichalZylinski commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-5024691662)

Yes, I'm currently cleaning our docs backlog and this one is one of the oldest tasks remaining.

### 2026-07-20T16:48:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3878#issuecomment-5024779512)

In that case I think it is safe to close - it does not work, and will not work because Notebook v1 is no longer maintained.

- 2026-07-20T16:48:38Z · @mimowo closed this (completed)
- 2026-08-24T23:15:13Z · @christian-heusel referenced in kubeflow/notebooks PR [#1351](https://github.com/kubeflow/notebooks/pull/1351)
