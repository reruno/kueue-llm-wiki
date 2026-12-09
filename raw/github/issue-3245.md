---
kind: issue
number: 3245
title: "Add timeout mechanism to ProvisioningRequest controller"
url: "https://github.com/kubernetes-sigs/kueue/issues/3245"
state: closed
state_reason: not_planned
author: "PBundyra"
author_association: MEMBER
created: 2024-10-16T15:03:50Z
updated: 2026-02-20T13:30:20Z
closed: 2026-02-20T13:30:19Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["fg91", "PBundyra"]
mentioned: ["fg91"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 13
---

# Issue #3245: Add timeout mechanism to ProvisioningRequest controller

## Description

**What would you like to be added**:
Add mechanism to ProvisioningRequest controller that would allow user to cap the time ClusterAutoscaler spends on retrying ProvisioningRequest

**Why is this needed**:

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-10-16T15:03:50Z · @PBundyra labels: added `kind/feature`
- 2024-10-16T15:05:17Z · @PBundyra referenced in PR [#3246](https://github.com/kubernetes-sigs/kueue/pull/3246)
- 2025-01-14T15:33:08Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3245#issuecomment-2590259870)
- 2025-01-14T15:33:12Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-01-14T15:46:37Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3245#issuecomment-2590299765)

/remove-lifecycle stale

- 2025-01-14T15:46:40Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-03-18T09:15:17Z · @fg91 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3245#issuecomment-2732243656)

This would be a really helpful feature. Sometimes provisioning requests are accepted but then not provisioned for more than a day. Manually deleting and restarting the workload often leads to almost instant scheduling. It would be good if kueue had a timeout for the provisioning request after which it creates a new prov req attempt.

### 2025-03-18T10:53:44Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3245#issuecomment-2732680396)

Thanks for feedback @fg91!
If you wanted to limit time CA spends on retrying ProvisioningRequest completely, you can configure Kueue to use `noRetry` parameter https://github.com/kubernetes/autoscaler/pull/7496
This way, CA processes a ProvisioningRequest only once, and marks it as failed if it cannot succeed immediately. Then retry on Kueue happens with respect to the `.retryStrategy` config https://kueue.sigs.k8s.io/docs/admission-check-controllers/provisioning/#provisioningrequestconfig

- 2025-06-16T11:49:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3245#issuecomment-2976249429)
- 2025-06-16T11:49:21Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-16T13:37:10Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3245#issuecomment-2976695925)

/remove-lifecycle stale

- 2025-06-16T13:37:12Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-06-25T10:21:21Z · @fg91 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3245#issuecomment-3004237228)

> Thanks for feedback [@fg91](https://github.com/fg91)! If you wanted to limit time CA spends on retrying ProvisioningRequest completely, you can configure Kueue to use `noRetry` parameter [kubernetes/autoscaler#7496](https://github.com/kubernetes/autoscaler/pull/7496) This way, CA processes a ProvisioningRequest only once, and marks it as failed if it cannot succeed immediately. Then retry on Kueue happens with respect to the `.retryStrategy` config https://kueue.sigs.k8s.io/docs/admission-check-controllers/provisioning/#provisioningrequestconfig

Thanks for the suggestion!
I'm not looking for a way to cap the time CA spends on retrying provisioning requests *that fail* but rather configure how long to wait for provisioning after the provisioning request has been accepted before considering the request failed. (In order to then retry a new request.)

I sometimes see requests that are accepted but aren't provisioned in > 2 days. If I manually delete the workload and retry, they typically are accepted and provisioned immediately. This happens seldomly but it does happen often enough for me to wish there was a mechanism in Kueue to handle these cases.

- 2025-09-23T10:36:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3245#issuecomment-3323426246)
- 2025-09-23T10:36:54Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-23T10:44:28Z · @fg91 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3245#issuecomment-3323457594)

/remove-lifecycle stale

- 2025-09-23T10:44:31Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-12-22T11:44:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3245#issuecomment-3681713776)
- 2025-12-22T11:44:08Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-21T12:33:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3245#issuecomment-3777888253)
- 2026-01-21T12:33:37Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-02-20T13:30:13Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3245#issuecomment-3934628408)
- 2026-02-20T13:30:19Z · @k8s-ci-robot closed this (not_planned)
- 2026-02-20T13:30:20Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3245#issuecomment-3934629543)
