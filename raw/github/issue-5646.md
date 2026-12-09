---
kind: issue
number: 5646
title: "Consider moving the global configuration from ConfigMap to a singleton CRD"
url: "https://github.com/kubernetes-sigs/kueue/issues/5646"
state: open
author: mimowo
author_association: MEMBER
created: 2025-06-13T16:45:09Z
updated: 2026-12-09T15:02:20Z
closed: null
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["kannon92", "mimowo", "tenzen-y"]
mentioned: ["alaypatel07", "dgrove-oss", "kannon92", "maysamacedo", "mwielgus", "mwysokin", "pannagarao", "rphillips", "sohankunkerkar", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 21
---

# Issue #5646: Consider moving the global configuration from ConfigMap to a singleton CRD

## Description

**What would you like to be added**:

Move the configuration from the configMap to a singleton CRD.

**Why is this needed**:

To improve admin experience for upgrading Kueue. Currently the configmap is a big text blob, so when an admin makes manual changes to the configuration, then they get overwritten by the new configuration provided by Kueue. If this was a CRD the changes affecting different names would merge using `kubectl apply --server-side`.

It would also allow us to write defaulting and validating rules using kubebuilder directives rather than code as currently.

**Completion requirements**:

I think this work requires a KEP due to its hidden complexity and potentially breaking changes. In particular, the KEP should
- research what other controllers do, what are the pros and cons of moving to CRD from the perspective of projects which completed the migration process.
- design the migration process from the currently used ConfigMap to CRD (likely following other projects which went this path)

Quick check this path was chosen by some k8s projects, such as:
- MetalLB, see [issue](https://github.com/metallb/metallb/issues/196), which even provides some tooling for it which we could consider using https://metallb.universe.tf/configuration/migration_to_crds/
- Argo CD, see [issue](https://github.com/argoproj/argo-cd/issues/5436)
We may also learn on Istio, cert-manager, or Linkerd which seem to follow the configuration pattern

## Timeline

- 2025-06-13T16:45:10Z · @mimowo labels: added `kind/feature`

### 2025-06-13T16:46:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5646#issuecomment-2970943390)

For consideration
cc @tenzen-y @mwielgus @mwysokin @dgrove-oss @kannon92 @alaypatel07

### 2025-06-13T16:54:09Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5646#issuecomment-2970960019)

We have done this for our openshift kueue operator work actually. 

https://github.com/openshift/kueue-operator/blob/release-1.0/pkg/apis/kueueoperator/v1/types.go.

Though I would ask if we should consider an operator..

cc @sohankunkerkar @MaysaMacedo

### 2025-06-13T17:15:55Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5646#issuecomment-2971005463)

This has a really subtle problem though where the config is needed to start the kueue controller manager to start processing the CRD.

config map contains information to start the controllers.

I think if the config map could be VAP or MAP than it would be possible to create this without having the kueue-controller-manager but not sure how complicated the defaulting logic gets.

- 2025-06-17T02:17:59Z · @mimowo referenced in PR [#5149](https://github.com/kubernetes-sigs/kueue/pull/5149)
- 2025-09-08T16:38:19Z · @mimowo referenced in issue [#5544](https://github.com/kubernetes-sigs/kueue/issues/5544)
- 2025-09-11T17:52:36Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5646#issuecomment-3282071007)
- 2025-09-11T17:52:38Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-10-11T18:38:43Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5646#issuecomment-3393578270)
- 2025-10-11T18:38:46Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-11-10T19:19:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5646#issuecomment-3513510670)
- 2025-11-10T19:19:13Z · @k8s-ci-robot closed this (not_planned)
- 2025-11-10T19:19:14Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5646#issuecomment-3513511164)

### 2025-11-10T19:33:08Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5646#issuecomment-3513554437)

/reopen

- 2025-11-10T19:33:13Z · @k8s-ci-robot reopened this
- 2025-11-10T19:33:14Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5646#issuecomment-3513554721)

### 2025-12-03T16:56:42Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5646#issuecomment-3607838551)

/remove-lifecycle rotten

- 2025-12-03T16:56:45Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2025-12-03T16:56:48Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5646#issuecomment-3607838952)

cc @rphillips

- 2026-03-03T17:17:38Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5646#issuecomment-3992458934)
- 2026-03-03T17:17:41Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-02T17:44:13Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5646#issuecomment-4179436846)
- 2026-04-02T17:44:16Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-05-02T18:38:38Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5646#issuecomment-4364473579)
- 2026-05-02T18:38:43Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5646#issuecomment-4364473727)
- 2026-05-02T18:38:43Z · @k8s-ci-robot closed this (not_planned)

### 2026-08-11T14:20:48Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5646#issuecomment-5254424010)

/remove-lifecycle rotten
/reopen

- 2026-08-11T14:20:54Z · @kubernetes-prow reopened this
- 2026-08-11T14:20:55Z · @kubernetes-prow (bot): @kannon92: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5646#issuecomment-5254425315)
- 2026-08-11T14:20:56Z · @kubernetes-prow labels: removed `lifecycle/rotten`
- 2026-08-11T14:21:22Z · @kannon92 referenced in issue [#14190](https://github.com/kubernetes-sigs/kueue/issues/14190)

### 2026-08-11T14:36:33Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5646#issuecomment-5254611951)

cc @sohankunkerkar @MaysaMacedo @PannagaRao

### 2026-08-11T14:38:41Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5646#issuecomment-5254638099)

I think this could help us phase away some of our operator work and put the configuration for these configs to a dedicated CRD.

- 2026-11-09T15:01:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5646#issuecomment-6743289738)
- 2026-11-09T15:01:51Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-12-09T15:02:15Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5646#issuecomment-7555324880)
- 2026-12-09T15:02:19Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
