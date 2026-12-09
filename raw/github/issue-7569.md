---
kind: issue
number: 7569
title: "Ray autoscaler cannot safely work with Kueue admission model (head node termination during suspend/requeue)"
url: "https://github.com/kubernetes-sigs/kueue/issues/7569"
state: open
author: zhenyu
author_association: NONE
created: 2025-11-06T18:34:59Z
updated: 2026-11-20T13:40:11Z
closed: null
labels: ["kind/feature", "priority/important-longterm"]
milestone: null
assignees: []
participants: ["andrewsykim", "astefanutti", "jjmalarkey", "kannon92", "mimowo", "yaroslava-serdiuk", "zhenyu"]
mentioned: ["accorvin", "andrewsykim", "astefanutti", "mimowo", "yaroslava-serdiuk", "zhenyu"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 16
---

# Issue #7569: Ray autoscaler cannot safely work with Kueue admission model (head node termination during suspend/requeue)

## Description

**What would you like to be added**:
Support for partial re-admission / subgroup-level elasticity in Kueue workloads so that control-plane–centric systems like Ray can autoscale safely.
Specifically, allow a workload (or JobSet) to contain sub-groups with different elasticity constraints—for example:

a non-preemptible / non-scalable-down group for the Ray head node (control plane, min = 1, max = 1)

one or more elastic groups for Ray workers (min..max range) that Kueue can resize independently, without suspending the whole workload.

This would let the Ray autoscaler request or release workers without killing the head node when Kueue reschedules or changes quotas.
**Why is this needed**:
In the current model, when a workload’s resource shape changes, Kueue typically performs suspend → requeue → re-admit for the entire workload.
That works for atomic batch jobs but not for elastic, stateful clusters where the control plane must persist.

In KubeRay, the head pod holds all cluster metadata (GCS, scheduling, control).
If the workload is suspended, the head node is terminated and the whole Ray cluster context is lost—making autoscaling impossible.

[#77](https://github.com/kubernetes-sigs/kueue/issues/77?utm_source=chatgpt.com)
 already discusses support for elastic or dynamically sized jobs and mentions Ray, but it does not explicitly address the “sticky control-plane / subgroup-level admission” case.
This request focuses on that gap.

I’ve confirmed this behavior with Red Hat contributors working on Kueue and KubeRay; currently Kueue cannot keep the head node alive during autoscale or flavor change operations.
If my understanding is inaccurate, please feel free to correct me. 🙏
**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-11-06T18:35:00Z · @zhenyu labels: added `kind/feature`

### 2025-11-06T18:38:04Z · @zhenyu commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7569#issuecomment-3498844846)

@astefanutti , I talked this f2f in Ray submit  with  @accorvin and Adam Miller. Please take a look and thanks a lot

### 2025-11-06T19:24:10Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7569#issuecomment-3499039655)

cc @andrewsykim

### 2025-11-07T09:25:03Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7569#issuecomment-3501469990)

/cc

### 2025-11-07T10:12:08Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7569#issuecomment-3501657530)

@zhenyu linking some related work that covers in-tree auto-scaling of RayClusters:

The update to the dynamically sized jobs KEP, specifically Phase 2 – RayCluster WorkloadSlice Support: https://github.com/kubernetes-sigs/kueue/tree/main/keps/77-dynamically-sized-jobs#phase-2--raycluster-workloadslice-support-in-single-cluster-configuration

The corresponding implementation #6662 that adapts Kueue workload to maintain a dedicated PodSet for the head node and allow the dynamic scaling of the PodSet for the workers.

And the related documentation:
* https://kueue.sigs.k8s.io/docs/concepts/elastic_workload/
* https://kueue.sigs.k8s.io/docs/tasks/run/rayclusters/#c-limitations

### 2025-12-16T17:37:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7569#issuecomment-3661669337)

cc @yaroslava-serdiuk who is looking into Ray integration with Kueue

### 2025-12-19T10:36:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7569#issuecomment-3674542479)

/priority important-longterm

- 2025-12-19T10:36:34Z · @k8s-ci-robot labels: added `priority/important-longterm`

### 2026-01-21T10:40:41Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7569#issuecomment-3777390522)

Hi @zhenyu , could you please clarify are you having issues with (1) Ray Autoscaler behaviour or the issue related to (2) the lack for partial preemption? 
Those are two separate scenarios:
1. The Ray Autoscaler should work fine with Kueue, since the existing pods (nodes in Ray) are not removed in case of scale up. The Kueue underneath replace the Workload object, but the Job itself is not going to be suspended. 
2. The partial preemption is not supported for elastic workloads as of now.

### 2026-03-13T11:01:59Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7569#issuecomment-4054301210)

@mimowo there was no update on the issue for some time. Should we consider closing it?

### 2026-03-13T11:05:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7569#issuecomment-4054319721)

I wouldn't close it if this remains an issue. Sure there was no activity, but maybe because the problem is hard, not because there is no problem. Maybe it is enough to update the documentation with the recommended workaround. I'm not totally sure, but since we don't know fully I would keep it open.

### 2026-03-13T13:23:53Z · @andrewsykim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7569#issuecomment-4055045860)

> I’ve confirmed this behavior with Red Hat contributors working on Kueue and KubeRay; currently Kueue cannot keep the head node alive during autoscale or flavor change operations.

@zhenyu  can you confirm whether you tested this with Kueue's elastic job feature enabled or disabeld?

### 2026-04-08T03:53:05Z · @jjmalarkey commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7569#issuecomment-4203689610)

@mimowo @andrewsykim I have reproduced part of this issue. In my local sandbox example with ElasticJobs FG enabled, I submitted a priority WL that triggered preemption of the elastic workload and suspended the entire RayCluster. 

If there is a known workaround I would be interested in trying it out. Or if there is a conversation about what this solution looks like. At the moment it weirdly makes the ElasticJobs more desirable for high priorityclass workloads only, because otherwise an admitted elastic workload for a RayCluster exposes the RayCluster to greater risk of suspension with resource contention.

### 2026-04-08T14:06:53Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7569#issuecomment-4206855534)

It's expected behavior. If the workload is preempted it will be fully suspended (i.e the whole RayCluster). 
In case of equal priority, the kueue will pick the most recent admitted workload. I suppose for ElasticWorkloads the admission time might be more recent since the admission time will represent the last resize.

### 2026-04-08T14:17:25Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7569#issuecomment-4206929014)

The kueue does not support partial preemption at the moment (i.e preempt only working groups and keep head node), we have an open issue for that:  https://github.com/kubernetes-sigs/kueue/issues/975

- 2026-06-22T05:23:54Z · @kevin85421 referenced in PR [#12405](https://github.com/kubernetes-sigs/kueue/pull/12405)
- 2026-07-07T14:49:59Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7569#issuecomment-4905117735)
- 2026-07-07T14:50:02Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-10-17T10:17:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7569#issuecomment-6232728265)
- 2026-10-17T10:17:59Z · @kubernetes-prow labels: removed `lifecycle/stale`
- 2026-10-17T10:18:00Z · @kubernetes-prow labels: added `lifecycle/rotten`

### 2026-11-20T13:40:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7569#issuecomment-7040986469)

This issue is being fixed in 0.21 by the partial preemption mechanism, we are working on delivering solution for KubeRay, Spark and batch/Job. The umbrella issue: https://github.com/kubernetes-sigs/kueue/issues/975.

/remove-lifecycle rotten

- 2026-11-20T13:40:11Z · @kubernetes-prow labels: removed `lifecycle/rotten`
