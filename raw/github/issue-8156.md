---
kind: issue
number: 8156
title: "MultiKueue: Support label selector in MultiKueueConfig"
url: "https://github.com/kubernetes-sigs/kueue/issues/8156"
state: open
author: "hdp617"
author_association: CONTRIBUTOR
created: 2025-12-09T19:25:44Z
updated: 2026-12-18T11:21:40Z
closed: null
labels: ["kind/feature", "priority/important-longterm", "area/multikueue"]
milestone: null
assignees: ["payjain"]
participants: ["hdp617", "mimowo", "payjain"]
mentioned: ["mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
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
- 2026-12-18T02:51:54Z · @payjain referenced in issue [#21398](https://github.com/kubernetes-sigs/kueue/issues/21398)

### 2026-12-18T08:04:34Z · @payjain commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8156#issuecomment-7834369116)

/remove-lifecycle rotten

Building on @mimowo's direction above (a `nodeSelector`-style map, with MultiKueueCluster as the layer the selector matches), here is a sketch. KEP-693 already lists "Handle large number of clusters via selectors" as a [follow-up](https://github.com/kubernetes-sigs/kueue/blob/95513ddbbd1839e88f2edbc71ff4edb42e287669/keps/693-multikueue/README.md#L528).

```yaml
apiVersion: kueue.x-k8s.io/v1beta2
kind: MultiKueueConfig
metadata:
  name: multikueue-test
spec:
  clusterSelector:
    environment: production
```

- The selector matches `MultiKueueCluster` labels, so it works the same for kubeconfig-Secret clusters and ClusterProfile clusters. With #7716 (MultiKueueClusters generated from ClusterProfiles), the generated MultiKueueCluster could carry the ClusterProfile's labels, so ClusterProfile users get the same UX without Kueue selecting ClusterProfiles directly.
- `clusters` and `clusterSelector` are mutually exclusive (CEL rule); `clusters` becomes optional, which only relaxes validation.
- Order: the Incremental dispatcher follows the list order when `MultiKueueIncrementalDispatcherRespectConfigOrder` is on (Beta, default on). A selector has no order, so matched clusters would be sorted by name, which is what the dispatcher does with that gate off.
- A cluster that stops matching is handled like a cluster removed from `clusters` today: no new dispatches, and a workload already admitted there keeps running ([workload.go](https://github.com/kubernetes-sigs/kueue/blob/95513ddbbd1839e88f2edbc71ff4edb42e287669/pkg/controller/admissionchecks/multikueue/workload.go#L583-L585)).
- New Alpha gate, off by default.

Two things the implementation has to change, found while checking the code:
1. Zero matches must make the AdmissionCheck inactive. Today CRD validation (`+required`, `MinItems=1`) prevents an empty list; if the list is empty, the AdmissionCheck reconciler reports `Active=True` (checked with a unit test against main).
2. A label change on a MultiKueueCluster must requeue the configs it now matches or stopped matching. Today both the AdmissionCheck and CapacityProvider controllers find configs through a field index on `spec.clusters`, and requeue on a MultiKueueCluster update only when its `Active` condition changes (or, for the CapacityProvider, when deletion starts). A unit test against main confirms a label-only change requeues nothing.

This is separate from the per-Workload `clusterSelector` in the composable dispatcher KEP (#10784): that one filters within a config's clusters, while this one decides which clusters are in the config. Both read MultiKueueCluster labels.

Questions before writing it up:
1. Mutually exclusive with `clusters`, or allow both (explicit list first, then matches)?
2. Is sorting matches by name OK?
3. Should this go into the KEP-693 update I plan for #7716, or a separate KEP?

I'm happy to write it once the direction is clear.

- 2026-12-18T08:04:37Z · @kubernetes-prow labels: removed `lifecycle/rotten`

### 2026-12-18T08:09:03Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8156#issuecomment-7834474899)

1. i would start with mutualliz exlusive. we can relax when use cases show up.
2. yes, unless you have a better idea, i dont for now
3. separate

### 2026-12-18T11:21:36Z · @payjain commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8156#issuecomment-7838870837)

Thanks @mimowo, I will write the KEP along those lines.

/assign

- 2026-12-18T11:21:39Z · @kubernetes-prow assigned @payjain
