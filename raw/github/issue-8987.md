---
kind: issue
number: 8987
title: "Can \"Cannot specify MultiKueue AdmissionCheck per flavor\" constraint be relaxed?"
url: "https://github.com/kubernetes-sigs/kueue/issues/8987"
state: open
author: "fg91"
author_association: CONTRIBUTOR
created: 2026-02-04T14:49:22Z
updated: 2026-11-29T22:19:08Z
closed: null
labels: ["kind/feature", "priority/important-longterm", "lifecycle/rotten", "area/multikueue"]
milestone: null
assignees: []
participants: ["Dasmat13", "fg91", "mimowo", "olekzabl"]
mentioned: ["ichekrygin", "kshalot", "olekzabl", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 12
---

# Issue #8987: Can "Cannot specify MultiKueue AdmissionCheck per flavor" constraint be relaxed?

## Description

I would like to understand whether we can relax the constraint that the MultiKueue admission check cannot be applied per flavour because applying per flavor would in fact work in my tests.

I would like to achieve the following:

```yaml
kind: ClusterQueue
metadata:
   ...
spec:
  admissionChecksStrategy:
    admissionChecks:
    - name: multi-kueue
      onFlavors:
      - nvidia-l4-flex
  resourceGroups:
  - coveredResources:
    - nvidia.com/gpu
    ...
    flavors:
    - name: nvidia-l4-on-demand
      resources:
      - name: nvidia.com/gpu
        nominalQuota: "1"
      ...
    - name: nvidia-l4-flex
      resources:
      - name: nvidia.com/gpu
        nominalQuota: 10k
      ...
```

If there is still gpu quota in the manager cluster (set to 1 in the example), use it. If there is no more quota, move to MultiKueue.

Currently, when applying this `ClusterQueue`, it becomes pending and won't admit workloads due to this constraint:

```console
Cannot specify MultiKueue AdmissionCheck per flavor
```

However, when modifying the controller code as follows ...

* Remove the check `len(c.perFlavorMultiKueueAdmissionChecks) > 0 ||` [here](https://github.com/kubernetes-sigs/kueue/blob/9c1be20a3d390f398ca3059e545b85010a5a8f88/pkg/cache/scheduler/clusterqueue.go#L217C3-L217C51)
* Remove `if len(c.perFlavorMultiKueueAdmissionChecks) > 0 { messages = append(messages, fmt.Sprintf("Cannot specify MultiKueue AdmissionCheck ...` [here](https://github.com/kubernetes-sigs/kueue/blob/9c1be20a3d390f398ca3059e545b85010a5a8f88/pkg/cache/scheduler/clusterqueue.go#L292)

... the behaviour is exactly as I would expect:

* Quota in manager cluster 1, launch 4 pods, one is admitted in manager, 3 go to multi kueue worker clusters
* Quota in manager cluster 0, launch 4 pods, all go for worker clusters
* ...

I would like to understand whether this constraint might not be necessary anymore, hence a "Clean Up Request" issue, or whether I'm overlooking something else.

If this can in fact be relaxed, I'd be happy to make a PR.

## Timeline

- 2026-02-04T14:49:24Z · @fg91 labels: added `kind/cleanup`

### 2026-02-04T15:33:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8987#issuecomment-3848148821)

Hopefully, but it is not that easy because the 'managedBy' field on a Job is immutable, and this field is injected at the job creation time based on the targeted CQ.

 I can see two approaches:
1. instead of using the managedBy field use scheduling gates which are injected at admission time similarly as we do for TAS scheduling gates
2. support for role sharing of a cluster, so that manager can be one of the workers. In that case we would create a copy of the Job on the manager cluster, with cleared managedBy field, and thus run it locally. 

For 2. I imagine we need some mapping between CQ and Job names, otherwise we will have a conflict that the Job already exists, when attempting to  create the mirror copy of the Job on the same cluster.

Both 1. and 2. are actually some form of role sharing by the manager. 

cc @tenzen-y @olekzabl @kshalot

### 2026-02-04T15:34:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8987#issuecomment-3848151667)

cc @ichekrygin

### 2026-02-04T17:35:27Z · @fg91 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8987#issuecomment-3848798567)

>  it is not that easy because the 'managedBy' field on a Job is immutable, and this field is injected at the job creation time based on the targeted CQ.

I overlooked this - I was testing this with pods and they of course use scheduling gates so there this issue doesn't appear.

When I try the same with e.g. a RayJobs, the ones the manager cluster has quota for stay unscheduled in the manager cluster because as you said the controller has been disabled for them.

Thanks for explaining what I overlooked!

### 2026-02-04T19:07:59Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8987#issuecomment-3849242445)

Nice so it shows that (1.) can work, and we already do it for Pod groups.

Maybe we could make it configurable to use scheduling gates for MultiKueue, then I believe it should be possible. It requires some more discussion, if you need it then I would suggest proposing the topic for wg-batch

### 2026-02-04T20:37:32Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8987#issuecomment-3849626841)

Nit on metadata: for me, it feels like a feature request, not a cleanup.

### 2026-02-04T21:33:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8987#issuecomment-3849856138)

For sure
/remove-kind cleanup
/kind feature
/priority important-longterm

- 2026-02-04T21:34:02Z · @k8s-ci-robot labels: added `kind/feature`, `priority/important-longterm`; removed `kind/cleanup`

### 2026-02-16T10:48:47Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8987#issuecomment-3907762523)

/area multikueue

- 2026-02-16T10:48:50Z · @k8s-ci-robot labels: added `area/multikueue`
- 2026-05-17T11:20:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8987#issuecomment-4470413608)
- 2026-05-17T11:20:52Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-06-16T12:01:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/8987#issuecomment-4718492410)
- 2026-06-16T12:01:24Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-08-01T21:26:57Z · @Dasmat13 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8987#issuecomment-5153516656)

/remove-lifecycle rotten

- 2026-08-01T21:26:59Z · @kubernetes-prow labels: removed `lifecycle/rotten`
- 2026-10-30T21:34:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8987#issuecomment-6533939104)
- 2026-10-30T21:34:42Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-11-29T22:19:04Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/8987#issuecomment-7263577590)
- 2026-11-29T22:19:07Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-12-18T08:11:17Z · @payjain referenced in issue [#6118](https://github.com/kubernetes-sigs/kueue/issues/6118)
