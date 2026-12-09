---
kind: issue
number: 4646
title: "RF nodeTaints do not work well couple with RF tolerations"
url: "https://github.com/kubernetes-sigs/kueue/issues/4646"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-03-17T11:08:45Z
updated: 2025-05-01T06:53:56Z
closed: 2025-05-01T06:53:56Z
labels: ["kind/documentation"]
milestone: null
assignees: ["tenzen-y"]
participants: ["mimowo", "PBundyra", "tenzen-y"]
mentioned: ["gabesaba", "mimowo", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4704]
reactions: 0
comments: 16
---

# Issue #4646: RF nodeTaints do not work well couple with RF tolerations

## Description

**What happened**:
If we specify the same labels to `.spec.nodeTaints` and `.spec.tolerations` in the ResourceFlavor, `nodeTaints` does not work well. As a result, unexpected RF will be assigned to Workload without tolerations.

**What you expected to happen**:
If the Workload does not have `tolerations` corresponding to RF nodeTaints, the RF with nodeTaints is not assigned to the Workload.

https://kueue.sigs.k8s.io/docs/concepts/resource_flavor/#resourceflavor-taints

**How to reproduce it (as minimally and precisely as possible)**:
We could imagine the following RF. Even if the Workload does not have "spot" tolerations, the flavor-assigner considers that the Workload can be scheduled since the assigner assumes the Worklod can be accommodated by tolerations propagating from RF `.spec.tolerations` to Workload in the following mechanism.

https://github.com/kubernetes-sigs/kueue/blob/0009c097f4720289e88f68540ab1344bba1bd7a8/pkg/scheduler/flavorassigner/flavorassigner.go#L541-L543

```yaml
apiVersion: kueue.x-k8s.io/v1beta1
kind: ResourceFlavor
metadata:
  name: "flavor"
  nodeTaints:
  - effect: NoSchedule
    key: spot
    value: "true"
  tolerations:
  - key: spot
    operator: "Exists"
    effect: "NoSchedule"
```

**Anything else we need to know?**:
I think that the possible fix is just adding validations for RFs so that they can not specify the same taints/tolerations in the same RF.

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-03-17T11:08:45Z · @tenzen-y labels: added `kind/bug`

### 2025-03-17T11:09:39Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4646#issuecomment-2729097900)

> I think that the possible fix is just adding validations for RFs so that they can not specify the same taints/tolerations in the same RF.

@gabesaba @PBundyra @mimowo Do you have alternative better solutions?

### 2025-03-17T11:12:59Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4646#issuecomment-2729106417)

This change came from https://github.com/kubernetes-sigs/kueue/pull/3722 and was shipped to v0.9.2, v0.10.0, and later.

### 2025-03-17T12:07:46Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4646#issuecomment-2729247694)

I'm not sure where the issue is - I believe it WAI

### 2025-03-17T12:08:34Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4646#issuecomment-2729250214)

After all, workloads will inherit tolerations from the RF, so effectively they should be able to schedule on the nodes with corresponding taints

### 2025-03-17T12:14:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4646#issuecomment-2729267618)

> We could imagine the following RF. Even if the Workload does not have "spot" tolerations, the flavor-assigner considers that the Workload can be scheduled since the assigner assumes the Worklod can be accommodated by tolerations propagating from RF .spec.tolerations to Workload in the following mechanism.

Yeah, this is WAI imo as well. The `.spec.tolerations` are added during admission of Workload, so they allow the workload to run inspite of the node taints. Since the workload can run there is no need to artificially block it during scheduling.

### 2025-03-17T12:16:26Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4646#issuecomment-2729273048)

> After all, workloads will inherit tolerations from the RF, so effectively they should be able to schedule on the nodes with corresponding taints

They should not specify the same key and values both to `nodeTaints` and `tolerations` since they have conflict.
As we can see in https://kueue.sigs.k8s.io/docs/concepts/resource_flavor/#resourceflavor-taints, RF `nodeTaints` is not just nodeTaints, that works as flavor taints as well.

I meant the following reproduces the same scheduling result. However, they expect `nodeTaints` works.

```yaml
apiVersion: kueue.x-k8s.io/v1beta1
kind: ResourceFlavor
metadata:
  name: "flavor"
  nodeTaints:
  - effect: NoSchedule
    key: spot
    value: "true"
  tolerations:
  - key: spot
    operator: "Exists"
    effect: "NoSchedule"
```

```yaml
apiVersion: kueue.x-k8s.io/v1beta1
kind: ResourceFlavor
metadata:
  name: "flavor"
  tolerations:
  - key: spot
    operator: "Exists"
    effect: "NoSchedule"
```

### 2025-03-17T12:18:46Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4646#issuecomment-2729280356)

In that case, why do we want to allow them to specify the same key and value both to tolerations and nodeTaints?
Doesn't it just cause confusion since `nodeTaints` does not do anything?

### 2025-03-17T12:20:38Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4646#issuecomment-2729286042)

> In that case, why do we want to allow them to specify the same key and value both to tolerations and nodeTaints?

I expect some users might have controllers which scrape the nodeTaints from the cluster nodes, whereas "tolerations" are added mostly by admins. So since they might be set by different actors the additional validation could prevent the inhouse scraping controllers to fail. 

EDIT: is there something not-working about this configuration, or you think it is just "confusing"?

### 2025-03-17T12:25:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4646#issuecomment-2729301518)

> I expect some users might have controllers which scrape the nodeTaints from the cluster nodes, whereas "tolerations" are added mostly by admins.

I was not sure what this indicate since `.spec.nodeTaints` is not nodeTains for node. the `.spec.nodeTaints` is flavor taints.
This `.spec.nodeTaints` has never been propagated to workload. 

https://kueue.sigs.k8s.io/docs/concepts/resource_flavor/#resourceflavor-taints

### 2025-03-17T12:30:10Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4646#issuecomment-2729315112)

>  is there something not-working about this configuration, or you think it is just "confusing"?

For a more concrete case, we have CPU flavor and GPU flavor with nodeTaints and toleratons. A single CQ has both flavors. In that case, workload without tolerations unexpectedly is assigned to GPU workload even though the workload should be scheduled to CPU node.

For sure, they should not create RF with same nodeTaints and tolerations. However, currently, there is no way to know the specifications.

### 2025-03-17T12:36:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4646#issuecomment-2729337739)

Looking at the documentation, it says:
```
Kueue adds the tolerations to the underlying Workload Pod templates.

For example, for a [batch/v1.Job](https://kubernetes.io/docs/concepts/workloads/controllers/job/), Kueue adds the tolerations to the .spec.template.spec.tolerations field. This allows that the workloads Pods to be scheduled on nodes having specific taints.
```
So, since Kueue is adding the tolerations from RF it allows the workload to schedule. The documentation isn't conditional about presence of the nodeTaints in the RF. This is why I considered it a bug.

### 2025-03-17T12:41:36Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4646#issuecomment-2729353370)

> Looking at the documentation, it says:
> 
> ```
> Kueue adds the tolerations to the underlying Workload Pod templates.
> 
> For example, for a [batch/v1.Job](https://kubernetes.io/docs/concepts/workloads/controllers/job/), Kueue adds the tolerations to the .spec.template.spec.tolerations field. This allows that the workloads Pods to be scheduled on nodes having specific taints.
> ```
> 
> So, since Kueue is adding the tolerations from RF it allows the workload to schedule. The documentation isn't conditional about presence of the nodeTaints in the RF. This is why I considered it a bug.

As we can see, nodeTaints is not propagated to workload. Or do you want to mean another thing?

```
As opposed to the behavior for [ResourceFlavor labels](https://kueue.sigs.k8s.io/docs/concepts/resource_flavor/#resourceflavor-labels), Kueue does not add tolerations for the flavor taints.
```

### 2025-03-17T14:09:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4646#issuecomment-2729652425)

I synced on that with @tenzen-y and it seems the current behavior is ok-ish, but we agree it might be confusing in the corner case of tolerations = nodeTaints. We consider to update the documentation to discuss this case.

### 2025-03-17T14:55:22Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4646#issuecomment-2729827502)

> I synced on that with [@tenzen-y](https://github.com/tenzen-y) and it seems the current behavior is ok-ish, but we agree it might be confusing in the corner case of tolerations = nodeTaints. We consider to update the documentation to discuss this case.

Yes, I synced with Michal offline what I want to say here. 
Although the problem is each (RF `.spec.tolerations` and `.spec.nodeTaints`) is enough described and reasonable, there are no specifications anywhere if we enable both. 
So, I will describe this behavior in which `.spec.nodeTaints` are ignored during the Kueue scheduling cycle when both `.spec.tolerations` and `.spec.nodeTaints` are enabled.

### 2025-03-17T14:56:09Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4646#issuecomment-2729830128)

/remove-kind bug
/kind documentation

- 2025-03-17T14:56:11Z · @k8s-ci-robot labels: added `kind/documentation`; removed `kind/bug`

### 2025-03-20T09:44:56Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4646#issuecomment-2739764421)

/assign

- 2025-03-20T09:44:57Z · @k8s-ci-robot assigned @tenzen-y
- 2025-03-20T10:22:47Z · @tenzen-y referenced in PR [#4704](https://github.com/kubernetes-sigs/kueue/pull/4704)
- 2025-05-01T06:53:56Z · @k8s-ci-robot closed this (completed)
