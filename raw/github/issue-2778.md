---
kind: issue
number: 2778
title: "Decide if we release kjobctl as part of Kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/2778"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-08-06T07:34:20Z
updated: 2024-12-03T18:59:01Z
closed: 2024-12-03T18:59:01Z
labels: []
milestone: null
assignees: []
participants: ["alculquicondor", "mbobrovskyi", "mimowo", "mwysokin", "soltysh", "tenzen-y"]
mentioned: ["alculquicondor", "mwielgus", "mwysokin", "soltysh", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3726]
reactions: 2
comments: 19
---

# Issue #2778: Decide if we release kjobctl as part of Kueue

## Description

We started to develop kjobctl inside Kueue ([cmd/experimental/kjobctl](https://github.com/kubernetes-sigs/kueue/tree/main/cmd/experimental/kjobctl)) to get quickly off the ground. 

This lets us develop quickly, and may be handy for a while yet.

However, in the long run we discussed that the plan is to move it at some point to a dedicated kubernetes-sigs subproject. 

Until that happens - should we release it as part of Kueue release process (exposing the artifacts)?

## Timeline

### 2024-08-06T07:35:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2778#issuecomment-2270586776)

/cc @alculquicondor @mwielgus @tenzen-y 
I open this as a follow up to https://github.com/kubernetes-sigs/kueue/pull/2642.

- 2024-08-06T07:35:47Z · @mimowo referenced in PR [#2642](https://github.com/kubernetes-sigs/kueue/pull/2642)
- 2024-08-13T06:33:33Z · @tenzen-y referenced in PR [#2819](https://github.com/kubernetes-sigs/kueue/pull/2819)

### 2024-08-14T16:19:22Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2778#issuecomment-2289232306)

TBH, I'm ok with either approach. But, I'm wondering if we can create separate repository since I'm not familiar with criterion for new repositories in the k-sigs org.

I just want to say that we should commonize all duplicated scripts as root scripts when we decide to we manage kjobctl in this repository.

### 2024-09-10T13:38:52Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2778#issuecomment-2340822615)

@alculquicondor WDYT?

### 2024-09-10T16:15:54Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2778#issuecomment-2341398712)

We can split after we have the MVP, to avoid disrupting the developer flow.

- 2024-09-12T06:39:06Z · @mbobrovskyi referenced in PR [#3031](https://github.com/kubernetes-sigs/kueue/pull/3031)
- 2024-10-04T13:14:01Z · @mimowo referenced in issue [#3192](https://github.com/kubernetes-sigs/kueue/issues/3192)
- 2024-10-16T07:04:17Z · @mimowo referenced in issue [#3243](https://github.com/kubernetes-sigs/kueue/issues/3243)
- 2024-10-30T07:28:50Z · @mimowo referenced in PR [#2736](https://github.com/kubernetes-sigs/kueue/pull/2736)

### 2024-11-06T08:18:22Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2778#issuecomment-2458969293)

FYI I asked around and it seems if we want to move it to separate repo the next step would be to create an issue analogus to [this one for Jobset](https://github.com/kubernetes/org/issues/4137). 

Let me yet confirm the decision with @mwysokin and @mwielgus

### 2024-11-06T09:18:07Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2778#issuecomment-2459090555)

SGTM 🖖

### 2024-11-06T09:34:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2778#issuecomment-2459122981)

> FYI I asked around and it seems if we want to move it to separate repo the next step would be to create an issue analogus to [this one for Jobset](https://github.com/kubernetes/org/issues/4137).
> 
> Let me yet confirm the decision with @mwysokin and @mwielgus

Which SIGs sponsor kjobctl? I guess sig-apps? In that case, I guess that we need to negotiate with the SIG lead in advance.

### 2024-11-06T09:40:50Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2778#issuecomment-2459138674)

> Which SIGs sponsor kjobctl? I guess sig-apps?

This seems the most natural fit.

> I guess that we need to negotiate with the SIG lead in advance.

I see, so we should bring this topic to agenda for sig-apps meeting?

### 2024-11-06T09:42:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2778#issuecomment-2459142007)

Or alternatively, do you think we could move the project under umbrella of being sponsored by wg-batch?

### 2024-11-06T09:43:40Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2778#issuecomment-2459144832)

> > Which SIGs sponsor kjobctl? I guess sig-apps?
> 
> This seems the most natural fit.
> 
> > I guess that we need to negotiate with the SIG lead in advance.
> 
> I see, so we should bring this topic to agenda for sig-apps meeting?

I think so too. I know that SIG sometimes recommends outside of Kube org.

### 2024-11-06T09:44:10Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2778#issuecomment-2459145904)

> Or alternatively, do you think we could move the project under umbrella of being sponsored by wg-batch?

It is not available. All subprojects must be sponsored by SIG, not WG.

### 2024-11-06T09:46:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2778#issuecomment-2459151376)

> > Or alternatively, do you think we could move the project under umbrella of being sponsored by wg-batch?
> 
> It is not available. All subprojects must be sponsored by SIG, not WG.

https://github.com/kubernetes/community/blob/master/governance.md

### 2024-11-06T09:46:57Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2778#issuecomment-2459151909)

The next sig-apps meeting will probably be after KubeCon, so Nov 25, we can raise it then.

### 2024-11-06T09:49:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2778#issuecomment-2459158334)

FYI we are already presenting the kjobctl as an idea at the [wg-batch meeting Jun 6th, 2024](https://docs.google.com/document/d/1XOeUN-K0aKmJJNq7H07r74n-mGgSFyiEDQ3ecwsGhec).

### 2024-11-06T09:54:11Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2778#issuecomment-2459167107)

> FYI we are already presenting the kjobctl as an idea at the [wg-batch meeting Jun 6th, 2024](https://docs.google.com/document/d/1XOeUN-K0aKmJJNq7H07r74n-mGgSFyiEDQ3ecwsGhec).

Yeah, I attended that. IIRC, Maciej represented some concerns about the kjobctl templating mechanism.
Anyway, we need to negotiate in the next sig-apps.

### 2024-11-06T10:10:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2778#issuecomment-2459202427)

cc @soltysh as sig-apps lead to also align on the next steps here.

### 2024-11-06T12:26:56Z · @soltysh commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2778#issuecomment-2459619501)

Based on my understanding kjobctl is tightly coupled with kueue, and reading through comments that also holds on the code level. What exactly a separate repository provides you that can't be achieve when releasing kjobctl together with kueue? I can't speak of the maturity of the command itself, so I'll leave that to be answered by the maintainers. Did you finished the MVP mentioned earlier? 

I don't have any strong objections, but I'd like to better understand where you are and what the plan for the future are before making the decision to add another repository.

### 2024-11-06T12:50:29Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2778#issuecomment-2459671996)

> Based on my understanding kjobctl is tightly coupled with kueue, and reading through comments that also holds on the code level. 

I think this is not correct, kjobctl is a CLI which is aware of Kueue, but can be used to create Jobs without Kueue.

Currently it lives in ["cmd/experimental" folder](https://github.com/kubernetes-sigs/kueue/tree/main/cmd/experimental/kjobctl ). Yes, it has a dependency to Kueue, but only to make it aware of Kueue and to use Kueue for testing. AFAIK we only use the dependency at the API level for constants. 

Actually, but keeping it longer in Kueue we risk for kjobctl to become tightly coupled, but for now it is part of Kueue repo just to kickoff the project faster.

> Did you finished the MVP mentioned earlier?

I think so, here we have a [documented list of supported commands](https://github.com/kubernetes-sigs/kueue/blob/main/cmd/experimental/kjobctl/docs/commands/kjobctl.md). And we also support the [slurm mode](https://github.com/kubernetes-sigs/kueue/blob/main/cmd/experimental/kjobctl/docs/run_slurm.md).

Let me check if @mwysokin or @mwielgus something is still missing to call the MVP complete.

- 2024-11-28T12:48:46Z · @mimowo referenced in kubernetes/org issue [#5279](https://github.com/kubernetes/org/issues/5279)

### 2024-12-03T13:13:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2778#issuecomment-2514525416)

FYI: we have the new and shiny repo: https://github.com/kubernetes-sigs/kjob. The code is perfectly clean :)

- 2024-12-03T15:40:35Z · @mbobrovskyi referenced in PR [#3726](https://github.com/kubernetes-sigs/kueue/pull/3726)
- 2024-12-03T18:59:01Z · @k8s-ci-robot closed this (completed)
