---
kind: issue
number: 8828
title: "TAS: evict workloads which are running on nodes which become tainted"
url: "https://github.com/kubernetes-sigs/kueue/issues/8828"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-01-27T15:50:20Z
updated: 2026-07-23T22:49:53Z
closed: 2026-07-23T22:49:53Z
labels: ["kind/feature"]
milestone: null
assignees: ["j-skiba"]
participants: ["j-skiba", "mimowo", "tenzen-y"]
mentioned: ["gabesaba", "j-skiba", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 15
---

# Issue #8828: TAS: evict workloads which are running on nodes which become tainted

## Description

**What would you like to be added**:

Support for evicting workloads which are running on Nodes which become tainted.

One use case for tainting nodes is to allow running another high priority workload on a dedicated set of nodes.

We could probably make it part of the Node Hot Swap, so that when a single node is tainted we may quickly find a replacement. 

Part of the task is to determine the scope:
- are we handling NoExecute, or NoSchedule taint too?
- do we have some delay?
- do we use NodeHotSwap

Despite the open questions, we should certainly improve the setup.

**Why is this needed**:

Currently, pods of such a workload get deleted (evicted) by kubernetes core, but the workload continues to "run", and Kueue's TAS cache still keeps space for the workload. 

This prevents starting the new high priority workload quickly.

Currently, we need to wait a couple of minutes for the waitForPodsReady.recoveryTimeout to evict such a workload.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-01-27T15:50:21Z · @mimowo labels: added `kind/feature`

### 2026-01-27T15:50:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8828#issuecomment-3805980500)

/assign @j-skiba

- 2026-01-27T15:50:39Z · @k8s-ci-robot (bot): @mimowo: GitHub didn't allow me to assign the following users: j-skiba. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have commented on thi… · [link](https://github.com/kubernetes-sigs/kueue/issues/8828#issuecomment-3805980756)

### 2026-01-27T15:50:44Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8828#issuecomment-3805981126)

cc @tenzen-y @gabesaba

### 2026-01-28T07:04:01Z · @j-skiba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8828#issuecomment-3809366082)

/assign

- 2026-01-28T07:04:03Z · @k8s-ci-robot assigned @j-skiba

### 2026-01-28T07:43:22Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8828#issuecomment-3809557429)

> Currently, pods of such a workload get deleted (evicted) by kubernetes core, but the workload continues to "run", and Kueue's TAS cache still keeps space for the workload.

IIUC, even if a node gets taints with NoSchedule, running workloads have never been evicted. 
Only when the cluster admins call `kubectl drain` command, the pods will be evicted which internally calls eviction API.

What does "kubernetes core" mean? Any cloud provider-specific extension you say?

### 2026-01-28T08:04:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8828#issuecomment-3809641724)

Yes, k8s core evicts pods running only to the NoExecute taint, and the code is in [TaintEviction controller](pkg/controller/tainteviction/taint_eviction.go).

For the NoSchedule taints the pods continue. So, here we can only evict the workload if we observe the Pods are not yet scheduled, or are evicted by some user tooling. Basically, if user deleted the pods manually or with tooling we know the pods will not get re-scheduled on the same nodes.

### 2026-01-28T17:11:15Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8828#issuecomment-3812649248)

> Yes, k8s core evicts pods running only to the NoExecute taint, and the code is in [TaintEviction controller](pkg/controller/tainteviction/taint_eviction.go).
> 
> For the NoSchedule taints the pods continue. So, here we can only evict the workload if we observe the Pods are not yet scheduled, or are evicted by some user tooling. Basically, if user deleted the pods manually or with tooling we know the pods will not get re-scheduled on the same nodes.

Yes, exactly. I was wondering which `effect` (NoSchedule, NoExecute) will you handle in this mechanism? If we are assuming only `NoExecute`, I'm fine with that. If you think handle NoSchedule as well, I think that we should avoid that to align with K8s scheduler mechanism.

Additionally, we probably need to consider how to handle `tolerationSeconds` in Pod which probably could be "delay" semantic or we might be able to introduce another Kueue specific delay mechanism.

### 2026-01-28T18:38:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8828#issuecomment-3813131755)

surely we handle both. 

We may need a prototype, but I think we dont even code specific to differentiate them. We can just react to terminatibg pods (or absent pods) on node which have taints which are not tolerated. 

Then in case of NoExecute it will trigger workload eviction, because NodeHotSwap will see multiple nodes like this. 

Similarly, in case of untolerated NoSchedule this will trigger workload eviction by NodeHotSwap if user evicts the Pods manually. If user does not evict the Pods manually, they will continue to run undisturbed.

### 2026-01-28T18:44:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8828#issuecomment-3813165524)

> Similarly, in case of untolerated NoSchedule this will trigger workload eviction by NodeHotSwap if user evicts the Pods manually. If user does not evict the Pods manually, they will continue to run undisturbed.

Basically LGTM. But how to block scheduling Pods by kube-scheduler after users issue eviction manually?
Do you assume to implement webhook mechanism for manually evicted pods which will inject a TAS scheduling gate?

### 2026-01-28T18:48:14Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8828#issuecomment-3813195094)

I might be missing something, but I think we dont need any special mechanism. If the new NoSchedule taint is untolerated kube-scheduler will not schedule the pods on the newly tainted nodes. It will also not schedule them on other pods due to the NodeSelector injected by TopologyUngater.

- 2026-02-02T10:14:33Z · @j-skiba referenced in PR [#8929](https://github.com/kubernetes-sigs/kueue/pull/8929)
- 2026-02-03T14:16:59Z · @j-skiba referenced in PR [#8964](https://github.com/kubernetes-sigs/kueue/pull/8964)
- 2026-02-05T06:34:33Z · @j-skiba referenced in PR [#8997](https://github.com/kubernetes-sigs/kueue/pull/8997)
- 2026-02-09T11:31:46Z · @mimowo referenced in issue [#9019](https://github.com/kubernetes-sigs/kueue/issues/9019)
- 2026-02-24T12:49:02Z · @j-skiba referenced in PR [#9450](https://github.com/kubernetes-sigs/kueue/pull/9450)
- 2026-04-28T19:46:38Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8828#issuecomment-4338543840)
- 2026-04-28T19:46:40Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-05-28T19:51:44Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/8828#issuecomment-4567667167)
- 2026-05-28T19:51:46Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-06-27T20:12:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/8828#issuecomment-4821141931)
- 2026-06-27T20:12:52Z · @kubernetes-prow closed this (not_planned)
- 2026-06-27T20:12:53Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/8828#issuecomment-4821143061)

### 2026-07-23T22:49:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8828#issuecomment-5064295268)

/remove-lifecycle rotten
It was actually done, eg https://github.com/kubernetes-sigs/kueue/pull/8997

- 2026-07-23T22:49:44Z · @kubernetes-prow labels: removed `lifecycle/rotten`
- 2026-07-23T22:49:51Z · @mimowo reopened this
- 2026-07-23T22:49:53Z · @mimowo closed this (completed)
