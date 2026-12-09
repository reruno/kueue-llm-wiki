---
kind: issue
number: 3994
title: "[KubeRay] KubeRay introduces new APIs for RayJob termination"
url: "https://github.com/kubernetes-sigs/kueue/issues/3994"
state: closed
state_reason: not_planned
author: "kevin85421"
author_association: MEMBER
created: 2025-01-17T06:34:10Z
updated: 2026-08-20T09:04:21Z
closed: 2026-03-05T17:19:50Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["andrewsykim", "kevin85421", "khoover", "mimowo", "ukclivecox", "YQ-Wang"]
mentioned: ["andrewsykim", "kevin85421", "khoover", "mortalhappiness", "rueian", "weizhaowz"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 20
---

# Issue #3994: [KubeRay] KubeRay introduces new APIs for RayJob termination

## Description

**What would you like to be added**:

https://github.com/ray-project/kuberay/pull/2643 KubeRay v1.3.0 will introduce a new API to support different deletion policies for RayJob. For example, KubeRay can delete all worker Pods while keeping the head Pod alive for troubleshooting. Will this make Kueue make incorrect scheduling decisions?

cc @andrewsykim @rueian @MortalHappiness

**Why is this needed**:

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-01-17T06:34:10Z · @kevin85421 labels: added `kind/feature`

### 2025-01-17T12:03:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3994#issuecomment-2598217371)

IIUC the deletion policy only affects complete Jobs: 
"
	// DeletionPolicy indicates what resources of the RayJob are deleted **upon job completion.**
	// Valid values are 'DeleteCluster', 'DeleteWorkers', 'DeleteSelf' or 'DeleteNone'.
	// If unset, deletion policy is based on 'spec.shutdownAfterJobFinishes'.
	// This field requires the RayJobDeletionPolicy feature gate to be enabled.
" 
IIUC the policies only affect the RayJob / Cluster once finished, and so I think it should not impact quota management by Kueue, because Kueue does not include quota for Jobs which are finished - once a workload is marked as Finished, then  kueue deleted its resource usage in cache, see [here](https://github.com/kubernetes-sigs/kueue/blob/097262a4d0b07af58a6ddc267805953dc7131bb4/pkg/controller/core/workload_controller.go#L696-L711.  

However, I didn't go deeply into the code of the Ray changes. Do you have some specific scenario in mind @kevin85421 ?

### 2025-01-17T15:28:04Z · @andrewsykim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3994#issuecomment-2598611009)

I tihnk we just need to update the validation logic to check for `shudownAfterJobFinishes` OR `deletionPolicy == DeleteCluster` https://github.com/kubernetes-sigs/kueue/blob/097262a4d0b07af58a6ddc267805953dc7131bb4/pkg/controller/jobs/rayjob/rayjob_webhook.go#L102-L104

### 2025-01-17T18:45:38Z · @kevin85421 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3994#issuecomment-2598989258)

> IIUC the deletion policy only affects complete Jobs:

It's correct.

> because Kueue does not include quota for Jobs which are finished - once a workload is marked as Finished, then kueue deleted its resource usage in cache, ...

If a RayJob finishes and terminates all Ray worker Pods, Kueue assumes that the entire RayCluster resource is released. Is it possible that for a subsequent RayJob, Kueue thinks the Kubernetes cluster has enough resources when it actually does not due to leaked head Pods?

### 2025-01-17T19:50:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3994#issuecomment-2599086760)

Yes, when the main workload is finished keueue assumes all quota resources are reclaimed, and so reclaima the quota for the leaked pods, and may give it to the subsequent workload which, as a result may got admitted but not scheduled. 

Are the leaked head pods leaked for good or just a short while?is it a bug in ray or there are legitimate use cases to leak the pods?

### 2025-01-17T20:08:49Z · @kevin85421 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3994#issuecomment-2599112046)

This is intended behavior. The use case is that some users want to log into the head Pod to check the Ray dashboard after the job finishes, especially if the Ray job fails.

### 2025-03-10T11:36:44Z · @ukclivecox commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3994#issuecomment-2710289048)

With dynamic provisioning on GKE I see provision requests fail until I manually delete the RayJob that has completed. Is this related to this issue. I am testing with a node-pool for GPUs with max-nodes 1. I start 3 RayJobs - 1 of which the provisioning request succeeds and the other 2 fail. The other provisioning requests stay failed even after completion of the RayJob.

### 2025-03-10T12:53:21Z · @andrewsykim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3994#issuecomment-2710487786)

>  I am testing with a node-pool for GPUs with max-nodes 1. I start 3 RayJobs - 1 of which the provisioning request succeeds and the other 2 fail.

Could you open a separate issue with more details? It sounds like potentially the other 2 provisioning requests (linked to the other 2 RayJobs) are failing due to max nodes being set to 1?

- 2025-06-08T13:42:13Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3994#issuecomment-2954086586)
- 2025-06-08T13:42:16Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-07-08T14:19:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3994#issuecomment-3049165066)
- 2025-07-08T14:19:48Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-07-08T14:31:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3994#issuecomment-3049205529)

/remove-lifecycle stale
/remove-lifecycle rotten

- 2025-07-08T14:31:32Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2025-07-08T15:22:41Z · @andrewsykim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3994#issuecomment-3049389450)

cc @weizhaowz

- 2025-10-06T15:46:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3994#issuecomment-3372402682)
- 2025-10-06T15:46:26Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-10-06T16:02:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3994#issuecomment-3372485128)

/remove-lifecycle stale 
I'm not clear about the conclusion. It would be nice if someone can investigate deeper, indicating if the issue exists or not.

- 2025-10-06T16:02:06Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-01-04T16:12:11Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3994#issuecomment-3708215390)
- 2026-01-04T16:12:13Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-02-03T16:20:41Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3994#issuecomment-3842291488)
- 2026-02-03T16:20:44Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-03-05T17:19:42Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3994#issuecomment-4006504440)
- 2026-03-05T17:19:50Z · @k8s-ci-robot closed this (not_planned)
- 2026-03-05T17:19:51Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3994#issuecomment-4006504983)

### 2026-05-08T21:50:29Z · @khoover commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3994#issuecomment-4410113438)

Can this be reopened? At minimum the webhook line in https://github.com/kubernetes-sigs/kueue/issues/3994#issuecomment-2598611009 is going to need to be modified, since that setting is incompatible with the deletion policies. This also seems like exactly what [dynamic reclaim](https://kueue.sigs.k8s.io/docs/concepts/workload/#dynamic-reclaim) is meant for, have the RayJob integration declare the worker pods are reclaimable while the head pod continues on.

- 2026-08-20T08:57:56Z · @YQ-Wang referenced in issue [#14672](https://github.com/kubernetes-sigs/kueue/issues/14672)

### 2026-08-20T09:01:54Z · @YQ-Wang commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3994#issuecomment-5353732487)

/reopen
/remove-lifecycle rotten

Re-raising per @khoover's request. I verified this against current Kueue `main` and KubeRay v1.7.0.

**1. KubeRay `deletionRules` cannot be used with a Kueue-managed RayJob.**

Kueue requires `shutdownAfterJobFinishes: true` for every queued RayJob. KubeRay rejects rules mode when that flag is true:

```go
if rulesConfigured && rayJob.Spec.ShutdownAfterJobFinishes {
    return fmt.Errorf("... shutdownAfterJobFinishes and ... deletionRules are mutually exclusive")
}
```

Setting it false is rejected by Kueue; setting it true is rejected by KubeRay.

**2. Relaxing validation alone can break quota accounting.**

Kueue releases all quota when `JobDeploymentStatus` becomes `Complete`/`Failed`, before KubeRay executes delayed cleanup. `DeleteWorkers` or a delayed `DeleteCluster`/`DeleteSelf` can therefore leave Ray Pods running after quota is returned.

Possible directions are: initially support only immediate full-cluster deletion rules; use Dynamic Reclaim to retain head quota while releasing workers; or defer Workload finalization until cleanup completes. The first option also needs an answer for `JobStatus: STOPPED`, which current KubeRay rules cannot match.

**3. MultiKueue adds two related gaps.**

The management KubeRay reconciler returns before spec validation when `managedBy` points to MultiKueue, so invalid rules fail only on the worker copy. MultiKueue also deletes the remote RayJob immediately after finish, preempting worker-side TTL/staged rules; remote retention is tracked in #13847.

Generic retention of finished manager-side Job owners is tracked separately in #14672.

I am happy to work on this once the desired validation and quota semantics are aligned.

- 2026-08-20T09:01:59Z · @kubernetes-prow (bot): @YQ-Wang: You can't reopen an issue/PR unless you authored it or you are a collaborator. · [link](https://github.com/kubernetes-sigs/kueue/issues/3994#issuecomment-5353733397)
- 2026-08-20T09:02:00Z · @kubernetes-prow labels: removed `lifecycle/rotten`
- 2026-10-08T21:14:45Z · @blanquicet referenced in issue [#16985](https://github.com/kubernetes-sigs/kueue/issues/16985)
- 2026-10-27T09:39:39Z · @win5923 referenced in kuberay-project/kuberay issue [#5455](https://github.com/kuberay-project/kuberay/issues/5455)
