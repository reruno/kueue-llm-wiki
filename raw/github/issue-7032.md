---
kind: issue
number: 7032
title: "Separate out the API as its own go module"
url: "https://github.com/kubernetes-sigs/kueue/issues/7032"
state: closed
state_reason: not_planned
author: unmarshall
author_association: NONE
created: 2025-09-29T05:14:55Z
updated: 2026-02-28T15:11:45Z
closed: 2026-02-28T15:11:44Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["kannon92", "mimowo", "tenzen-y", "unmarshall"]
mentioned: ["gabesaba", "kannon92", "mimowo", "mwielgus", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 3
comments: 9
---

# Issue #7032: Separate out the API as its own go module

## Description

**What would you like to be added**:

* Separate out apis into its own go module. 
* Remove dependency on `component-base` as it brings in a LOT of dependencies along with it which we do not want to include as well.

**Why is this needed**:

Currently API is not a separate go module. We wanted to leverage only [TopologyLevel](https://github.com/kubernetes-sigs/kueue/blob/c171b5276c379e80bf22915ddeea6cdf9102c5bb/apis/kueue/v1beta1/topology_types.go#L110) API and do not wish to bring in the entire dependency graph of kueue into our project.

The intent is to make the API go module absolutely lean allowing for programmatic integration without the cost of its implementation dependencies.

## Timeline

- 2025-09-29T05:14:56Z · @unmarshall labels: added `kind/feature`

### 2025-09-30T22:03:54Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7032#issuecomment-3353940493)

To be honest, this sounds like overkill for Kueue.

The topology API is not standardized across cloud providers so I worry about Kueue supporting this as an API for downstream projects.

cc @mimowo @tenzen-y @gabesaba

### 2025-09-30T23:09:58Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7032#issuecomment-3354072302)

Though on second thought as we aim to move API to v1 should we consider moving the API to its own repo?

I believe our goal is to make it more official with kube api reviews.

### 2025-10-01T03:31:39Z · @unmarshall commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7032#issuecomment-3354590278)

@kannon92 thanks for responding back. In its current shape and form `TopologyLevel` API (what we are interested in) is quite generic and is no way trying to define any levels on its own. The consumers of this API can define their levels. Therefore the API is not held ransom because there is no consistency or agreed upon common labels across providers.

Of course this is not the only API that Kueue defines. In general multi-module go projects are a norm and quite easy now and makes consumption lean. You should also think of dependency on`component-base` as it is becoming a dumping group for all things common and thus has a tendency to have a larger dependency graph.

### 2025-10-01T13:07:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7032#issuecomment-3356215070)

I see this being useful, and I think I'm open to decoupling, similarly as CA does. 

However, it might be extra effort that we need to include in prioritization. I'm wondering if there are community members willing to drive it.

cc @mwysokin @mwielgus

### 2025-10-01T13:12:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7032#issuecomment-3356238356)

I'm open to this as well. But, this must contain the release associated automation mechanism.

- 2025-10-06T04:50:27Z · @unmarshall referenced in ai-dynamo/grove issue [#169](https://github.com/ai-dynamo/grove/issues/169)
- 2025-10-30T15:16:47Z · @sanjaychatterjee referenced in ai-dynamo/grove PR [#224](https://github.com/ai-dynamo/grove/pull/224)
- 2025-12-30T13:15:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7032#issuecomment-3699328963)
- 2025-12-30T13:15:53Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-29T14:16:04Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7032#issuecomment-3817970100)
- 2026-01-29T14:16:06Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-02-28T15:11:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/7032#issuecomment-3977290791)
- 2026-02-28T15:11:44Z · @k8s-ci-robot closed this (not_planned)
- 2026-02-28T15:11:45Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/7032#issuecomment-3977290912)
