---
kind: issue
number: 5610
title: "Guard Visibility APIService with VisibilityOnDemand feature gate"
url: "https://github.com/kubernetes-sigs/kueue/issues/5610"
state: closed
state_reason: not_planned
author: xiongzubiao
author_association: NONE
created: 2025-06-10T17:11:49Z
updated: 2026-06-21T20:14:27Z
closed: 2026-06-21T20:14:27Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["kannon92", "mimowo", "tenzen-y", "xiongzubiao"]
mentioned: ["mimowo", "xiongzubiao"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 19
---

# Issue #5610: Guard Visibility APIService with VisibilityOnDemand feature gate

## Description

**What would you like to be added**:

The Visibility APIService and its related objects should not be created when the VisibilityOnDemand feature gate is disabled.

**Why is this needed**:

It causes problems like https://github.com/kubernetes-sigs/kueue/issues/3943. Although it is documented:
```
If you disable the feature, you also need to remove the associated APIService from your cluster by doing kubectl delete APIService v1beta1.visibility.kueue.x-k8s.io.
```
It is more graceful to not ask user to manually remove it.

**Completion requirements**:

The Visibility APIService and its related objects are not created when the VisibilityOnDemand feature gate is disabled.

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-06-10T17:11:51Z · @xiongzubiao labels: added `kind/feature`

### 2025-06-10T18:55:04Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5610#issuecomment-2960294618)

Good idea! Though the implementation of this is tricky with our current setup..

### 2025-06-19T14:07:02Z · @xiongzubiao commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5610#issuecomment-2988231301)

I found that the guard existed before https://github.com/kubernetes-sigs/kueue/pull/3084. The guard removal is a side effect of enabling visibility be default.

I am not sure how to implement the guard for the manifest installation. But for the helm installation, I think the guard should be kept.

### 2025-06-20T06:35:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5610#issuecomment-2989952528)

> I am not sure how to implement the guard for the manifest installation. But for the helm installation, I think the guard should be kept.

Yes, I don't think this is possible for manifests, but for Helm it makes perfect sense to keep the guard to allow not installing it. 

Do you have any use-case for not installing VisibilityOnDemand? If so, I would be happy to support that change.

### 2025-06-20T07:05:08Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5610#issuecomment-2990050362)

> > I am not sure how to implement the guard for the manifest installation. But for the helm installation, I think the guard should be kept.
> 
> Yes, I don't think this is possible for manifests, but for Helm it makes perfect sense to keep the guard to allow not installing it.
> 
> Do you have any use-case for not installing VisibilityOnDemand? If so, I would be happy to support that change.

I am with @mimowo opinion. For kustomize users, they can easily exclude the VisibilityOndemand relarated manifests by kustomize delete patch. For Helm users, we might want to provide an exclusion way.

### 2025-06-23T16:08:34Z · @xiongzubiao commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5610#issuecomment-2997072220)

> Do you have any use-case for not installing VisibilityOnDemand? If so, I would be happy to support that change.

Yes, in my company Kueue is used as a middleware. The model presented to the end user is a simplified version of Kueue with some customization. So we prefer not enabling the VisibilityOnDemand feature, because it exposes internal constructs. We might end up with another API that is customized with our user-facing models and terminologies.

### 2025-06-23T16:17:29Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5610#issuecomment-2997097569)

> Do you have any use-case for not installing VisibilityOnDemand? If so, I would be happy to support that change.

We also disable this feature in our environments.

There are two reasons for us:

- APIService causes some contention with our own apiserver so there are concerns how to enable this safely.
- Secure ways to enable APIService. AFAIK it is using an Insecure settings which is a security risk for us.

### 2025-06-23T16:22:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5610#issuecomment-2997110136)

Interesting, so there are two things
1. I understand why you dont't want to expose the visibility API to end users, but can't you just ignore it or prohibit by RBAC?
2. If there are good reasons to disable it (other than bugs) then we need another mechanism for disabling than feature gate, because feature gates are only temporary by design when they get graduated to GA

### 2025-06-23T16:44:58Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5610#issuecomment-2997175129)

> I understand why you dont't want to expose the visibility API to end users, but can't you just ignore it or prohibit by RBAC?

Our issue is the deployment of the APIService in some environments is not allowed. Specially if the control plane is managed. We don't want user workloads interfering with priority of APIServer requests at all.

Also: https://github.com/kubernetes-sigs/kueue/issues/4433

The lack of time to investigate proper handling of Auth was the reason why we disabled it at first.

I agree. I think a proper configuration that disables this without relying on feature gate is important.

Config Knob:
- Controls deploying APIService, service, and visbility metrics.
- Controls starting the controller

- 2025-07-24T14:33:09Z · @kannon92 referenced in issue [#6152](https://github.com/kubernetes-sigs/kueue/issues/6152)
- 2025-09-21T17:25:49Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5610#issuecomment-3316136992)
- 2025-09-21T17:25:50Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-23T13:14:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5610#issuecomment-3323970956)

/remove-lifecycle stale

It looks like this is still valid enhancement request.

- 2025-09-23T13:14:22Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-12-22T13:44:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5610#issuecomment-3682143176)
- 2025-12-22T13:44:09Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-21T14:33:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5610#issuecomment-3778452100)
- 2026-01-21T14:33:37Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-01-21T15:54:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5610#issuecomment-3779092420)

/remove-lifecycle rotten

- 2026-01-21T15:54:16Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2026-01-21T16:05:13Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5610#issuecomment-3779196502)

TBH with https://github.com/kubernetes-sigs/kueue/issues/4433 implemented we have no reason to disable this anymore.

@xiongzubiao could you check if you still need to disable this feature?

Ideally we can enhance this so that it is useful for your use case.

### 2026-01-22T18:40:37Z · @xiongzubiao commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5610#issuecomment-3786075237)

> TBH with [#4433](https://github.com/kubernetes-sigs/kueue/issues/4433) implemented we have no reason to disable this anymore.
> 
> [@xiongzubiao](https://github.com/xiongzubiao) could you check if you still need to disable this feature?
> 
> Ideally we can enhance this so that it is useful for your use case.

Yes we are still disabling VisibilityOnDemand feature gate because of the reason I described at https://github.com/kubernetes-sigs/kueue/issues/5610#issuecomment-2997072220.

- 2026-04-22T19:26:37Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5610#issuecomment-4299318471)
- 2026-04-22T19:26:40Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-05-22T19:39:41Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5610#issuecomment-4522196253)
- 2026-05-22T19:39:44Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-06-21T20:14:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5610#issuecomment-4763166435)
- 2026-06-21T20:14:27Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5610#issuecomment-4763166691)
- 2026-06-21T20:14:27Z · @kubernetes-prow closed this (not_planned)
