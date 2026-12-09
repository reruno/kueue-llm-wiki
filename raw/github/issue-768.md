---
kind: issue
number: 768
title: "v1beta2 wishlist"
url: "https://github.com/kubernetes-sigs/kueue/issues/768"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-05-12T13:55:15Z
updated: 2025-11-17T08:03:59Z
closed: 2025-11-17T08:03:38Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mimowo"]
participants: ["alculquicondor", "gabesaba", "IrvingMg", "kannon92", "lowang-bh", "mimowo", "pajakd", "PBundyra", "tenzen-y"]
mentioned: ["kerthcet", "mimowo", "mwielgus", "pajakd", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 34
---

# Issue #768: v1beta2 wishlist

## Description

**What would you like to be cleaned**:

In a v1beta2 API, we would like to make the following breaking changes:

- Workload
  - Report resource usage by pod, instead of the entire podset, in the admission struct.
  - Remove 'kueue.x-k8s.io/original-node-selectors' annotation
- LocalQueue
  - Rename `status.flavorUsage` to `status.flavorsUsage`.

**Why is this needed**:

As we add more features, some field didn't age well.

## Timeline

- 2023-05-12T13:55:15Z · @alculquicondor labels: added `kind/cleanup`
- 2023-05-12T14:06:22Z · @alculquicondor referenced in PR [#756](https://github.com/kubernetes-sigs/kueue/pull/756)

### 2023-05-31T07:01:26Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-1569605977)

`Remove 'kueue.x-k8s.io/original-node-selectors' annotation from workload`

ref: #771

### 2023-09-16T08:18:58Z · @lowang-bh commented · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-1722174087)

Has been removed in https://github.com/kubernetes-sigs/kueue/pull/834

- 2023-10-18T19:43:52Z · @alculquicondor referenced in PR [#1206](https://github.com/kubernetes-sigs/kueue/pull/1206)
- 2024-01-30T15:26:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-1917203487)
- 2024-01-30T15:26:49Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-01-30T21:10:41Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-1917900067)

/remove-lifecycle stale

- 2024-01-30T21:10:42Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-04-05T13:15:59Z · @PBundyra commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-2039781015)

Remove `.spec.AdmissionChecks` field in ClusterQueue and convert its content to `.spec.AdmissionCheckStrategy` 
KEP: https://github.com/kubernetes-sigs/kueue/pull/1935
Issue: https://github.com/kubernetes-sigs/kueue/issues/1432

- 2024-04-12T13:55:29Z · @PBundyra referenced in PR [#1960](https://github.com/kubernetes-sigs/kueue/pull/1960)

### 2024-04-15T14:18:32Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-2056975821)

Change `.spec.flavorFungibility`, `.spec.preemption`, `.spec.preemption.borrowWithinCohort`  type from pointer to value for `ClusterQueueSpec`.
Discussion: https://github.com/kubernetes-sigs/kueue/pull/1972#discussion_r1565513061

### 2024-05-22T13:18:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-2124779101)

Maybe we can consider to move the workload's `spec.active` to status. 
Currently, the `workload_controller` needs write access to spec, which isn't recommended (see [API conventions](https://github.com/kubernetes/community/blob/master/contributors/devel/sig-architecture/api-conventions.md#spec-and-status)). Also, it makes tricky to set the reason for workload's deactivation reliably, see [thread](https://github.com/kubernetes-sigs/kueue/pull/2219#discussion_r1606605695).

### 2024-05-22T17:27:36Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-2125381713)

I'm not too sure about that one. `active` expresses a desired state, as such, it should be in the spec. It can come from the user or it can come from the system.

### 2024-05-22T17:37:09Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-2125398167)

> I'm not too sure about that one. `active` expresses a desired state, as such, it should be in the spec. It can come from the user or it can come from the system.

That is a good point. 
In my point, I'm wondering if we should define the dedicated API for the kueue-controller-manager to deactivate the Workload in the status field.

### 2024-05-22T17:52:01Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-2125422482)

Tricky... because we also want the users to be able to reset the active field back to true. And they definitely shouldn't have access to status.

### 2024-05-23T07:48:11Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-2126452964)

Deprecate the `QueueVisibility` API.
Issue: #2256

### 2024-05-24T19:13:31Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-2130205977)

> Tricky... because we also want the users to be able to reset the active field back to true. And they definitely shouldn't have access to status.

Yeah, I agree with you. My motivation is mitigating compexity of mechanism to deactivate workload by exceeding the backoffLimit in the workload controller.

Once we move or add active field in the Workload, that allows us to deactivate a workload by a single API call.

Current behavior needs to 3 reconciling: `spec.active=false` (workload controller) -> add `Evicted` condition to a workload (workload controller) -> stop Job (jobframework reconciler).
New `.status.active` needs to 2 reconciling: add `Evicted` condition to a workload (workload controller) -> stop Job (jobframework reconciler).

But, I'm sure your concerns. So, let us seek any alternative approach to mitigate complexity of mechanism of deactivation.

### 2024-06-18T12:26:23Z · @PBundyra commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-2175978170)

Deprecate or remove the `retryDelayMinutes` from the AdmissionCheck API
Issue: #2437

- 2024-09-16T13:15:36Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-2352891127)
- 2024-09-16T13:15:38Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-09-16T13:32:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-2352937145)

/remove-lifecycle stale

- 2024-09-16T13:32:55Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-10-03T08:16:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-2390799687)

We may also revisit promoting domains for some labels (for example to support kueue.kubernetes.io/queue-name along with kueue.x-k8s.io/queue-name), see https://github.com/kubernetes-sigs/kueue/issues/2858

- 2024-10-03T08:17:17Z · @mimowo referenced in issue [#2858](https://github.com/kubernetes-sigs/kueue/issues/2858)
- 2024-10-04T20:17:09Z · @kannon92 referenced in issue [#3192](https://github.com/kubernetes-sigs/kueue/issues/3192)

### 2024-10-08T16:29:54Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-2400331913)

> We may also revisit promoting domains for some labels (for example to support kueue.kubernetes.io/queue-name along with kueue.x-k8s.io/queue-name), see #2858

AFAIK, @kerthcet tried to add queueName field to the core PodSpec API. We may be able to retry it before adding the `kueue.kuebernetes.io/queue-name`. Although I'm not sure if the label is acceptable by core kube API.

### 2024-10-24T10:04:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-2434843861)

Also adding status to ResourceFlavor could be useful, especially for TAS, currently we only have Spec: https://github.com/kubernetes-sigs/kueue/blob/cdbb7a124430ae78c297f65e680765cc45ac8c38/apis/kueue/v1beta1/resourceflavor_types.go#L35

### 2024-10-24T15:14:04Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-2435576151)

That doesn't need a new API version

- 2024-11-06T14:50:24Z · @kannon92 referenced in issue [#3476](https://github.com/kubernetes-sigs/kueue/issues/3476)
- 2025-01-22T15:27:12Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-2607550393)
- 2025-01-22T15:27:14Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-01-22T15:31:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-2607563112)

/remove-lifecycle stale

- 2025-01-22T15:32:02Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-02-18T14:38:09Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-2665905543)

Fix a field name typo in the Workload resource found at https://github.com/kubernetes-sigs/kueue/pull/4297.

incorrect:  `.status.accumulatedPastExexcutionTimeSeconds`.
correct: `.status.accumulatedPastExecutionTimeSeconds `

https://github.com/kubernetes-sigs/kueue/blob/4f01318b3a486e7b2cf4a0874c50efee1b97fdab/apis/kueue/v1beta1/workload_types.go#L350-L354

- 2025-02-18T14:38:51Z · @tenzen-y referenced in PR [#4297](https://github.com/kubernetes-sigs/kueue/pull/4297)

### 2025-03-07T14:58:45Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-2706664536)

Unify name of Cohort and CQ's parent reference. Perhaps both being `parentCohort`

See https://github.com/kubernetes-sigs/kueue/pull/4473

### 2025-03-12T14:31:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-2718095633)

Revisit the design of the API for exposing the ResourceFlavor information to the end-users (currently in LocalQueue status) as designed in the [KEP](https://github.com/kubernetes-sigs/kueue/tree/main/keps/3122-expose-flavors-in-localqueue-status), see [comment](https://github.com/kubernetes-sigs/kueue/pull/4543#discussion_r1991626064). cc @mwielgus

- 2025-03-12T14:32:54Z · @mimowo referenced in PR [#4543](https://github.com/kubernetes-sigs/kueue/pull/4543)
- 2025-03-24T15:10:44Z · @tenzen-y referenced in PR [#4775](https://github.com/kubernetes-sigs/kueue/pull/4775)
- 2025-06-05T09:25:07Z · @gabesaba referenced in issue [#5505](https://github.com/kubernetes-sigs/kueue/issues/5505)
- 2025-06-10T15:01:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-2959604985)
- 2025-06-10T15:01:20Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-10T15:09:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-2959634231)

/remove-lifecycle stale

- 2025-06-10T15:09:26Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-06-30T11:36:53Z · @pajakd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-3018818387)

In FlavorFungibility [API](https://github.com/kubernetes-sigs/kueue/blob/807f24a6cbbc8c9e1498865adb7d6e3383dec6e7/apis/kueue/v1beta1/clusterqueue_types.go#L390), `WhenCanPreempt` should have options `TryNextFlavor` and `Break`/`Stop` (instead of `Preempt`). Currently `Preempt` option is confusing: https://github.com/kubernetes-sigs/kueue/blob/807f24a6cbbc8c9e1498865adb7d6e3383dec6e7/apis/kueue/v1beta1/clusterqueue_types.go#L405 
because this field does not control the preference but only determines when we break from the loop over the flavors.

Similarly for WhenCanBorrow.

- 2025-07-01T00:35:27Z · @mbobrovskyi referenced in PR [#5823](https://github.com/kubernetes-sigs/kueue/pull/5823)

### 2025-07-02T08:52:00Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-3027017033)

> In FlavorFungibility [API](https://github.com/kubernetes-sigs/kueue/blob/807f24a6cbbc8c9e1498865adb7d6e3383dec6e7/apis/kueue/v1beta1/clusterqueue_types.go#L390), `WhenCanPreempt` should have options `TryNextFlavor` and `Break`/`Stop` (instead of `Preempt`). Currently `Preempt` option is confusing:
> 
> [kueue/apis/kueue/v1beta1/clusterqueue_types.go](https://github.com/kubernetes-sigs/kueue/blob/807f24a6cbbc8c9e1498865adb7d6e3383dec6e7/apis/kueue/v1beta1/clusterqueue_types.go#L405)
> 
> Line 405 in [807f24a](/kubernetes-sigs/kueue/commit/807f24a6cbbc8c9e1498865adb7d6e3383dec6e7)
> 
>  // - `Preempt`: allocate in current flavor if it's possible to preempt some workloads. 
> 
> because this field does not control the preference but only determines when we break from the loop over the flavors.
> Similarly for WhenCanBorrow.

@pajakd @mimowo What about introducing the new enum (`Break` / `Stop`) in v1beta1.
And deprecating the `Preempt` and `Borrow` enum, but still both new enum and deprecated ones are supported during v1beta1. After v1beta2, we remove deprecated ones.

Although we need to consider the new enum name instead of `Break` / `Stop` since the proposed name is inspired by flavorAssigner behavior. But, we want to use the name which is understandable for admins who do not have flavorAssigner mechanism knowledge.

### 2025-07-04T15:21:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-3036676228)

I would like to consider this too: https://github.com/kubernetes-sigs/kueue/issues/5877

### 2025-07-14T17:39:29Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-3070416234)

@mimowo @tenzen-y 

Could we create a list of items we want for v1beta2?

I'm trying to line up when this breaking change will happen and what APIs we should warn about that may potentially go away?

Will there be a conversion webhook added for v1beta1 to v1beta2?

We are getting adoption of these APIs in Kueue so we are hoping to avoid breaking changes as much as possible now.

- 2025-07-25T13:13:54Z · @mimowo referenced in issue [#6187](https://github.com/kubernetes-sigs/kueue/issues/6187)

### 2025-09-08T17:59:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-3267341864)

/assign 
I'm going to review the list and transform it into an actionable plan

- 2025-09-08T17:59:48Z · @k8s-ci-robot assigned @mimowo

### 2025-09-09T09:18:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-3269698971)

I would like to offload the semantics of the Workload's requeueAt field by https://github.com/kubernetes-sigs/kueue/issues/6766

- 2025-10-01T08:22:23Z · @mimowo referenced in issue [#7113](https://github.com/kubernetes-sigs/kueue/issues/7113)
- 2025-10-31T00:57:45Z · @mbobrovskyi referenced in issue [#7468](https://github.com/kubernetes-sigs/kueue/issues/7468)

### 2025-11-17T08:03:32Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-3540437855)

/close
As the changes are already addressed in https://github.com/kubernetes-sigs/kueue/issues/7113 (proposed changes which are not applied are discussed in the referenced doc).

- 2025-11-17T08:03:38Z · @k8s-ci-robot closed this (completed)
- 2025-11-17T08:03:39Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-3540438164)
