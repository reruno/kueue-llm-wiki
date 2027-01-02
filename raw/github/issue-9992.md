---
kind: issue
number: 9992
title: "Allow TAS to ignore pods that have lower priority than workload trying to be scheduled"
url: "https://github.com/kubernetes-sigs/kueue/issues/9992"
state: open
author: "SeungjinYang"
author_association: NONE
created: 2026-03-19T00:48:47Z
updated: 2027-01-02T03:57:59Z
closed: null
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["amy", "apullo777", "Huang-Wei", "islewis", "mimowo", "SeungjinYang", "TheWor1d877"]
mentioned: ["amy", "apullo777", "huang-wei", "islewis", "jzhaojieh", "mimowo", "seungjinyang", "tenzen-y", "thewor1d877"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 3
comments: 24
---

# Issue #9992: Allow TAS to ignore pods that have lower priority than workload trying to be scheduled

## Description

**What would you like to be added**:

Currently, when TAS [calculates capacity](https://kueue.sigs.k8s.io/docs/concepts/topology_aware_scheduling/#capacity-calculation), the calculation "subtracts the usage coming from all other non-TAS Pods (owned mainly by DaemonSets, but also including static Pods, Deployments, etc.)"

It'd be nice if the usage of non-TAS pods were not considered if the k8s priority of these pods are lower than the k8s priority of the workload trying to be scheduled.

**Why is this needed**:

The specific motivation stems from Kueue's interaction with [Coreweave's HPC verification pods](https://docs.coreweave.com/platform/fleet-management/hpc-verification). From their documentation:

> You may briefly see a Job named hpc-verification-* in kubectl get pods -A while the test runs. The test uses a Kubernetes PriorityClass of cw-hpc-verification with a value of -1, meaning it always runs at a lower priority than customer workloads.

The idea here is that Coreweave may run static pods on the k8s cluster, but this pod is meant to be preempted when user pod needs the resource. However, I've observed this empirically does not work with TAS. What I believe is happening is some sort of a chicken and egg problem:
- For the HPC pod to be preempted, a pod requesting the resource being used by HPC pod needs to be scheduled.
- The pod (in this case a Kueue workload) is in SchedulingGated state. TAS blocks the pod's admission because does not see enough free resource on the node. TAS doesn't seem to be aware of the fact that the HPC pod would be preempted once the pod is scheduled, freeing up necessary resource for the pod to run.

Aside: I am using plain pods integration, if that matters.

Edit: I'm using [scenario 2 ](https://kueue.sigs.k8s.io/docs/concepts/workload_priority_class/#the-relationship-between-pods-priority-and-workloads-priority) of the priority configuration:
> A job specifies only WorkloadPriorityClass
WorkloadPriorityClass is used for the workload’s priority.
WorkloadPriorityClass is not used for pod’s priority.

and therefore any workload pod's priority is 0.

**Completion requirements**:

TAS should check the workload pod's priority, and ignore usage of already scheduled pods that have lower priority than the pod trying to be scheduled.

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-03-19T00:48:48Z · @SeungjinYang labels: added `kind/feature`

### 2026-03-23T07:17:33Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9992#issuecomment-4108509243)

@SeungjinYang this sounds to me like a valid approach. I think this does not even require a new API, and we could introduce it as a bugfix for the integration with the core scheduler. We didn't do that in the original implementation as we were not aware of the usage pattern, most of the time TAS is responsible for accelerators while non-TAS pods are only DaemonSets / static Pods, but this looks like a legit use case for "fixing" the support.

On the technical level in nonTasUsageCache we already keep the information about the Pods' usage, so we could extend the information with their priority, and compare the priority with the priority in PodTemplate. I think the priority of the Workload is not relevant in this case. Certainly we will need a feature gate for safety.

As a workaround you may try to inject TAS annotation `kueue.x-k8s.io/podset-unconstrained-topology` to recognize the Coreweave's pods as TAS. 

cc @Huang-Wei @amy

### 2026-03-23T20:49:06Z · @Huang-Wei commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9992#issuecomment-4113617458)

> As a workaround you may try to inject TAS annotation kueue.x-k8s.io/podset-unconstrained-topology to recognize the Coreweave's pods as TAS.

I tried a similar approach to enroll those pods into Kueue TAS (I used `LocalQueueDefaulting` after talking to @tenzen-y offline), but it caused unknown ungating issue (maybe due to ungater's scalability) - we observed a lot of pods stay in SchedulingGated state.

For some context, CoreWeave's hcp-verfiication Job is cron-based (backed by argocd's [cron-workflow](https://argo-workflows.readthedocs.io/en/latest/cron-workflows/)) and hence will use plain Pod integration, and will spawn N `workload` simultaneously (`N` = number of nodes).

So to work around the issue, what I did internally is to build a custom Kueue image that ensure Kueue TAS simply bypass negative-priority Pods (configurable) - the code is at https://github.com/Huang-Wei/kueue/commit/bb27afed0383f3db21c406ff07fd0fe631e6eba6 (based off v0.16.2).

If needed, I can rework this commit as a PR onto `main`. Overall, I think Kueue TAS to have a knob to bypass certain pods is more efficient and sustainable.

### 2026-04-28T03:11:30Z · @islewis commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9992#issuecomment-4332100000)

+1 on this feature request, this would be incredibly nice to have

### 2026-04-28T05:29:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9992#issuecomment-4332592154)

@Huang-Wei @islewis thank you for the proposal and bringing the issue to my attention - sorry I somehow missed the recent update / proposal notification.

I can totally see the need to fix this issue for non-TAS pods. I'm ok with the proposal, but it seems to me that the global priority threshold may not play well if the TAS workload is also of a low priority.

Let me put forward two alternatives I see for discussion:
1. add a custom annotation to the non-TAS pods like `kueue.x-k8s.io/tas-ignore`
2. when scheduling a TAS workload and accounting for non-TAS Pods, then only account for those which have >= priority than the preempting Pod

I think:
- (1.) would be very simple to implement too, but requires changing the pre-existing non-TAS workloads. 
- (2.) is generally better but requires more coding

Let me know if I'm missing something. If we agree that (2.) is the best option long term, but hard to implement (maybe not so much), then I'm ok with a short-term workaround like in the proposal or (1.) here, but would I would like to make sure we are on the same page with the pros & cons.

### 2026-04-28T05:29:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9992#issuecomment-4332593436)

cc @tenzen-y in case you have some opinion here

### 2026-04-28T16:44:21Z · @islewis commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9992#issuecomment-4337312277)

Thanks for the quick response @mimowo  I agree with your points.

I do not love (1). This shifts the scheduling responsibility from the workload in question to all other workloads. While this would be acceptable for my specific use case, this is somewhat messy, especially for anyone with more complicated multi-tenant clusters.

(2) is a cleaner separation of concerns, as well as allowing more nuanced behavior with multiple layers of prioritization. “only account for those which have >= priority than the preempting Pod” makes sense, but this would need to also be conditional on the workloads `preemptionPolicy`- without this a workload would run the risk of being admitted but then then failing to place once at kube-scheduler if it had `preemptionPolicy: Never` and could not evict compute that Kueue ignored

### 2026-04-28T17:34:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9992#issuecomment-4337712901)

@islewis  - thanks for the summary. In particular (2.) is tricky as it requires non-trivial lookup into the Pod's preemptionPolicy - I missed that detail initially. 

So, I'm ok with the priority-based cutoff approach as this is very simple, much simpler than (2.).

One remaining question I have, do we need the configuration via ConfigMap, or a feature gate like `TASIgnoreNonTASPodsWithNegativePriority` would be enough for your use cases. 

The benefits of FG rather than ConfigMap:
1. we do not commit to maintaining the knob long term, as maybe we can implement (2.) eventually
2. we could cherrypick the FG, but we tend not to CP APIs

### 2026-04-28T19:11:33Z · @islewis commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9992#issuecomment-4338304041)

understood that the original (2) is more complicated than initially expected.

> or a feature gate like TASIgnoreNonTASPodsWithNegativePriority would be enough for your use cases.

More context about my setup given I different from OP's despite having similar needs. We run what we call "background compute", which are various non-kueue workloads on our cluster. These workloads are evictable, running at a low PC, and will scale up to use as much compute as possible in order for us to maximize our compute. All other higher priority workloads will scheduled on top of them, evicting background compute to find space.

We have a Kueue TAS workload that we've had to isolate from the rest of the cluster in order to block background compute from running there, or else it would not schedule. 

Unlike OP, a more generalizable solution that would allow for an ignoring anything below an arbitrary Priority level would be ideal as our PC values are non negative and non zero. I dont believe this is doable with a FG.

How much complexity would it be to make this config non-global, configured at the `ClusterQueue` level? Having multiple configs is a good workaround for not being able to check the incoming workloads `preemptionPolicy`- users could route workloads with different preemption expectations through different queues, each with its own threshold. This is not critical to my specific usecase but I could imagine this being helpful for others

### 2026-04-28T19:26:51Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9992#issuecomment-4338409474)

> Unlike OP, a more generalizable solution that would allow for an ignoring anything below an arbitrary Priority level would be ideal as our PC values are non negative and non zero. I dont believe this is doable with a FG.

Got it, in that case, maybe let's have a quick KEP towards the approach as proposed in https://github.com/kubernetes-sigs/kueue/issues/9992#issuecomment-4113617458, wdyt?  It seems like the sweetspot between complexity of full scheduler preemptionPolicy awareness, and simplicity. It covers all the use cases known to date.

> How much complexity would it be to make this config non-global, configured at the ClusterQueue level? 

This is actually less trivial than it seems, because the TASCache is at the level of ResourceFlavor, rather than a particular ClusterQueue. So that there can be two CQs referencing the same ResourceFlavor, and thus they would have the shared tasCache - which already includes aggregated usage coming from Nodes in the flavor. 

So, we would need to somehow put another layer of cache which allows to use the CQ-context, because currently the non-TAS usage is already aggregated at the snapshot building time, and does not have the context of CQ here. I'm thinking about [this](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/cache/scheduler/tas_flavor.go#L69-L92) cache. Maybe other options are availble, but nothing obvious and simple to me.

Using the global threshold makes it much simpler because then we can filter out the Pods at the snaphshot building stage (in the context of Flavor).

EDIT" At this level of complication I would be leaning to implement the fully support of the kube-scheduler's preemptionPolicy.

- 2026-04-28T21:23:02Z · @islewis referenced in PR [#10817](https://github.com/kubernetes-sigs/kueue/pull/10817)

### 2026-04-28T21:37:40Z · @Huang-Wei commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9992#issuecomment-4339269426)

> Let me put forward two alternatives I see for discussion:
> 
> 1. add a custom annotation to the non-TAS pods like `kueue.x-k8s.io/tas-ignore`
> 2. when scheduling a TAS workload and accounting for non-TAS Pods, then only account for those which have >= priority than the preempting Pod

(2) is definitely better b/c it's aware of the low-priority non-TAS pods, and hence can achieve optimal preemption strategy (least or none preemption disruption for non-TAS pods). However, I felt the same about its complexity and potential unknown side effects.

For (1), I have run it for a while in a prod cluster, it's straightforward and works well (a bit rigid though :))

### 2026-04-29T04:32:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9992#issuecomment-4340806788)

Thank you for the input. So by (1.) do you mean still a custom commit to exclude a custom annotation? 

Thinking about this more, annotation seems morr flexible that a global priority threshold. 

Im also thinking that there is another no-code workaround which is to add the kueue.x-k8s.io/podset-topology-unconstrained annotation to the nonTas Pods. This will make Kueue skip them as NonTas pods, at the same time they will be skipped from TAS because they dont have a TAS workload.

If this works it would probably be my short term recommendation. For the long term seems we all agree (2.) is the way to go.

### 2026-04-29T15:52:24Z · @islewis commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9992#issuecomment-4345336889)

> add the kueue.x-k8s.io/podset-topology-unconstrained annotation to the nonTas Pods ... If this works it would probably be my short term recommendation. For the long term seems we all agree (2.) is the way to go.

This works well to get us unblocked, thank you both. I am going to close the linked KEP as it sounds like its no longer needed. Very much appreciate the willingness to bounce ideas around.

### 2026-04-29T16:13:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9992#issuecomment-4345491583)

> This works well to get us unblocked, thank you both. I am going to close the linked KEP as it sounds like its no longer needed. Very much appreciate the willingness to bounce ideas around.

Awesome that the workaround works for you, this avoids any work on API we would need to maintain otherwise, even if simple.

### 2026-05-01T19:16:44Z · @Huang-Wei commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9992#issuecomment-4361153013)

> So by (1.) do you mean still a custom commit to exclude a custom annotation?

Sorry for the late response. I meant my custom commit.

> Im also thinking that there is another no-code workaround which is to add the kueue.x-k8s.io/podset-topology-unconstrained annotation to the nonTas Pods.

Yup, I think it works - similar like the idea of "a custom annotation" in (1), but just reusing an existing annotation in another way :)

cc @jzhaojieh

- 2026-05-01T22:25:54Z · @k8s-ci-robot assigned @amy
- 2026-07-19T01:48:59Z · @amy referenced in issue [#13148](https://github.com/kubernetes-sigs/kueue/issues/13148)

### 2026-07-19T01:54:58Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9992#issuecomment-5013741674)

/unassign

- 2026-07-19T01:55:00Z · @kubernetes-prow unassigned @amy
- 2026-07-30T23:00:22Z · @amy referenced in issue [#13683](https://github.com/kubernetes-sigs/kueue/issues/13683)

### 2026-07-30T23:11:11Z · @amy commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9992#issuecomment-5137207974)

To close gap here, created this issue addressing why we needed to create this workaround in the first place: https://github.com/kubernetes-sigs/kueue/issues/13683

- 2026-08-03T17:20:18Z · @weaverbot referenced in marin-community/marin issue [#7916](https://github.com/marin-community/marin/issues/7916)
- 2026-08-03T17:29:32Z · @weaverbot referenced in marin-community/marin PR [#7928](https://github.com/marin-community/marin/pull/7928)
- 2026-08-13T21:02:44Z · @mcwitt referenced in marin-community/marin issue [#8247](https://github.com/marin-community/marin/issues/8247)
- 2026-09-04T22:30:19Z · @loom-oa-dev referenced in marin-community/marin issue [#8925](https://github.com/marin-community/marin/issues/8925)
- 2026-10-28T23:14:38Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9992#issuecomment-6483164696)
- 2026-10-28T23:14:41Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-11-28T00:05:03Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/9992#issuecomment-7230633512)
- 2026-11-28T00:05:05Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-12-11T03:37:44Z · @apullo777 referenced in issue [#20964](https://github.com/kubernetes-sigs/kueue/issues/20964)

### 2026-12-11T03:43:07Z · @apullo777 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9992#issuecomment-7609014056)

The `podset-unconstrained-topology` workaround suggested here worked on v0.20.2 and stopped working with the v0.21 defaults. I filed #20964 with a kind repro.

The priority-threshold approach discussed above would cover our low-priority verification Pods without an annotation. Is that still the direction you'd like to pursue?

/remove-lifecycle rotten

- 2026-12-11T03:43:26Z · @kubernetes-prow labels: removed `lifecycle/rotten`

### 2026-12-28T11:20:11Z · @TheWor1d877 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9992#issuecomment-8148536750)

I'd like to pick this up. On main (b821d22a1), non-TAS Pod usage is aggregated per node without priority in `pkg/cache/scheduler/tas_non_tas_pod_cache.go` (`podUsageValue`, `nodeUsage`) and folded into the TAS snapshot at `pkg/cache/scheduler/tas_flavor.go:203` (`addNonTASUsage`). A snapshot is built per ResourceFlavor and shared across ClusterQueues and Workloads, so a comparison against the incoming Pod's priority needs the priority kept in that cache/snapshot, while a global cutoff can be applied at snapshot-build time.

Before I write the patch, which configuration form do you prefer?

1. A feature gate enabling priority comparison against the Pod being scheduled: ignore non-TAS Pods whose priority is lower than that Pod's priority (no threshold value; also covers non-negative priorities).
2. A configurable global threshold in the Configuration API, filtering non-TAS Pods below the threshold at snapshot-build time. Simpler, but one value for the whole cluster.
3. The narrower `TASIgnoreNonTASPodsWithNegativePriority`-style gate (only ignores negative-priority non-TAS Pods).

Would you also want a short KEP first, or is an implementation PR behind a feature gate fine? Happy to go whichever direction the maintainers prefer.

AI disclosure: drafted with an AI assistant, reviewed by me.

/assign

- 2026-12-28T11:20:13Z · @kubernetes-prow assigned @TheWor1d877

### 2026-12-28T11:46:51Z · @TheWor1d877 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9992#issuecomment-8149188788)

@mimowo @Huang-Wei could you take a look at my earlier comment and let me know which configuration form you prefer?

Quick recap of the options:
1. A feature gate that compares non-TAS Pod priority against the Pod being scheduled and ignores non-TAS Pods with lower priority (no threshold value).
2. A global threshold in the Configuration API, applied when building the TAS snapshot. Simpler, but one value for the whole cluster.
3. A narrow gate that only ignores negative-priority non-TAS Pods.

Also, would you like a short KEP first, or is an implementation PR behind a feature gate fine?

AI disclosure: drafted with an AI assistant, reviewed by me.

### 2026-12-29T01:22:34Z · @apullo777 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9992#issuecomment-8170342628)

@TheWor1d877 Thanks for picking this up! When quota already fits, #21135 simulates preempting lower-priority unmanaged Pods with the TAS annotation, and it stores their Pod priority in the cache. That may be relevant to Option 1 here.

### 2026-12-29T06:35:44Z · @TheWor1d877 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9992#issuecomment-8176899791)

Thanks @apullo777. I checked #21135: it handles unmanaged Pods with the `podset-unconstrained-topology` annotation and simulates preempting the lower-priority ones when quota fits but placement fails. #9992 is about plain non-TAS Pods, whose usage is aggregated per node without priority, so #21135 does not solve it directly. Still, its pattern (store Pod priority in the cache, simulate at fit time, respect `PreemptionPolicy: Never`, and use the lowest priority across PodSets) is a good reference for Option 1. Suggested split: #21135 covers annotated unmanaged Pods (#20964); #9992 covers plain non-TAS Pods.

@mimowo @Huang-Wei could you confirm which option you prefer: Option 1 (feature gate comparing against the Pod being scheduled), Option 2 (global threshold in the Configuration API), or Option 3 (negative-priority-only gate)? And a short KEP first, or an implementation PR behind a feature gate? If Option 1, should I follow the #21135 pattern and wait for #21135 to merge?

### 2027-01-02T03:57:56Z · @TheWor1d877 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9992#issuecomment-8298308590)

/unassign

- 2027-01-02T03:57:59Z · @kubernetes-prow unassigned @TheWor1d877
