---
kind: issue
number: 5787
title: "Update queueing strategy API comments for the 2-phase Admission"
url: "https://github.com/kubernetes-sigs/kueue/issues/5787"
state: closed
state_reason: not_planned
author: "tenzen-y"
author_association: MEMBER
created: 2025-06-27T14:30:28Z
updated: 2026-03-06T08:29:47Z
closed: 2026-03-06T08:29:46Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: ["tenzen-y"]
participants: ["mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 10
---

# Issue #5787: Update queueing strategy API comments for the 2-phase Admission

## Description

**What happened**:
The SecondPass scheduling mechanism takes head workloads from ClusterQueue heads and the second pass queue in https://github.com/kubernetes-sigs/kueue/blob/5665ed27860264ee482c7270fa8627b8e2719a73/pkg/queue/manager.go#L650-L651.

For the BestEffort FIFIO strategy, this sounds reasonable since the strategy allows Kueue to admit following workloads when the head workload is inadmissible.

However, in the StrictFIFO strategy, if there are any workloads in the second pass queue, queueManager should not take the following workloads from the clusterQueue to guarantee the order strictly.

**What you expected to happen**:
In the strict FIFO strategy mode, Kueue must always admit the head workload first.

**How to reproduce it (as minimally and precisely as possible)**:

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-06-27T14:30:29Z · @tenzen-y labels: added `kind/bug`

### 2025-06-27T14:44:28Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5787#issuecomment-3013327738)

I'm not understanding why this is a bug.

I think BestEffortFIFO and StrictFIFO are meant to control quota reservation. In case of the second pass of scheduling the workloads already have quota reserved. Note that, even before introduction of the second pass of scheduling the admission of workload was gated by the AdmissionChecks, and workload would be admitted independently of BestEffort / StrictFIFO as soon as all checks were green. I think this is similar case here.

For example, even without the second scheduling pass, you can have a Provisioning flavor in the StrictFIFO queue, and two workloads in the queue: wl1 (queued first), wl2 (queued second).

1. wl1 is queud, then wl2
2. wl1 has quota reserved and starts to wait for AC
3. wl2 has quota reserved and starts to wait for AC
4. wl2 is admitted before wl1 because the AC provisioned first, before AC for wl1 (this is likely to happen, for example it requested fewer nodes)
5. wl1 is admitted now once its AC provisioned

So, the order of getting quota was FIFO, but not admission.

### 2025-06-27T16:40:54Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5787#issuecomment-3013691864)

> So, the order of getting quota was FIFO, but not admission.

Yes, that's right for AC case.
Especially, in the step 5, wl1 will be admitted by workload-controller instead of scheduler since the quota reserved workload is not considered as an inadmissible workload.

I assumed that SecondPass scheduling admission (not quota reservation) still depends on FIFO. However, if we can define the queueing strategy is respected only for quota reservation, not admission, we should update the API comment and documentations: 

- https://github.com/kubernetes-sigs/kueue/blob/adee4646e2d3a4dc92597388cfa527b72e13647a/apis/kueue/v1beta1/clusterqueue_types.go#L81-L94
- https://kueue.sigs.k8s.io/docs/concepts/cluster_queue/#queueing-strategy

### 2025-06-27T16:49:22Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5787#issuecomment-3013730126)

/remove-kind bug
/kind cleanup

/retitle Update queueing strategy API comments for the 2-phase Admission

- 2025-06-27T16:49:24Z · @k8s-ci-robot changed the title from "SecondPass scheduling: Violate the StrictFIFO queue strategy"
- 2025-06-27T16:49:25Z · @k8s-ci-robot labels: added `kind/cleanup`; removed `kind/bug`

### 2025-06-30T15:26:18Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5787#issuecomment-3019615558)

/assign

- 2025-06-30T15:26:20Z · @k8s-ci-robot assigned @tenzen-y
- 2025-09-28T15:37:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5787#issuecomment-3343773591)
- 2025-09-28T15:38:00Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-10-07T08:16:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5787#issuecomment-3375715076)

/remove-lifecycle stale

- 2025-10-07T08:16:31Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-01-05T08:23:11Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5787#issuecomment-3709391505)
- 2026-01-05T08:23:13Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-02-04T08:26:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5787#issuecomment-3846041934)
- 2026-02-04T08:26:42Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-03-06T08:29:40Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5787#issuecomment-4010314898)
- 2026-03-06T08:29:46Z · @k8s-ci-robot closed this (not_planned)
- 2026-03-06T08:29:47Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5787#issuecomment-4010315317)
