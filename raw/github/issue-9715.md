---
kind: issue
number: 9715
title: "☂️ Solve the problem of non-admissible workloads in BestEffortFIFO despite enough capacity"
url: "https://github.com/kubernetes-sigs/kueue/issues/9715"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-03-06T13:11:05Z
updated: 2026-03-13T10:01:35Z
closed: 2026-03-13T10:01:35Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["Ladicle", "mimowo", "mukund-wayve"]
mentioned: ["gabesaba", "j-skiba", "mbobrovskyi", "mwielgus", "sohankunkerkar", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 8
comments: 5
---

# Issue #9715: ☂️ Solve the problem of non-admissible workloads in BestEffortFIFO despite enough capacity

## Description

**What would you like to be added**:

This is an umbrella issue as fixing the problem with using BestEffortFIFO at scale, because currently the issues are spread.

Consider you have 10k workloads in a BestEffortCQ. Often they would target different flavors. If one flavor is capped at full capacity (say GPU), then the inadmissible list it used to put the "NoFit" workloads aside to "drill" the CQ searching for admissible workloads in the consecutive scheduling cycles.

Now, when there are 10k worklaods (or more) the admissible workload might be at position 1k. This means that to schedule the workload Kueue needs to "drill". If requeue happens in the meanwhile, the drilling starts over again. In the result Kueue scheduler ends up processing the same set of unschedulable workloads over and over again, not making progress, while admissible workload (say CPU) are waiting.

Originally Kueue would requeue all workloads any time some workload is finished. This was very unpredictible, and on a large system it would be all the time (too frequent). With the recent improvement https://github.com/kubernetes-sigs/kueue/issues/8095 to rate limit the requeue of inadmissible workloads we improved the situation, but the problem exists, especially for TAS where each scheduling cycle is long.

For TAS each scheduling cycle takes a long time, say 500ms. So, essentially, Kueue can "drill" only 2-3 workloads within the second. Good luck scheduling something at position 1k :).

To fix the issue we need improvements in multiple areas:
- predictable rate limiting for the requeue events (done already by 1s)
- performance of the single scheduling cycle (especially for TAS)
- smaller gaps between scheduling cycles
- batch drilling by skipping of workloads with equivalent scheduling directives 

Sub-issues:
- https://github.com/kubernetes-sigs/kueue/issues/8095
- https://github.com/kubernetes-sigs/kueue/issues/9337
- https://github.com/kubernetes-sigs/kueue/issues/9716
- https://github.com/kubernetes-sigs/kueue/issues/9694
- https://github.com/kubernetes-sigs/kueue/issues/9730
- https://github.com/kubernetes-sigs/kueue/issues/9782 
- https://github.com/kubernetes-sigs/kueue/issues/9799

**Why is this needed**:

Currently this is the primary problem users report when using BestEffortFIFO at scale.

## Timeline

- 2026-03-06T13:11:06Z · @mimowo labels: added `kind/feature`, `kind/bug`; removed `kind/feature`

### 2026-03-06T13:12:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9715#issuecomment-4011672767)

cc @mwielgus @sohankunkerkar @j-skiba @mbobrovskyi

### 2026-03-06T13:35:32Z · @mukund-wayve commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9715#issuecomment-4011797241)

Thanks for raising this! 🙏  We finally got around to testing #9232 and found it to not help our case. We are currently waiting for #9698  to be merged. I appreciate this umbrella issue as a way to explore the different approaches to addressing the problem.

- 2026-03-06T13:38:25Z · @mimowo referenced in issue [#8095](https://github.com/kubernetes-sigs/kueue/issues/8095)

### 2026-03-06T13:42:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9715#issuecomment-4011830011)

cc @tenzen-y @gabesaba

- 2026-03-06T19:49:06Z · @mimowo referenced in issue [#9730](https://github.com/kubernetes-sigs/kueue/issues/9730)
- 2026-03-09T14:14:56Z · @mimowo referenced in PR [#9712](https://github.com/kubernetes-sigs/kueue/pull/9712)

### 2026-03-10T00:03:37Z · @Ladicle commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9715#issuecomment-4027717493)

We're also facing this issue. A scheduling cycle takes around 500ms in our TAS-enabled cluster, and some workloads were never getting evaluated.
As a workaround, we patched kueue to drop the FIFO ordering. Instead, we sort workloads in the CQ based on the last evaluated cycle number. It evaluates everything for now, but we know it's not a real long-term solution.

- 2026-03-11T08:27:30Z · @mimowo referenced in issue [#9799](https://github.com/kubernetes-sigs/kueue/issues/9799)
- 2026-03-11T16:38:02Z · @mimowo referenced in PR [#9795](https://github.com/kubernetes-sigs/kueue/pull/9795)

### 2026-03-13T10:01:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9715#issuecomment-4053985498)

Let me close since all sub-items are done. We can re-open, or open a dedicated improvement if we have more ideas. Feedback will be very welcome.

- 2026-03-13T10:01:35Z · @mimowo closed this (completed)
- 2026-03-20T21:41:53Z · @gbenhaim referenced in issue [#10060](https://github.com/kubernetes-sigs/kueue/issues/10060)
