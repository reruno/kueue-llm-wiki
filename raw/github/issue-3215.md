---
kind: issue
number: 3215
title: "Add resource limits into ResourceGroup of ClusterQueue/Cohort"
url: "https://github.com/kubernetes-sigs/kueue/issues/3215"
state: closed
state_reason: not_planned
author: "FillZpp"
author_association: MEMBER
created: 2024-10-12T02:59:34Z
updated: 2025-03-13T08:14:11Z
closed: 2025-03-13T08:14:08Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["FillZpp", "KunWuLuan", "mimowo"]
mentioned: ["fillzpp", "kunwuluan", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #3215: Add resource limits into ResourceGroup of ClusterQueue/Cohort

## Description

**What would you like to be added**:

Maybe a `limits` field that can be added into `ResourceGroup` struct for `ClusterQueue` or the new `Cohort` CRD.

Like this:

```yaml
apiVersion: kueue.x-k8s.io/v1beta1
kind: ClusterQueue
spec:
  cohort: "foo"
  resourceGroups:
  - coveredResources: ["cpu", "memory", "nvidia.com/gpu"]
    limits:
      # maybe also limits to cpu/memory
      nvidia.com/gpu: 16
    flavors:
    - name: "group-0"
      resources:
      - name: "cpu"
        nominalQuota: 64
      - name: "memory"
        nominalQuota: 128Gi
      - name: "nvidia.com/gpu"
        nominalQuota: 8
    - name: "group-1"
      resources:
      - name: "cpu"
        nominalQuota: 32
      - name: "memory"
        nominalQuota: 64Gi
      - name: "nvidia.com/gpu"
        nominalQuota: 4
```

**Why is this needed**:

What we want is that even we have several flavors in a `ResourceGroup` which all have different nominalQuota/borrowingLimit and can borrow from another ClusterQueue with the same cohort, but we still need an overall limit for this `ResourceGroup` including all flavors used in it.

Does it make sense?

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-10-12T02:59:34Z · @FillZpp labels: added `kind/feature`

### 2024-10-14T03:33:41Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3215#issuecomment-2409877575)

Hi, @FillZpp , is borrowingLimit enough for the use cases?

### 2024-10-14T04:04:47Z · @FillZpp commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3215#issuecomment-2409901295)

> Hi, @FillZpp , is borrowingLimit enough for the use cases?

Unfortunately, no. Since I have multiple flavors with different borrowingLimit, I still need an overall resource limit of this ClusterQueue, which is probably less than the sumary of all flavors' nomialQuota+borrowingLimit.

### 2024-10-14T06:30:53Z · @KunWuLuan commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3215#issuecomment-2410149405)

Are limits larger than the sum of all flavors' nomialQuota?

### 2024-10-14T06:38:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3215#issuecomment-2410163734)

I suppose I see the use case, but in the example `resourceGroups.limits.gpu=16` is more than the total capacity of the flavors `12`. And there is no cohort, so IIUC the limit wouldn't be reached anyway. So, I'm not sure if the example is representative of your use case, is it?

### 2024-10-14T06:59:53Z · @FillZpp commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3215#issuecomment-2410197649)

@mimowo Oh, it does have a cohort and can borrow from another clusterqueue. It's just I simplified the yaml. Sorry for the confusion...

@KunWuLuan Not necessarily. Let's say maybe it has a total limit, but I can't clearly split its percentage for each flavors from the start, even for the nomialQuota. So that when some of the previous flavor's nomialQuota has been borrowed by another CQ, it can use more of the next flavor as possible, instead of reclaiming the borrowed resource.

- 2025-01-12T07:17:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3215#issuecomment-2585619113)
- 2025-01-12T07:17:09Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-02-11T07:48:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3215#issuecomment-2650042167)
- 2025-02-11T07:48:09Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-03-13T08:14:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3215#issuecomment-2720326722)
- 2025-03-13T08:14:08Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3215#issuecomment-2720327004)
- 2025-03-13T08:14:08Z · @k8s-ci-robot closed this (not_planned)
