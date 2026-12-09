---
kind: issue
number: 3526
title: "Support log retrieval on MultiKueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/3526"
state: open
author: rochaporto
author_association: CONTRIBUTOR
created: 2024-11-13T14:35:13Z
updated: 2026-10-17T22:29:01Z
closed: null
labels: ["kind/feature", "priority/important-soon", "lifecycle/rotten", "area/multikueue"]
milestone: null
assignees: ["Horiodino"]
participants: ["asaiacai", "donggrame", "Horiodino", "mimowo", "rochaporto", "tenzen-y", "tskillian"]
mentioned: ["mwielgus", "mwysokin", "tskillian"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 4
comments: 28
---

# Issue #3526: Support log retrieval on MultiKueue

## Description

**What would you like to be added**:

We would like to be able to retrieve logs from MultiKueue workloads, directly from the master cluster.

**Why is this needed**:

Multiple tools running on top of Kubernetes rely on the log retrieval API to give live feedback to users.

Examples include:
* The GitLab CI Kubernetes executor (https://docs.gitlab.com/runner/executors/kubernetes/) relies on the logs functionality to provide CI job logs to the users
* The Kubeflow jobs also integrate with log retrieval to display live feedback to users in the different dashboards ()

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-11-13T14:35:13Z · @rochaporto labels: added `kind/feature`

### 2024-11-25T18:15:47Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-2498724130)

/assign

- 2024-11-25T18:15:50Z · @k8s-ci-robot assigned @Horiodino

### 2024-11-26T03:18:25Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-2499566078)

Note that this needs for KEP, first.

### 2024-11-26T08:10:55Z · @rochaporto commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-2499939037)

> Note that this needs for KEP, first.

Should i help with this? Happy to join a meeting and discuss the use case in more detail if needed.

### 2024-11-26T11:59:50Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-2500526814)

Hii ,Please let me know if there's an opportunity for me to assist or join any discussions related to this enhancement.

### 2024-12-03T22:33:59Z · @asaiacai commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-2515688972)

likewise, i am interested in this feature/enhancement.

### 2024-12-04T19:29:20Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-2518385915)

My first key question is the interface where we expose Worker clusters logs in the Management cluster. `kubectl logs`? dedicated Web console? or cli tools?

### 2024-12-04T20:21:17Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-2518482257)

i believe we should expose a centralized API endpoint in the management cluster . This would allow tools like GitLab CI or Kubeflow to integrate easily without requiring direct access to worker clusters. Additionally, this approach would make it reliable and flexible for others to add a web console or CLI tools for log retrieval and interaction as needed. What you think !

- 2025-01-14T08:07:18Z · @mimowo referenced in issue [#3802](https://github.com/kubernetes-sigs/kueue/issues/3802)
- 2025-03-04T20:41:15Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-2698855417)
- 2025-03-04T20:41:18Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-03-04T20:47:17Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-2698867767)

/remove-lifecycle stale

- 2025-03-04T20:47:19Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-06-02T20:52:04Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-2932448246)
- 2025-06-02T20:52:06Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-03T06:59:28Z · @rochaporto commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-2933786189)

/remove-lifecycle stale

This is still required, we can look into helping out with the implementation as well.

- 2025-06-03T06:59:31Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-07-24T21:19:13Z · @tskillian commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-3114997335)

Looking beyond just logs - my company couldn't use multikueue because we also needed exec, attach, and metrics to be visible for each pod in the kubernetes cluster. What we did is combined usage of kueue with [virtual kubelet](https://virtual-kubelet.io/) and it's been working great so far - we're sharing thousands of GPU devices across clutster boundaries and virtual kubelet is such a good "drop in" replacement that most people don't even realize anything has changed for them.

I think using virtual kubelet in this matter would be a more "kubernetes" based approach - everything works just as if your pods were running on your cluster.

### 2025-08-06T12:04:41Z · @rochaporto commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-3159887840)

> Looking beyond just logs - my company couldn't use multikueue because we also needed exec, attach, and metrics to be visible for each pod in the kubernetes cluster. What we did is combined usage of kueue with [virtual kubelet](https://virtual-kubelet.io/) and it's been working great so far - we're sharing thousands of GPU devices across clutster boundaries and virtual kubelet is such a good "drop in" replacement that most people don't even realize anything has changed for them.
> 
> I think using virtual kubelet in this matter would be a more "kubernetes" based approach - everything works just as if your pods were running on your cluster.

Do you have more details on this setup? This was part of the initial discussion, to have a virtual kubelet like implementation that would expose logs/exec.

### 2025-09-10T06:38:11Z · @donggrame commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-3273511247)

@tskillian Would you mind sharing the setup in detail?

### 2025-09-10T14:20:23Z · @tskillian commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-3275206792)

Sure - happy to share more details on our setup.

At a high level, we have virtual kubelets (VK) running as an addon in manager clusters, where each VK represents a resource flavor that exists a worker cluster.

Kueue is responsible for scheduling pods to these VKs. Once a workload is admitted into a specific resource flavor by kueue, the corresponding pod(s) is scheduled onto the VK node. From there, our VK provider creates a corresponding "remote" pod in   the worker cluster and continuously syncs pod status back to the manager cluster.

Operationally, the VK provider serves as a proxy layer. For example:
- When Kubernetes queries logs, metrics, or issues an exec request, the VK just forwards those calls to the appropriate kubelet in the worker cluster.
- This means teams can continue using standard tooling (e.g., kubectl logs, kubectl exec, HPA, etc.) as if the workloads were running on the manager cluster, even though they’re actually running on the worker cluster.

This setup lets us cleanly separate concerns:
- Kueue handles queueing, fairness, and quota enforcement across all compute.
- Virtual Kubelets abstract away the multi-cluster execution.
- Teams don’t need to know which cluster their Pods are running on, it "just works".

We’ve been able to share over 10,000 GPUs across clusters with this setup, greatly increasing our utilization while still ensuring critical workloads get the compute they need before others.

Happy to share more details if it'd be helpful.

### 2025-09-11T04:40:31Z · @donggrame commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-3277450635)

@tskillian 
Thanks for your input. It is already very helpful. I tried to replicate the environment and it just works as you said.

I also wonder if you use TAS (Topology Aware Scheduling) feature in Kueue. VK seems to aggregate all the nodes in a cluster into a single virtual kubelet which means Kueue has no information whatsoever about underlining topology of the VK cluster. Are you happened to have any workarounds, like creating VK for each node?

### 2025-09-12T15:33:54Z · @tskillian commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-3285747603)

We basically collapse specific node pools into a single VK and do not currently use TAS, but you could have a VK per "physical" node too if you wanted so you could use TAS - just depends on how the VK provider is implemented.

You may also be able to "reverse" the direction here, where workloads are replicated to the worker cluster for TAS first and then after those pods are created there, corresponding pods are created/scheduled to the VK on the manager cluster to enable metrics/logs/etc..

- 2025-12-11T15:34:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-3642494624)
- 2025-12-11T15:34:38Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-12-11T15:41:07Z · @rochaporto commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-3642522596)

We're still interested in this feature and can commit some resources to get it implemented.

### 2025-12-19T08:28:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-3674083252)

/area multikueue
/priority important-soon

- 2025-12-19T08:28:24Z · @k8s-ci-robot labels: added `area/multikueue`, `priority/important-soon`

### 2025-12-19T08:28:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-3674083928)

cc @mwielgus

### 2025-12-19T08:28:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-3674084173)

cc @mwysokin

- 2026-01-18T09:03:18Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-3765079553)
- 2026-01-18T09:03:20Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-01-18T09:21:01Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-3765093502)

/remove-lifecycle rotten

- 2026-01-18T09:21:04Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-04-18T10:15:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-4273421262)
- 2026-04-18T10:15:55Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-20T08:05:56Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-4278883844)

/remove-lifecycle stale

- 2026-04-20T08:05:58Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-07-19T08:17:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-5015000944)
- 2026-07-19T08:17:49Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-10-17T22:28:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3526#issuecomment-6242283285)
- 2026-10-17T22:29:00Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
