---
kind: issue
number: 7433
title: "See a pod admitted but still schedule gated"
url: "https://github.com/kubernetes-sigs/kueue/issues/7433"
state: closed
state_reason: not_planned
author: amy
author_association: MEMBER
created: 2025-10-29T20:19:47Z
updated: 2026-03-29T21:56:59Z
closed: 2026-03-29T21:56:59Z
labels: ["kind/bug", "lifecycle/rotten"]
milestone: null
assignees: ["amy"]
participants: ["amy", "kannon92"]
mentioned: ["ichekrygin", "kannon92", "mimowo", "mwielgus"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 12
---

# Issue #7433: See a pod admitted but still schedule gated

## Description

**What happened**:

We see that a workload is admitted but the underlying pod still schedulegated.

**What you expected to happen**:
Either:
1. workload for pod is admitted and the underlying pod is `Pending`
2. OR workload for pod is not admitted

**How to reproduce it (as minimally and precisely as possible)**:

**Anything else we need to know?**:
Potential problems: 
- the update for admission and schedulegate removal should happen atomically
- potentially an issue where kubernetes api will reject future changes to pod if you have previously changed a field outside of an allowed list of fields in the spec. (But overall for this, if kubernetes API fails, we want admission to fail as well)

Keep in mind: ScheduleGate cannot be re-added if its already been removed. So probably we don't need to look through any update path. 

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-10-29T20:19:48Z · @amy labels: added `kind/bug`

### 2025-10-29T20:21:31Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7433#issuecomment-3463772287)

cc/ ^ @mwielgus @ichekrygin

### 2025-10-29T22:21:24Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7433#issuecomment-3464470487)

Do you by chance have more info on how to reproduce this?

I've seen some issues where scheduling gates updates get rejected and that may not reflect the correct update.

I've also seen this behavior if you have multiple scheduling gates.

### 2025-10-29T22:22:52Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7433#issuecomment-3464481094)

For Openshift we get these problems for scc rules if we don't specify the right pod security context for raw pods and the admission plugin rejects the update of the pod.

### 2025-10-30T17:57:37Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7433#issuecomment-3469342187)

> Do you by chance have more info on how to reproduce this?

no sorry 🥲 For us it was some storage thing. I don't know if the actual issue is as relevant. The main issue is why Kueue isn't doing the right thing. 

> have multiple scheduling gates

wait whats this one? As in, what do you mean by multiple? @kannon92

### 2025-10-30T18:14:04Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7433#issuecomment-3469399093)

> wait whats this one? As in, what do you mean by multiple? @kannon92

Scheduling gates are a list of strings.

Kueue adds one but if a pod has other scheduling gates I think kueue thinks it admitted the workload.

### 2025-10-30T18:29:26Z · @amy commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7433#issuecomment-3469476600)

Ah I see this: https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/jobs/pod/pod_controller.go#L1403
Where yeah it probably just checks if it gates/ungates `"kueue.x-k8s.io/admission"` 

@mimowo @kannon92 Before admission, do you think it makes sense to add an admission check:
- there's no remaining scheduling gates besides the kueue one?

/assign

- 2025-10-30T18:29:28Z · @k8s-ci-robot assigned @amy

### 2025-10-30T19:38:39Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7433#issuecomment-3469767249)

> Ah I see this: https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/jobs/pod/pod_controller.go#L1403 Where yeah it probably just checks if it gates/ungates `"kueue.x-k8s.io/admission"`
> 
> [@mimowo](https://github.com/mimowo) [@kannon92](https://github.com/kannon92) Before admission, do you think it makes sense to add an admission check:
> 
> * there's no remaining scheduling gates besides the kueue one?
> 
> /assign

I think a gate is added in cases of ManagedJobsWithoutQueueName.

I would think that maybe we should make kueue check all the scheduling gates and if there are other ones it shouldn't mark the workload as admitted.

### 2025-10-30T20:19:22Z · @amy commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7433#issuecomment-3469940353)

> I think a gate is added in cases of ManagedJobsWithoutQueueName.

We heavily see ScheduleGated because we use the pod/podgroup workload type. So we send the pod (with Kueue annotations/labels) first. Then Kueue creates the workload from those annotations. So those pods are first `ScheduleGated` by Kueue until admission. Once ungated, we see the pods go to `Pending` then `Running` (with various failure reasons in the Pending phase from k8s)

But yeah, I'd like to propose adding an admission check
> add an admission check:
there's no remaining scheduling gates besides the kueue one?

- 2026-01-28T21:12:01Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7433#issuecomment-3813957345)
- 2026-01-28T21:12:04Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-02-26T00:32:50Z · @amy referenced in issue [#9482](https://github.com/kubernetes-sigs/kueue/issues/9482)
- 2026-02-27T21:27:38Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7433#issuecomment-3975168535)
- 2026-02-27T21:27:41Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-03-29T21:56:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/7433#issuecomment-4151167121)
- 2026-03-29T21:56:59Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/7433#issuecomment-4151167246)
- 2026-03-29T21:56:59Z · @k8s-ci-robot closed this (not_planned)
