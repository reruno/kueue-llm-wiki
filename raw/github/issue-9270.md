---
kind: issue
number: 9270
title: "MultiKueue: allow configuring step size in the incremental dispatcher"
url: "https://github.com/kubernetes-sigs/kueue/issues/9270"
state: closed
state_reason: completed
author: mpsanj
author_association: NONE
created: 2026-02-16T07:59:57Z
updated: 2026-06-24T21:50:23Z
closed: 2026-06-24T21:50:23Z
labels: ["kind/feature", "area/multikueue"]
milestone: null
assignees: ["Mostafahassen1"]
participants: ["kannon92", "mimowo", "Mostafahassen1", "mpsanj", "olekzabl", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [10877, 11208]
reactions: 0
comments: 9
---

# Issue #9270: MultiKueue: allow configuring step size in the incremental dispatcher

## Description

Hi Team,

  Support for priority/weight-based cluster selection in MultiKueue, so that workloads
  are preferentially dispatched to higher-priority worker clusters before falling back
  to lower-priority ones.

  ## Why is this needed?

  Currently, MultiKueue uses a race model — workloads are dispatched to **all** worker
  clusters listed in `MultiKueueConfig.spec.clusters` simultaneously, and the first
  cluster to admit wins. There is no mechanism to express cluster preference or ordering.

  ### Use case

  We run 3 worker clusters across regions (e.g., JP, US, SG) for GPU workloads. We want
  to prefer scheduling on our primary cluster (cheaper/closer), and only overflow to
  secondary and tertiary clusters when the primary lacks resources. 

 ## Proposed solution

  Add a `priority` or `weight` field to `MultiKueueConfig.spec.clusters`:

  ```yaml
  apiVersion: kueue.x-k8s.io/v1beta2
  kind: MultiKueueConfig
  metadata:
    name: multikueue-default
  spec:
    clusters:
      - name: "jp-osa"
        priority: 1        # highest priority, try first
      - name: "us-002"
        priority: 2        # try if jp-osa is full
      - name: "sg-001"
        priority: 3        # last resort
```

Expected behavior with ordered dispatch

  1. Submit workload to the highest-priority cluster only
  2. If that cluster's ClusterQueue cannot admit (quota full / pending) within a configurable timeout, try the next cluster
  3. Clean up remote workloads on clusters that lost
  4. Fall back to race-all if all clusters are above threshold

  Environment

  - Kueue version: v0.16.1
  - Kubernetes version: 1.33
  - MultiKueue with 3 worker clusters 

If there are already workaround, please suggest.

Thank You,
Sanjay

## Timeline

- 2026-02-16T07:59:59Z · @mpsanj labels: added `kind/support`

### 2026-02-16T08:04:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9270#issuecomment-3906993781)

> Currently, MultiKueue uses a race model — workloads are dispatched to all worker

Actually, the incremental mode doesn't do it, but it goes in steps by three clusters, ptal https://github.com/kubernetes-sigs/kueue/blob/main/apis/config/v1beta2/configuration_types.go#L301-L303

> We run 3 worker clusters across regions (e.g., JP, US, SG) for GPU workloads. We want
to prefer scheduling on our primary cluster (cheaper/closer), and only overflow to
secondary and tertiary clusters when the primary lacks resources.

Would the incremental mode be sufficient for your use-case if there was some configuration to allow going in steps one-by-one?

### 2026-02-16T10:48:18Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9270#issuecomment-3907760245)

/area multikueue

- 2026-02-16T10:48:20Z · @k8s-ci-robot labels: added `area/multikueue`

### 2026-02-16T11:26:51Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9270#issuecomment-3907946461)

> > We run 3 worker clusters across regions (e.g., JP, US, SG) for GPU workloads. We want
> to prefer scheduling on our primary cluster (cheaper/closer), and only overflow to
> secondary and tertiary clusters when the primary lacks resources.
> 
> Would the incremental mode be sufficient for your use-case if there was some configuration to allow going in steps one-by-one?

I think so too. Additionally, if you want to handle cluster selection fine-grained, you can implement your custom multikueue-dispatcher.

### 2026-02-16T15:36:44Z · @mpsanj commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9270#issuecomment-3909131174)

> > Currently, MultiKueue uses a race model — workloads are dispatched to all worker
> 
> Actually, the incremental mode doesn't do it, but it goes in steps by three clusters, ptal https://github.com/kubernetes-sigs/kueue/blob/main/apis/config/v1beta2/configuration_types.go#L301-L303
> 
> > We run 3 worker clusters across regions (e.g., JP, US, SG) for GPU workloads. We want
> > to prefer scheduling on our primary cluster (cheaper/closer), and only overflow to
> > secondary and tertiary clusters when the primary lacks resources.
> 
> Would the incremental mode be sufficient for your use-case if there was some configuration to allow going in steps one-by-one?

Yes, incremental mode with a configurable step size would solve our use case. With 3 clusters and step=1, the dispatcher would try the first cluster, and only expand to the next if it can't admit.

Thanks for the quick response!

### 2026-02-16T15:41:20Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9270#issuecomment-3909154377)

Awesome! would you have cycles yourself to work on the PR? We need to align on the API field name (maybe `IncrementalModeConfig.StepSize`), so a small KEP update for MultiKueue would be great.

Since this is a small change, I think we could probably couple KEP and impl in one PR.

### 2026-02-16T15:45:26Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9270#issuecomment-3909178327)

> Awesome! would you have cycles yourself to work on the PR? We need to align on the API field name (maybe `IncrementalModeConfig.StepSize`), so a small KEP update for MultiKueue would be great.
> 
> Since this is a small change, I think we could probably couple KEP and impl in one PR.

I remember that we discussed exposing the step size to user facing place.
So, basically, +1 on this enhancement.

### 2026-02-18T16:51:14Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9270#issuecomment-3921932554)

/remove-kind support
/kind feature

- 2026-02-18T16:51:50Z · @k8s-ci-robot labels: added `kind/feature`; removed `kind/support`

### 2026-02-20T12:52:07Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9270#issuecomment-3934213688)

/retitle MultiKueue: allow configuring step size in the incremental dispatcher

If you don't mind - because the current title sounds like quite another feature.

- 2026-02-20T12:52:10Z · @k8s-ci-robot changed the title from "MultiKueue: Support priority-based / ordered cluster selection"

### 2026-04-29T13:29:16Z · @Mostafahassen1 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9270#issuecomment-4344130249)

/assign

- 2026-04-29T13:29:19Z · @k8s-ci-robot assigned @Mostafahassen1
- 2026-05-01T00:20:54Z · @Mostafahassen1 referenced in PR [#10877](https://github.com/kubernetes-sigs/kueue/pull/10877)
- 2026-05-15T01:33:03Z · @Mostafahassen1 referenced in PR [#11208](https://github.com/kubernetes-sigs/kueue/pull/11208)
- 2026-05-29T22:42:20Z · @Mostafahassen1 referenced in issue [#11833](https://github.com/kubernetes-sigs/kueue/issues/11833)
- 2026-06-24T21:50:23Z · @kubernetes-prow closed this (completed)
- 2026-07-07T11:06:40Z · @olekzabl referenced in PR [#12853](https://github.com/kubernetes-sigs/kueue/pull/12853)
