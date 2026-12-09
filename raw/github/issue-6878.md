---
kind: issue
number: 6878
title: "How to calculate custom resources for a `ClusterQueue`?"
url: "https://github.com/kubernetes-sigs/kueue/issues/6878"
state: closed
state_reason: completed
author: "calvin0327"
author_association: NONE
created: 2025-09-17T07:32:00Z
updated: 2025-12-19T01:59:49Z
closed: 2025-12-19T01:59:49Z
labels: ["kind/support"]
milestone: null
assignees: []
participants: ["calvin0327", "ichekrygin", "kannon92", "mbobrovskyi", "mimowo", "sohankunkerkar"]
mentioned: ["calvin0327", "dgrove-oss", "kannon92", "mbobrovskyi", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 14
---

# Issue #6878: How to calculate custom resources for a `ClusterQueue`?

## Description

I have configured some custom resources in the `ClusterQueue`, e.g `nvidia.com/gpu` and `nvidia.com/gpumem`:

```yaml
apiVersion: kueue.x-k8s.io/v1beta1
kind: ClusterQueue
metadata:
  name: default-queue
spec:
  namespaceSelector: {}
  resourceGroups:
  - coveredResources:
    - nvidia.com/gpu
    - nvidia.com/gpumem
    flavors:
    - name: hami-flavor
      resources:
      - name: nvidia.com/gpu
        nominalQuota: 2
      - name: nvidia.com/gpumem
        nominalQuota: 2048
```

And I apply a deployment:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: gpu-burn
  namespace: kueue-test
  labels:
    kueue.x-k8s.io/queue-name: user-queue
spec:
  replicas: 1
  selector:
    matchLabels:
      app-name: gpu-burn
  template:
    metadata:
      labels:
        app-name: gpu-burn
    spec:
      containers:
      - args:
        - while :; do /app/gpu_burn 300 || true; sleep 300; done
        command:
        - /bin/sh
        - -lc
        image: oguzpastirmaci/gpu-burn:latest
        imagePullPolicy: IfNotPresent
        name: main
        resources:
          limits:
            nvidia.com/gpu: "2"
            nvidia.com/gpumem: "1024"
          requests:
            nvidia.com/gpu: "2"
            nvidia.com/gpumem: "1024"
```

My expected result: This workload consumes 2 GPUs and 2 multiplied by 1024 of gpu memory（2048）, with no resources remaining in this ClusterQueue.

But the current result is: there is still 1024 GPU memory remaining in the ClusterQueue. This is because only a subtraction operation is performed on each individual resource.

What can I do now to meet my requirements? Thank you all very much for your help.

## Timeline

- 2025-09-17T07:32:02Z · @calvin0327 labels: added `kind/support`
- 2025-09-17T07:38:47Z · @calvin0327 referenced in PR [#6857](https://github.com/kubernetes-sigs/kueue/pull/6857)

### 2025-09-17T07:41:37Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6878#issuecomment-3301706317)

In clusterQueue, you have 2048, while the deployment has 1024 with one replica. Since 1 replica * 1024 = 1024, this appears correct.

### 2025-09-17T07:45:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6878#issuecomment-3301719966)

Yes, this is WAI for resources in Kueue. Could you just say in your workload?

```yaml
        resources:
          requests:
            nvidia.com/gpu: "2"
            nvidia.com/gpumem: "2048"
```

### 2025-09-17T07:47:10Z · @calvin0327 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6878#issuecomment-3301735299)

@mbobrovskyi Thank you for your reply. 

 In HAMi, `nvidia.com/gpumem` represents that 1024 MB of GPU memory is allocated per GPU. If `nvidia.com/gpu` is set to 2, it means a total of 2 * 1024 = 2048 MB of GPU memory is allocated.

### 2025-09-17T07:55:37Z · @calvin0327 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6878#issuecomment-3301773863)

> Yes, this is WAI for resources in Kueue. Could you just say in your workload?
> 
>         resources:
>           requests:
>             nvidia.com/gpu: "2"
>             nvidia.com/gpumem: "2048"

@mimowo If resources are requested in this way, it means the workload requires a total of 2 * 2048 = 4096 MB of GPU memory in HAMi，I'm wondering how I can implement such a requirement in Kueue so that HAMi can use Kueue seamlessly.

### 2025-09-17T07:55:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6878#issuecomment-3301774803)

I see, so if you set `nvidia.com/gpumem: "2048"` then quota will behave ok, but the Pod will remain Pending because kube-scheduler (or its GPU plugin) will not find a single GPU with 2048.

### 2025-09-17T07:58:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6878#issuecomment-3301784814)

Maybe (brainstoriming) there should be 3 resources:
```
        nvidia.com/gpu: "2"
        nvidia.com/gpumem: "1024" // used by the driver per GPU
        gpumem-total: "2048" // used by Kueue quota management
```
but I'm not totally sure, maybe COnfigurableResourceTransformations could also be helpful. cc @dgrove-oss

### 2025-09-17T08:02:37Z · @calvin0327 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6878#issuecomment-3301800166)

> I see, so if you set `nvidia.com/gpumem: "2048"` then quota will behave ok, but the Pod will remain Pending because kube-scheduler (or its GPU plugin) will not find a single GPU with 2048.

Yes, Yes, therefore, I want the quota deduction to be calculated as follows: `nvidia.com/gpumem` = `nvidia.com/gpu` * `nvidia.com/gpumem`

### 2025-09-17T08:03:05Z · @calvin0327 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6878#issuecomment-3301801728)

> Maybe (brainstoriming) there should be 3 resources:
> 
> ```
>         nvidia.com/gpu: "2"
>         nvidia.com/gpumem: "1024" // used by the driver per GPU
>         gpumem-total: "2048" // used by Kueue quota management
> ```
> 
> but I'm not totally sure, maybe COnfigurableResourceTransformations could also be helpful. cc [@dgrove-oss](https://github.com/dgrove-oss)

@mimowo Thanks.

- 2025-09-18T09:17:07Z · @calvin0327 referenced in PR [#6907](https://github.com/kubernetes-sigs/kueue/pull/6907)

### 2025-09-18T14:59:52Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6878#issuecomment-3307972198)

It would be worth updating the resource transformation KEP first.

### 2025-09-18T16:12:27Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6878#issuecomment-3308352509)

Hello, just to clarify:

```yaml
requests:
  nvidia.com/gpu: "2"
  nvidia.com/gpumem: "1024"
```

It seems like in this case we have a “special” interpretation of the requested quantities. Normally, resource requests are taken at face value. For example, the snippet above would usually be read as,

* `nvidia.com/gpu: "2"`
* `nvidia.com/gpumem: "1024"`

But here, for `nvidia`, it sounds like we’re applying a custom interpretation:

* `nvidia.com/gpu: "2"`
* `nvidia.com/gpumem: "2048"` (calculated as `1024 * 2 GPUs`)

Am I understanding correctly that the proposal is to introduce a codified relationship between these values, so that the requested amount is derived rather than used directly? If so, I worry it could feel a bit opaque or confusing to users.

If that’s not the case, where would this transformation logic live? I’d assume the same challenge would appear outside of Kueue, for example in `ResourceQuota`.

Finally, just brainstorming, would it make sense to introduce a distinct resource to represent the “transformed” value? For example:

```yaml
nvidia.com/gpu: "2"
nvidia.com/gpumem: "1024"        # optional
nvidia.com/gpumem-total: "2048"  # used by Kueue quota management
```

- 2025-10-13T08:17:11Z · @calvin0327 referenced in PR [#7231](https://github.com/kubernetes-sigs/kueue/pull/7231)
- 2025-12-08T11:07:48Z · @mimowo referenced in issue [#8019](https://github.com/kubernetes-sigs/kueue/issues/8019)
- 2025-12-17T16:43:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6878#issuecomment-3666209872)
- 2025-12-17T16:43:08Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-12-18T19:25:20Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6878#issuecomment-3671891753)

/remove-lifecycle stale

This is tracked for 0.16
@mimowo Is anyone actively working on this?

- 2025-12-18T19:25:23Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-12-18T19:55:11Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6878#issuecomment-3671995686)

> /remove-lifecycle stale
> 
> This is tracked for 0.16 [@mimowo](https://github.com/mimowo) Is anyone actively working on this?

https://github.com/kubernetes-sigs/kueue/pull/7599

I think this may be done actually.

cc @calvin0327

### 2025-12-19T01:59:44Z · @calvin0327 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6878#issuecomment-3673128044)

https://github.com/kubernetes-sigs/kueue/pull/7599

@kannon92 Yes, It’s done, I close it.

- 2025-12-19T01:59:49Z · @calvin0327 closed this (completed)
