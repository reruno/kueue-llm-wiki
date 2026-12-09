---
kind: issue
number: 5699
title: "Helm: Investigate a way to mitigate CRD API version upgrading pains"
url: "https://github.com/kubernetes-sigs/kueue/issues/5699"
state: closed
state_reason: not_planned
author: "tenzen-y"
author_association: MEMBER
created: 2025-06-20T14:32:45Z
updated: 2026-07-15T20:55:47Z
closed: 2026-07-15T20:55:46Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["kannon92", "mimowo", "tenzen-y"]
mentioned: ["dgrove-oss", "kannon92", "mimowo", "mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 18
---

# Issue #5699: Helm: Investigate a way to mitigate CRD API version upgrading pains

## Description

**What would you like to be added**:

We would like to investigate a way to mitigate the painful Kueue version upgrading for Helm installation.
The possible way is the [Helm hook](https://helm.sh/docs/topics/charts_hooks/).

When we decide to go with Helm hook, we need to decide / investigate the following:

1. Investigate which hooks (https://helm.sh/docs/topics/charts_hooks/#the-available-hooks) can resolve the CRD version replacing problems
2. How long will we maintain the hook? e.g., during a minor version or more

**Why is this needed**:

Currently, we occasionally provide the manual CRD version upgrading steps in the following:

https://github.com/kubernetes-sigs/kueue/releases/tag/v0.9.0

This could work well for kustomize / kubectl installation users. However, this does not work well for the admins who manage Kueue manifests by Helm.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-06-20T14:32:46Z · @tenzen-y labels: added `kind/feature`

### 2025-06-20T14:33:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5699#issuecomment-2991849515)

cc @mimowo @mwysokin

- 2025-06-20T14:33:11Z · @tenzen-y referenced in PR [#5595](https://github.com/kubernetes-sigs/kueue/pull/5595)

### 2025-06-20T15:12:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5699#issuecomment-2991984280)

cc @kannon92 @dgrove-oss I know folks you don't install any Alpha version CRDs in your clusters, per [here](https://github.com/openshift/kueue-operator/blob/b93614cc971d89fe631e6a6244a416af1c72ec5b/pkg/operator/target_config_reconciler.go#L838), but maybe you would be interested in the Helm-managed deployment when the upgrade is automated, or maybe you have some other reasons why you think this would not work well.

### 2025-06-20T15:14:59Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5699#issuecomment-2991994241)

I'd love it if we could use Helm in my organization but its not yet supported in OLM.

:(

### 2025-06-20T15:17:14Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5699#issuecomment-2992003878)

Does Kubernetes guarantee this for alpha? To me, alpha can be rough and breaking without warning. Putting a requirement on upgradability for alpha -> beta is giving conflicting statement here.

I would prefer efforts on upgradability of beta apis from release to release. And especially making sure beta -> v1 APIs are always valid.

### 2025-06-20T15:19:53Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5699#issuecomment-2992015249)

> I would prefer efforts on upgradability of beta apis from release to release. And especially making sure beta -> v1 APIs are always valid.

This and beta promotion (beta1 -> beta2) must always be guaranteed by conversion webhooks.
And, we are planning that.

### 2025-06-20T15:27:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5699#issuecomment-2992040218)

> Does Kubernetes guarantee this for alpha? To me, alpha can be rough and breaking without warning. Putting a requirement on upgradability for alpha -> beta is giving conflicting statement here.

We are free to drop Alpha APIs at any point, or break them.

However, in case of promotion alpha -> beta, as in case of 0.9.0, the promotion prevented upgrade even for users who don't use MK.

- 2025-09-18T15:53:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5699#issuecomment-3308263742)
- 2025-09-18T15:53:50Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-18T15:59:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5699#issuecomment-3308293508)

/remove-lifecycle stale

- 2025-09-18T15:59:58Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-12-17T16:43:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5699#issuecomment-3666209840)
- 2025-12-17T16:43:08Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-16T17:38:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5699#issuecomment-3761108402)
- 2026-01-16T17:38:19Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-02-15T18:36:44Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5699#issuecomment-3904968567)
- 2026-02-15T18:36:49Z · @k8s-ci-robot closed this (not_planned)
- 2026-02-15T18:36:50Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5699#issuecomment-3904968728)

### 2026-02-15T19:58:17Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5699#issuecomment-3905083649)

/reopen
/remove-lifecycle rotten

- 2026-02-15T19:58:21Z · @k8s-ci-robot reopened this
- 2026-02-15T19:58:22Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5699#issuecomment-3905083738)
- 2026-02-15T19:58:22Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-05-16T20:06:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5699#issuecomment-4467970387)
- 2026-05-16T20:06:19Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-06-15T20:50:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5699#issuecomment-4712319991)
- 2026-06-15T20:50:23Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-07-15T20:55:41Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5699#issuecomment-4985195065)
- 2026-07-15T20:55:46Z · @kubernetes-prow closed this (not_planned)
- 2026-07-15T20:55:47Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5699#issuecomment-4985195865)
