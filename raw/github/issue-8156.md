---
kind: issue
number: 8156
title: "MultiKueue: Support label selector in MultiKueueConfig"
url: "https://github.com/kubernetes-sigs/kueue/issues/8156"
state: open
author: "hdp617"
author_association: CONTRIBUTOR
created: 2025-12-09T19:25:44Z
updated: 2026-04-18T09:13:56Z
closed: null
labels: ["kind/feature", "priority/important-longterm", "lifecycle/rotten", "area/multikueue"]
milestone: null
assignees: []
participants: ["hdp617", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #8156: MultiKueue: Support label selector in MultiKueueConfig

## Description

**What would you like to be added**:
Currently, MultiKueueConfig requires a list of clusters. 
```
apiVersion: kueue.x-k8s.io/v1beta2
kind: MultiKueueConfig
metadata:
  name: multikueue-test
spec:
  clusters:
  - multikueue-test-worker1
  - multikueue-test-worker2
```

When a new cluster is created or a cluster is deleted, user needs to manually update MultiKueueConfig. This can be addressed with supporting label selectors. Example of what the API could look like:
```
apiVersion: kueue.x-k8s.io/v1beta1
kind: MultiKueueConfig
metadata:
  name: multikueue-test
spec:
  affinity:
    clusterAffinity:
      requiredDuringSchedulingRequiredDuringExecution:
        clusterSelectorTerms:
        - matchExpressions:
          - labelSelector:
              key: environment
              operator: In
              values:
              - production
```

**Why is this needed**:
This feature will address worker cluster inventory management.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-12-09T19:25:45Z · @hdp617 labels: added `kind/feature`

### 2025-12-10T07:24:14Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8156#issuecomment-3635738888)

I think managing clusters with label selector is a good idea, but the clusterAffinity API looks like too complex for the use-case. IIUC this is by analogy to nodeAffinity in Pod.

So I would rather start with something lightweight like `clusterSelector` which is just a map labelKey -> labelValue, by analogy to Pod's nodeSelector.

In Pod we have both `nodeSelector` and `nodeAffinity`, but `nodeSelector` is preferred for simple use case like this one. If we have complex use cases we can later add `clusterAffinity`, but I don't see this justified yet.

### 2025-12-10T08:52:37Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8156#issuecomment-3636018467)

Instead of referencing directly ClusterProfile instances it seems to make sense to use MultiKueueCluster as the proxy layer where additional configuration can be added. 

I understand the desire to improve UX, but maybe better idea is to do https://github.com/kubernetes-sigs/kueue/issues/7716, because I imagine some users may want to use label selectors and use kubeconfigs via secrets instead of the ClusterProfiles.

### 2025-12-19T08:19:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8156#issuecomment-3674052957)

/area multikueue
/priority important-longterm

- 2025-12-19T08:19:21Z · @k8s-ci-robot labels: added `area/multikueue`, `priority/important-longterm`
- 2026-03-19T08:44:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8156#issuecomment-4088640927)
- 2026-03-19T08:44:23Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-18T09:13:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/8156#issuecomment-4273308860)
- 2026-04-18T09:13:55Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-12-16T17:02:10Z · @payjain referenced in issue [#7716](https://github.com/kubernetes-sigs/kueue/issues/7716)
