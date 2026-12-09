---
kind: issue
number: 2750
title: "make MutatingWebhookConfiguration and ValidatingWebhookConfiguration names configurable"
url: "https://github.com/kubernetes-sigs/kueue/issues/2750"
state: closed
state_reason: not_planned
author: davidxia
author_association: CONTRIBUTOR
created: 2024-08-01T18:00:52Z
updated: 2025-06-27T22:38:54Z
closed: 2025-06-27T22:38:54Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["davidxia"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 8
---

# Issue #2750: make MutatingWebhookConfiguration and ValidatingWebhookConfiguration names configurable

## Description

**What would you like to be added**:

I'd like to use custom names for the MutatingWebhookConfiguration and ValidatingWebhookConfiguration.

**Why is this needed**:

Right now things like the webhook [Secret's name are configurable](https://github.com/kubernetes-sigs/kueue/blob/v0.8.0/site/content/en/docs/installation/_index.md#install-a-custom-configured-released-version). It would be nice to have configurable names for the MutatingWebhookConfiguration and ValidatingWebhookConfiguration too and via [helm params](https://github.com/kubernetes-sigs/kueue/blob/v0.8.0/charts/kueue/README.md#configuration).

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-08-01T18:00:52Z · @davidxia labels: added `kind/feature`
- 2024-08-01T19:48:15Z · @davidxia referenced in PR [#2751](https://github.com/kubernetes-sigs/kueue/pull/2751)
- 2024-10-30T18:54:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2750#issuecomment-2448090665)
- 2024-10-30T18:54:56Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-10-30T20:08:02Z · @davidxia commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2750#issuecomment-2448266777)

/remove-lifecycle stale

- 2024-10-30T20:08:04Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-01-28T20:10:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2750#issuecomment-2619961955)
- 2025-01-28T20:10:55Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-01-28T20:22:12Z · @davidxia commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2750#issuecomment-2619981989)

/remove-lifecycle stale

- 2025-01-28T20:22:14Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-04-28T21:17:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2750#issuecomment-2836706320)
- 2025-04-28T21:17:49Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-05-28T22:09:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/2750#issuecomment-2917727032)
- 2025-05-28T22:10:00Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-06-27T22:38:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/2750#issuecomment-3014510282)
- 2025-06-27T22:38:54Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/2750#issuecomment-3014510356)
- 2025-06-27T22:38:54Z · @k8s-ci-robot closed this (not_planned)
