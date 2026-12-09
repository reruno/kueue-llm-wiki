---
kind: issue
number: 78
title: "Dynamically reclaiming resources"
url: "https://github.com/kubernetes-sigs/kueue/issues/78"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-02-26T19:46:33Z
updated: 2023-05-12T18:33:04Z
closed: 2023-05-12T18:33:04Z
labels: ["kind/feature", "priority/important-longterm"]
milestone: null
assignees: ["trasc"]
participants: ["ahg-g", "alculquicondor", "kerthcet", "mwielgus", "tenzen-y", "thisisprasad", "trasc"]
mentioned: ["ahg-g", "alculquicondor", "kerthcet", "mwielgus", "thisisprasad"]
issue_type: null
parent: null
sub_issues: []
closed_by: [756]
reactions: 0
comments: 31
---

# Issue #78: Dynamically reclaiming resources

## Description

Currently a job's resources are reclaimed by Kueue only when the whole job finishes; for jobs with multiple pods, this entails waiting until the last pod finishes. This is not efficient as the pods of a parallel job may have laggards consuming little resources compared to the overall job.

One solution is to continuously update the Workload object with the number of completed pods so that Kueue can gradually reclaim the resources of those pods.

## Timeline

- 2022-02-26T19:46:33Z · @ahg-g labels: added `kind/feature`, `priority/important-longterm`
- 2022-03-10T14:34:24Z · @alculquicondor referenced in PR [#111](https://github.com/kubernetes-sigs/kueue/pull/111)
- 2022-08-02T19:51:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1203150112)
- 2022-08-02T19:51:08Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2022-08-11T11:34:55Z · @thisisprasad commented · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1211869871)

@ahg-g I think we should add a new field in the status of workload, to track the count of completed pods.
What do you think?

Is there a way to get all pods belonging to a workload?

### 2022-08-11T15:04:30Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1212117129)

This is not something that kueue core controllers should do. It's specific to the kind of workload. In the case of Job, it should be done in `pkg/controller/workload/job`. And this controller doesn't need to look at Pods, just at the Job status.

> I think we should add a new field in the status of workload, to track the count of completed pods.

Yes, we need that, but I would rather see a more complete design before adding the API fields. We can probably do this for the 0.3.0 release.

### 2022-08-11T15:05:07Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1212117944)

If you are willing to write a design, please feel free to take this issue.

### 2022-08-11T18:19:28Z · @thisisprasad commented · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1212338728)

@alculquicondor thanks for the information!

### 2022-08-11T18:19:47Z · @thisisprasad commented · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1212339381)

I would like to work on this task.
/assign

- 2022-08-11T18:19:48Z · @k8s-ci-robot assigned @thisisprasad

### 2022-08-12T19:31:08Z · @thisisprasad commented · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1213448522)

API field changes design here:
```
// WorkloadStatus defines the observed state of Workload
type WorkloadStatus struct {
	// conditions hold the latest available observations of the Workload
	// current state.
	// +optional
	// +listType=map
	// +listMapKey=type
	Conditions []WorkloadCondition `json:"conditions,omitempty"`

	// The number of pods which reached phase Succeeded or Failed.
	// +optional
	CompletedPods int32 `json:"completedPods"`
}
```

### 2022-08-12T19:32:18Z · @thisisprasad commented · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1213449331)

High-level flow:
1. The completed pods in a job is sum of Succeeded+failed pods => sum(succeeded, failed)
2. We update the workload status object if job.sum(succeded, failed) > wl.CompletedPods
3. Handle the update event of workload in its reconciler.
4. Update clusterqueue quota for resource flavor for requests of pod workload in cache.

Currently I don't see any scenario where `CompletedPods`  field will used in the reconciliation routine of workload.

### 2022-08-12T19:33:03Z · @thisisprasad commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1213449876)

Please validate the above design and approach.

### 2022-08-12T19:47:46Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1213460547)

Why would failed pods matter? The job controller would create a replacement pod, which should be taking quota.

Not sure if a github issue is the best avenue to provide feedback on a design. Could you start a google doc? Alternatively, we could start an enhancements folder where we can add design proposals with a format similar to https://github.com/kubernetes/enhancements/blob/master/keps/NNNN-kep-template/README.md

### 2022-08-13T12:20:58Z · @thisisprasad commented · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1214148099)

Will start with enhancements folder and add design proposal.

- 2022-08-15T15:22:57Z · @thisisprasad referenced in PR [#331](https://github.com/kubernetes-sigs/kueue/pull/331)
- 2022-09-12T13:02:12Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - Afte… · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1243708267)
- 2022-09-12T13:02:14Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2022-10-12T13:39:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1276190888)
- 2022-10-12T13:39:37Z · @k8s-ci-robot closed this (not_planned)
- 2022-10-12T13:39:38Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1276191002)

### 2022-10-12T15:33:46Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1276373159)

/reopen

@thisisprasad is currently working on the proposal

- 2022-10-12T15:33:49Z · @k8s-ci-robot reopened this
- 2022-10-12T15:33:50Z · @k8s-ci-robot (bot): @alculquicondor: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1276373233)
- 2022-10-17T14:39:38Z · @alculquicondor referenced in PR [#410](https://github.com/kubernetes-sigs/kueue/pull/410)
- 2022-11-11T15:56:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1311880616)
- 2022-11-11T15:56:56Z · @k8s-ci-robot closed this (not_planned)
- 2022-11-11T15:56:57Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1311880818)

### 2022-11-14T03:19:22Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1313038259)

reopen for tracking.
/reopen

- 2022-11-14T03:19:25Z · @k8s-ci-robot (bot): @kerthcet: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1313038407)
- 2022-11-14T03:19:25Z · @k8s-ci-robot reopened this
- 2022-12-14T03:36:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1350344796)
- 2022-12-14T03:36:19Z · @k8s-ci-robot closed this (not_planned)
- 2022-12-14T03:36:20Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1350344825)

### 2022-12-14T03:38:39Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1350345933)

/reopen

- 2022-12-14T03:38:43Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1350345959)
- 2022-12-14T03:38:43Z · @k8s-ci-robot reopened this

### 2022-12-14T03:40:25Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1350346759)

/remove-lifecycle rotten

- 2022-12-14T03:40:27Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2022-12-14T20:10:16Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1352094684)

/unassign @thisisprasad 
/assign @mwielgus

Thanks for the progress so far @thisisprasad

- 2022-12-14T20:10:17Z · @k8s-ci-robot unassigned @thisisprasad
- 2022-12-14T20:10:18Z · @k8s-ci-robot (bot): @alculquicondor: GitHub didn't allow me to assign the following users: mwielgus. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have comment… · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1352094729)

### 2023-01-11T15:22:22Z · @mwielgus commented · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1378935791)

/assign @mwielgus

- 2023-01-11T15:22:23Z · @k8s-ci-robot assigned @mwielgus
- 2023-03-15T15:59:25Z · @alculquicondor referenced in issue [#636](https://github.com/kubernetes-sigs/kueue/issues/636)

### 2023-03-20T12:48:56Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1476175455)

@kerthcet

### 2023-04-12T19:32:05Z · @mwielgus commented · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1505815098)

/unassign

- 2023-04-12T19:32:07Z · @k8s-ci-robot unassigned @mwielgus

### 2023-04-27T12:49:26Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/78#issuecomment-1525639568)

/assign

- 2023-04-27T12:49:27Z · @k8s-ci-robot assigned @trasc
- 2023-05-03T14:18:40Z · @alculquicondor referenced in issue [#740](https://github.com/kubernetes-sigs/kueue/issues/740)
- 2023-05-04T07:03:10Z · @trasc referenced in PR [#742](https://github.com/kubernetes-sigs/kueue/pull/742)
- 2023-05-09T10:17:34Z · @trasc referenced in PR [#756](https://github.com/kubernetes-sigs/kueue/pull/756)
- 2023-05-12T18:33:04Z · @k8s-ci-robot closed this (completed)
