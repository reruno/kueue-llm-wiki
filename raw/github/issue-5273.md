---
kind: issue
number: 5273
title: "Respect PodDisruptionBudget"
url: "https://github.com/kubernetes-sigs/kueue/issues/5273"
state: closed
state_reason: not_planned
author: "Gab-Menezes"
author_association: NONE
created: 2025-05-17T03:14:36Z
updated: 2026-07-18T06:52:49Z
closed: 2026-07-18T06:52:49Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["Gab-Menezes", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 14
---

# Issue #5273: Respect PodDisruptionBudget

## Description

**What would you like to be added**: It would be nice for kueue to strictly respect PDBs, or at least be best effort (like the kube scheduler).

**Why is this needed**: Lets say you are running multiple production workloads with kueue and each has it's own priority. During some periods of high demand, low priority workloads can be completely evicted causing downtime.

So in the case where PDBs are respect (or at least best effort) could lead to kueue choosing other workloads in the same priority level. Leading to less degradation.

This feature could have a two modes:
* Best effort: Tries to find another workload in the same priority class or lower with budget to be evicted, if it can't find another workload the PDB will not be honored.
* Strict: Similar to best effort, but if it can find another workload the PDB will be honored and the preemptor would be gated, until one workload is allowed to be disrupted.

The strict version can be accomplished already with two separate workloads (one with high priority and one with the default priority) for the desired resource. In this case you can guarantee that at least the pods in the high priority are not evicted, but this feels clunky (because for example if you are using deployments now you need 2 deployments for the same thing).

**Completion requirements**:
* Support both modes (best effort, strict)

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-05-17T03:14:37Z · @Gab-Menezes labels: added `kind/feature`

### 2025-05-17T09:02:49Z · @Gab-Menezes commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5273#issuecomment-2888238245)

Now that I think about it, modeling around PDBs might the hard, maybe having a similar alternative for the workload world would be better, in this case a workload disruption budget (wdb).

- 2025-08-15T09:35:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5273#issuecomment-3191099933)
- 2025-08-15T09:35:52Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-08-15T11:17:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5273#issuecomment-3191286164)

/remove-lifecycle stale

- 2025-08-15T11:17:47Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-08-15T11:19:20Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5273#issuecomment-3191288575)

In this release cycle, we probably do not have enough capacity to consider this feature. But, the use case sounds reasonable. We could introduce a similar mechanism as the Pod PriorityClass: https://kubernetes.io/docs/concepts/scheduling-eviction/pod-priority-preemption/#poddisruptionbudget-is-supported-but-not-guaranteed

OTOH, I don't think that we should introduce `strict` mode to avoid bypassing the capacity and priority by users (due to PDB is namespace scoped resource).

### 2025-08-20T17:34:40Z · @Gab-Menezes commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5273#issuecomment-3207420475)

I think the strict mode has a very good and clear use and maybe worth considering.

Let's say you are using kueue as a way to manage production pods, but your cluster is running low in resources and you have a deployment workload A and B, you also use HPA.
Each pod from a deployment is considered a separate workload, you as the manager of the cluster would like to at least have 1 or 2 pods from B at all time to serve traffic.

Imagine the scenario where you have 10 cpus as quota, A and B request 1 cpu each. 
The current state is 6 A pods, 4 B pods. A's HPA decide to scale to 10, now all B pods will die, making the B service unavailable.
If we have the strict mode this would be prevented.

### 2025-08-21T19:03:58Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5273#issuecomment-3211758986)

> I think the strict mode has a very good and clear use and maybe worth considering.
> 
> Let's say you are using kueue as a way to manage production pods, but your cluster is running low in resources and you have a deployment workload A and B, you also use HPA. Each pod from a deployment is considered a separate workload, you as the manager of the cluster would like to at least have 1 or 2 pods from B at all time to serve traffic.
> 
> Imagine the scenario where you have 10 cpus as quota, A and B request 1 cpu each. The current state is 6 A pods, 4 B pods. A's HPA decide to scale to 10, now all B pods will die, making the B service unavailable. If we have the strict mode this would be prevented.

That means that application developer bypass the quota management which means other users's workload will be preempted by the apprication with strict mode. We never allow them. Application developer should use proper priority for the Deployment.

Additionally, we have Node failure handling mechanism powered by TAS which could be handled by cluster admins. If they want to keep QuotaReservation on Node disruption, they should rely on the TopologyAwareScheduling Node failure handling (`TASFailedNodeReplacement` and `TASFailedNodeReplacementFailFast` FGs).

- 2025-11-19T19:57:15Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5273#issuecomment-3554402864)
- 2025-11-19T19:57:17Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-11-19T21:08:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5273#issuecomment-3554639700)

/remove-lifecycle stale

- 2025-11-19T21:08:25Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-02-17T21:18:11Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5273#issuecomment-3917137026)
- 2026-02-17T21:18:13Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-02-18T05:38:34Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5273#issuecomment-3918816133)

/remove-lifecycle stale

- 2026-02-18T05:38:37Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-05-19T05:46:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5273#issuecomment-4484788110)
- 2026-05-19T05:46:55Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-06-18T06:17:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5273#issuecomment-4738622562)
- 2026-06-18T06:17:35Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-07-18T06:52:44Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5273#issuecomment-5010305285)
- 2026-07-18T06:52:49Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5273#issuecomment-5010305528)
- 2026-07-18T06:52:49Z · @kubernetes-prow closed this (not_planned)
- 2026-11-17T00:46:54Z · @kckang1103 referenced in PR [#18930](https://github.com/kubernetes-sigs/kueue/pull/18930)
- 2026-11-30T23:00:41Z · @kckang1103 referenced in PR [#20061](https://github.com/kubernetes-sigs/kueue/pull/20061)
