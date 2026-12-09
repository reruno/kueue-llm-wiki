---
kind: issue
number: 3199
title: "[RayCluster] Using the new Suspending / Suspended conditions in RayCluster to ensure the atomicity of the suspend operation"
url: "https://github.com/kubernetes-sigs/kueue/issues/3199"
state: closed
state_reason: not_planned
author: "kevin85421"
author_association: MEMBER
created: 2024-10-08T18:42:48Z
updated: 2025-12-13T08:45:13Z
closed: 2025-12-13T08:45:12Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["alculquicondor", "kevin85421", "mszadkow", "rueian", "tenzen-y"]
mentioned: ["alculquicondor", "andrewsykim", "astefanutti", "kevin85421", "mimowo", "mszadkow", "rueian", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 32
---

# Issue #3199: [RayCluster] Using the new Suspending / Suspended conditions in RayCluster to ensure the atomicity of the suspend operation

## Description

@rueian introduced two conditions, `Suspending` and `Suspended`, in the RayCluster CRD in [this PR](https://github.com/ray-project/kuberay/pull/2403), and the field `.Status.State = rayv1.Suspended` will be deprecated in the long term.

With the new conditions, if `spec.suspend` is set to true, KubeRay will first set the `Suspending` condition to true and then begin deleting Pods. If the user sets `spec.suspend` back to false before all Pods are deleted, KubeRay will still wait for all Pods to be deleted, set the `Suspended` condition to true and `Suspending` to false, and then set `Suspended` to false and recreate the Pods.

Without these two conditions, the behavior of setting `spec.suspend` back to false during the suspension process is undefined.

If Kueue maintainers don't have enough bandwidth, @rueian is happy to help.

## Timeline

- 2024-10-08T18:42:48Z · @kevin85421 labels: added `kind/support`

### 2024-10-08T18:43:33Z · @kevin85421 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-2400573014)

cc @andrewsykim @alculquicondor @astefanutti

### 2024-10-08T18:46:46Z · @rueian commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-2400578897)

Thank you @kevin85421 for mentioning me. I am happy to help!

### 2024-10-08T18:48:12Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-2400581535)

This is great. It can help us know if there are still running Pods after we have set the suspend field.

cc @mimowo 

We are pretty packed, so we would appreciate the help in the kueue repo to use these conditions.

### 2024-10-08T19:56:43Z · @kevin85421 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-2400707723)

Hi @alculquicondor, would you mind providing some guidance on the compatibility between Kueue and KubeRay? For example, which KubeRay versions will be supported by the next Kueue release?

### 2024-10-08T20:03:20Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-2400719521)

We are happy to support the latest released version. However, older versions currently supported should ideally remain supported.

We use the v1 API right now, so hopefully the first version to introduce v1 should remain supported.

IIUC, this can be done, by simply defaulting to the existing implementation if none of the new conditions exist.

### 2024-10-08T21:25:17Z · @kevin85421 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-2400849577)

Yeah, it is not hard to support the multiple KubeRay versions.

### 2024-10-09T14:01:12Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-2402436367)

@kevin85421 @rueian Do you know which version KubeRay started to support the new "Suspending" condition?

### 2024-10-09T15:31:08Z · @rueian commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-2402663714)

Hi @tenzen-y, I think it will be released in the next version. v1.2.3 I hope.

### 2024-10-09T17:15:26Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-2402875342)

> Hi @tenzen-y, I think it will be released in the next version. v1.2.3 I hope.

Thanks for letting me know. So, the KubeRay will release the new condition in the next patch version.
If you can contribute to Kueue, I would appreciate it.

### 2024-10-09T18:14:05Z · @kevin85421 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-2402977457)

I think the next release should be v1.3.0.

### 2024-10-11T12:56:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-2407358734)

> I think the next release should be v1.3.0.

@kevin85421 Thank you for letting us know. Do you have candidates for the v1.3.0 like this month or next month?

### 2024-10-11T17:34:22Z · @kevin85421 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-2407855018)

> Do you have candidates for the v1.3.0 like this month or next month?

Maybe next month.

### 2024-10-11T17:36:59Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-2407858959)

> > Do you have candidates for the v1.3.0 like this month or next month?
> 
> Maybe next month.

Thanks, in that case, we can support this Suspending condition after the next Kueue version (0.10.0).

### 2024-10-14T14:26:57Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-2411427364)

/remove-kind support
/kind feature

- 2024-10-14T14:27:00Z · @k8s-ci-robot labels: added `kind/feature`; removed `kind/support`
- 2025-01-12T15:17:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-2585773909)
- 2025-01-12T15:17:08Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-01-12T15:28:41Z · @rueian commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-2585777746)

/remove-lifecycle stale

- 2025-01-12T15:28:43Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-04-12T16:01:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-2798886952)
- 2025-04-12T16:01:36Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-04-14T16:34:04Z · @kevin85421 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-2802267517)

/remove-lifecycle stale

- 2025-04-14T16:34:07Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-04-14T16:38:26Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-2802278001)

@kevin85421 Do you have any plan to stop serving deprecated `.Status.State = rayv1.Suspended` state handling mechanism?

### 2025-04-14T16:43:17Z · @kevin85421 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-2802290040)

@tenzen-y maybe next major release, but we don't have a clear timeline for the release v2.0.0.

### 2025-04-14T16:46:24Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-2802297272)

> [@tenzen-y](https://github.com/tenzen-y) maybe next major release, but we don't have a clear timeline for the release v2.0.0.

Thank you for letting me know. In that case, we might want to keep the current suspending mechanism (`.status.state` = `suspend`) in the Kueue side to keep supporting older RayJobs. After Ray has been released v2.0, we can use the new way.

cc: @mimowo @mszadkow

### 2025-04-14T17:54:58Z · @kevin85421 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-2802458368)

@tenzen-y, does it make sense to support both `Status.State` and `conditions` in Kueue for now? That way, when KubeRay removes the field later, the impact on users will be minimized.

### 2025-04-15T11:24:47Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-2804720222)

Isn't that conflicting with `Kueue` being the one to manipulate `spec.suspend`?
Or you talk only about the effects of setting it to false/true by the Kueue.
Because RayCluster has the feature to suspend the cluster, but it cause me some troubles when I wanted to incorporate this in our e2e tests.

### 2025-04-15T11:32:04Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-2804737836)

> Isn't that conflicting with `Kueue` being the one to manipulate `spec.suspend`? Or you talk only about the effects of setting it to false/true by the Kueue. Because RayCluster has the feature to suspend the cluster, but it cause me some troubles when I wanted to incorporate this in our e2e tests.

Good point. Indeed, we do not depend on `.status.Suspend` field in https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/jobs/raycluster/raycluster_controller.go

@kevin85421 Could you clarify the expected replacement?

### 2025-04-15T20:30:18Z · @kevin85421 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-2807419753)

> Good point. Indeed, we do not depend on .status.Suspend field in https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/jobs/raycluster/raycluster_controller.go

Oh, I do think that Kueue depends on the RayCluster CR status, but I just realized that it depends on `spec` instead.

```
func (j *RayCluster) IsSuspended() bool {
	return j.Spec.Suspend != nil && *j.Spec.Suspend
}
```

It is possible for this function to return true if the RayCluster is in the process of suspending. Will this be an issue?

- 2025-07-14T20:31:40Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-3070890800)
- 2025-07-14T20:31:42Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-07-16T07:46:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-3077398335)

> > Good point. Indeed, we do not depend on .status.Suspend field in https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/jobs/raycluster/raycluster_controller.go
> 
> Oh, I do think that Kueue depends on the RayCluster CR status, but I just realized that it depends on `spec` instead.
> 
> ```
> func (j *RayCluster) IsSuspended() bool {
> 	return j.Spec.Suspend != nil && *j.Spec.Suspend
> }
> ```
> 
> It is possible for this function to return true if the RayCluster is in the process of suspending. Will this be an issue?

IIUC, GenericJob framework interface `IsSuspsnded` function indicates if desired object is suspended.
So, the current RayCluster integration seems like better. Do you have any view that Kueue should observe the interium `Suspending` condition?

When does RayCluster have `Suspending` condition? Is it after the specified .spec.suspend=true?

### 2025-07-16T07:46:13Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-3077398700)

/remove-lifecycle stale

- 2025-07-16T07:46:15Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-10-14T07:48:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-3400535004)
- 2025-10-14T07:48:49Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-11-13T07:57:09Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-3526192918)
- 2025-11-13T07:57:12Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-12-13T08:45:08Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-3649122459)
- 2025-12-13T08:45:12Z · @k8s-ci-robot closed this (not_planned)
- 2025-12-13T08:45:13Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3199#issuecomment-3649122504)
