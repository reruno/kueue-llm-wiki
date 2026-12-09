---
kind: issue
number: 8826
title: "Support for running hero workloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/8826"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-01-27T15:22:41Z
updated: 2026-08-19T20:51:46Z
closed: 2026-08-19T20:51:46Z
labels: ["kind/feature"]
milestone: null
assignees: ["mwielgus"]
participants: ["ichekrygin", "kannon92", "mimowo", "mwielgus", "tenzen-y"]
mentioned: ["gabesaba", "kannon92", "mwielgus", "mwysokin", "sohankunkerkar", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 10
---

# Issue #8826: Support for running hero workloads

## Description

**What would you like to be added**:

Dedicated API, likely a dedicated Hero/Uber ClusterQueue type/mode, for running "hero" workloads. 

There is no one definition of a hero workload, but they have common characteristics: they often take >50% of the cluster capacity and run for a prolonged time (weeks), and are "super high priority". Such workloads are often used for AI training, and basically impact the cluster for the entire organization within the period.

**Why is this needed**:

There is currently no go-to setup for running "hero" workloads. 

For example, getting suddenly >50% of cluster quota is hard, because even if the workload has "super high priority", then it still cannot preempt from CQs which are below nominal quota.

Different users make different approaches which have their pros / cons, and eventually come up with something that "works", but it is re-discovering the wheel. 

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-01-27T15:22:42Z · @mimowo labels: added `kind/feature`

### 2026-01-27T15:23:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8826#issuecomment-3805835131)

/assign @mwielgus 
who I think is currently cooking some design
cc @tenzen-y @gabesaba  @sohankunkerkar @kannon92  @mwysokin

- 2026-01-27T15:23:33Z · @k8s-ci-robot assigned @mwielgus
- 2026-01-27T15:27:18Z · @mimowo referenced in issue [#8654](https://github.com/kubernetes-sigs/kueue/issues/8654)
- 2026-01-27T15:56:48Z · @mimowo referenced in issue [#8829](https://github.com/kubernetes-sigs/kueue/issues/8829)

### 2026-01-27T16:32:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8826#issuecomment-3806200359)

Note that it might be considered an alternative design for: https://github.com/kubernetes-sigs/kueue/pull/6141 (at least with strong overlap for use-cases). I tentatively think this approach per CQ is more aligned with the principles of Kueue, but let's re-evaluate both designs when posted.

- 2026-01-27T16:33:41Z · @mimowo referenced in PR [#6141](https://github.com/kubernetes-sigs/kueue/pull/6141)
- 2026-01-27T16:34:46Z · @mimowo changed the title from "Native support for running hero workloads"

### 2026-01-27T18:03:20Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8826#issuecomment-3806676883)

> Note that it might be considered an alternative design for: [#6141](https://github.com/kubernetes-sigs/kueue/pull/6141) (at least with strong overlap for use-cases). I tentatively think this approach per CQ is more aligned with the principles of Kueue, but let's re-evaluate both designs when posted.

As I checked ~#6141~ #8654, this doesn't cover the ~#6141~ #8654 use case. It seems that they want to relax quotas in a specific tenants managed by a single large shared ClusterQueue.

So, I think this request could be considered another one, and totally agree with the described story in this issue.

[EDIT] I left the above comment assuming #8654. I think that this could replace #6141, surely. Let's see which (#6141 vs this) can cover the almost stories.

- 2026-01-28T16:15:38Z · @mwielgus referenced in PR [#8864](https://github.com/kubernetes-sigs/kueue/pull/8864)

### 2026-01-29T02:02:04Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8826#issuecomment-3814936816)

Alternative approach (very-very rough draft): #8869

- 2026-01-29T08:58:48Z · @mwielgus referenced in issue [#8869](https://github.com/kubernetes-sigs/kueue/issues/8869)
- 2026-01-30T13:26:51Z · @mimowo changed the title from "Hero ClusterQueue - native support for running hero workloads"
- 2026-04-01T09:31:22Z · @mimowo referenced in issue [#10261](https://github.com/kubernetes-sigs/kueue/issues/10261)
- 2026-04-30T14:15:36Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8826#issuecomment-4353201298)
- 2026-04-30T14:15:38Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-30T14:18:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8826#issuecomment-4353222666)

/remove-lifecycle stale

- 2026-04-30T14:18:25Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-04-30T14:29:41Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8826#issuecomment-4353311667)

We are planning to target v0.19 for this enhancement "for now".

- 2026-05-29T16:03:17Z · @mimowo referenced in issue [#11833](https://github.com/kubernetes-sigs/kueue/issues/11833)
- 2026-06-04T19:29:26Z · @sohankunkerkar referenced in issue [#11952](https://github.com/kubernetes-sigs/kueue/issues/11952)
- 2026-06-18T14:57:50Z · @mimowo referenced in issue [#12046](https://github.com/kubernetes-sigs/kueue/issues/12046)
- 2026-06-19T13:38:39Z · @mimowo referenced in issue [#12382](https://github.com/kubernetes-sigs/kueue/issues/12382)

### 2026-06-19T13:42:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8826#issuecomment-4752078355)

This touches the more generic problem of an API which will work across multiple use cases. I opened the umbrella issue to come up with a consistent API: https://github.com/kubernetes-sigs/kueue/issues/12382

- 2026-07-20T08:55:10Z · @mimowo referenced in issue [#13209](https://github.com/kubernetes-sigs/kueue/issues/13209)
- 2026-07-23T10:36:11Z · @dkaluza referenced in issue [#13396](https://github.com/kubernetes-sigs/kueue/issues/13396)
- 2026-08-17T11:36:22Z · @dkaluza referenced in PR [#14554](https://github.com/kubernetes-sigs/kueue/pull/14554)

### 2026-08-19T20:51:40Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8826#issuecomment-5347850695)

/close

Seems this issue is being implemented by https://github.com/kubernetes-sigs/kueue/issues/13396 and hero workloads is a byproduct of that.

- 2026-08-19T20:51:46Z · @kubernetes-prow (bot): @kannon92: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8826#issuecomment-5347851759)
- 2026-08-19T20:51:46Z · @kubernetes-prow closed this (completed)
