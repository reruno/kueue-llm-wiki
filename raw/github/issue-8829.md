---
kind: issue
number: 8829
title: "☂️ Release 0.17 plan"
url: "https://github.com/kubernetes-sigs/kueue/issues/8829"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-01-27T15:56:47Z
updated: 2026-03-18T12:07:37Z
closed: 2026-03-17T16:26:05Z
labels: []
milestone: null
assignees: []
participants: ["gabesaba", "kannon92", "mimowo", "sohankunkerkar", "tenzen-y"]
mentioned: ["gabesaba", "kannon92", "mimowo", "mwysokin", "sohankunkerkar", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 10
---

# Issue #8829: ☂️ Release 0.17 plan

## Description

The release is planned tentatively for 16th March, let's discuss the scope.

Nice to haves:
- https://github.com/kubernetes-sigs/kueue/issues/8160
- https://github.com/kubernetes-sigs/kueue/issues/8691
- https://github.com/kubernetes-sigs/kueue/issues/8303
- https://github.com/kubernetes-sigs/kueue/issues/8860
- https://github.com/kubernetes-sigs/kueue/issues/8095
- https://github.com/kubernetes-sigs/kueue/issues/8729
- https://github.com/kubernetes-sigs/kueue/issues/6915
- https://github.com/kubernetes-sigs/kueue/issues/8830
- https://github.com/kubernetes-sigs/kueue/issues/7539
- https://github.com/kubernetes-sigs/kueue/pull/8734
- https://github.com/kubernetes-sigs/kueue/issues/7990
- https://github.com/kubernetes-sigs/kueue/issues/7513
- https://github.com/kubernetes-sigs/kueue/issues/9775
- https://github.com/kubernetes-sigs/kueue/issues/4915
- https://github.com/kubernetes-sigs/kueue/issues/8855
- https://github.com/kubernetes-sigs/kueue/issues/3899
- https://github.com/kubernetes-sigs/kueue/pull/8971
- https://github.com/kubernetes-sigs/kueue/issues/8826
- https://github.com/kubernetes-sigs/kueue/issues/8522
- https://github.com/kubernetes-sigs/kueue/issues/8607

## Timeline

### 2026-01-27T15:57:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8829#issuecomment-3806016759)

cc @tenzen-y @gabesaba @mwysokin @kannon92 @sohankunkerkar

### 2026-01-27T16:04:56Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8829#issuecomment-3806057716)

Could we include https://github.com/kubernetes-sigs/kueue/issues/6915?

This seems to have slipped radar and missed reviews the last two cycles.

### 2026-01-27T16:06:05Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8829#issuecomment-3806064051)

We would like to make progress on the DRA side as well. Can you add these items in the release plan as well?
- https://github.com/kubernetes-sigs/kueue/pull/8775
- https://github.com/kubernetes-sigs/kueue/pull/8734

I will also add a design document for the partitionable devices.

### 2026-01-27T16:12:04Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8829#issuecomment-3806095394)

> We would like to make progress on the DRA side as well. Can you add these items in the release plan as well?

Sure, progress with DRA is quite important, but I will add the second only, because here we focus on functional changes.

### 2026-01-27T16:17:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8829#issuecomment-3806119158)

Cool, ok we have a long list. Please remind us if something else should be watched :)

As usual - these are nice to haves - we will not block the release because of one of the features. We may still consider delaying the release for up to 2 weeks if some important features are "almost done".

- 2026-01-27T16:45:39Z · @mimowo referenced in issue [#8729](https://github.com/kubernetes-sigs/kueue/issues/8729)
- 2026-02-05T02:03:27Z · @samzong referenced in PR [#8971](https://github.com/kubernetes-sigs/kueue/pull/8971)

### 2026-02-12T10:07:18Z · @gabesaba commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8829#issuecomment-3889924945)

As the release is just a month away, @mimowo and I discussed the priorities for our KEP reviews, and decided on the following:

**Priority**
- #8691
- #8303
- #8729 
- #7990
- #8830

**Nice to Have**
- #7513
- #8734
- #8303
- #6915
- #8522
- #8826

Please let us know if you have any feedback/concerns

### 2026-02-12T10:14:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8829#issuecomment-3889956388)

+1, but be aware that the categorization is just a "direction", which means:
- no features in the **Priority** are blocking for the release anyway if not done on time
- features if the **Nice to Have** section are best effort, but can be included if reviewed actively, and maintainers assess they are good to go

### 2026-02-12T10:33:31Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8829#issuecomment-3890053683)

IMO, https://github.com/kubernetes-sigs/kueue/pull/8734 would be supportive since extended resources could mitigate migration costs from device plugin to DRA ecosystem, which means it can accelerate DRA introduction in production. I believe that DRA is a big point for native WAS / TAS enhancements.

- 2026-03-04T18:22:24Z · @dkaluza referenced in PR [#9652](https://github.com/kubernetes-sigs/kueue/pull/9652)
- 2026-03-17T16:25:25Z · @mimowo referenced in issue [#9951](https://github.com/kubernetes-sigs/kueue/issues/9951)

### 2026-03-17T16:25:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8829#issuecomment-4076281115)

/close
Let me replace with the actual release issue already, I will cross reference: https://github.com/kubernetes-sigs/kueue/issues/9951

- 2026-03-17T16:26:05Z · @k8s-ci-robot closed this (completed)
- 2026-03-17T16:26:07Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8829#issuecomment-4076282062)
