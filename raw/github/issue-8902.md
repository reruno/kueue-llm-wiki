---
kind: issue
number: 8902
title: "Flavor-Aware Fair Sharing for Heterogeneous Resources (Weighted flavours)"
url: "https://github.com/kubernetes-sigs/kueue/issues/8902"
state: open
author: "monabil08"
author_association: CONTRIBUTOR
created: 2026-01-30T10:32:43Z
updated: 2026-10-05T17:12:36Z
closed: null
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["gabesaba", "jackfrancis", "kannon92", "monabil08", "mukund-wayve", "sanjay7178", "sohankunkerkar"]
mentioned: ["gabesaba", "jackfrancis", "kannon92", "mimowo", "mwielgus", "sanjay7178", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 3
comments: 12
---

# Issue #8902: Flavor-Aware Fair Sharing for Heterogeneous Resources (Weighted flavours)

## Description

**What would you like to be added**:

Flavor-aware Fair Sharing calculation that accounts for the different values/costs of resource flavors when computing Dominant Resource Share (DRS).

Currently, Fair Sharing aggregates resource usage across all flavors (e.g., all nvidia.com/gpu regardless of whether they're T4 or A100). This treats heterogeneous resources as equivalent, leading to unfair preemption decisions.

One solution: Add optional cost weights to ResourceFlavor spec to represent relative resource value:
```yaml
apiVersion: kueue.x-k8s.io/v1beta2
kind: ResourceFlavor
metadata:
  name: a100-gpu
spec:
  nodeLabels:
    accelerator: nvidia-tesla-a100
  cost:  # New field (optional)
    nvidia.com/gpu: 8.0  # 8x more valuable than baseline
```

When calculating DRS, borrowing would be weighted by cost:
`weighted_borrowing = (borrowed_t4 × 1.0) + (borrowed_a100 × 8.0)`

**Why is this needed**:
Organizations with heterogeneous GPU clusters (H100, A100, T4), different CPU generations (performance tiers) face unfair resource allocation:

Example:
Team A: borrows 20 T4 GPUs (cheap, low-power)
Team B: borrows 20 A100 GPUs (expensive, high-power)
Current Fair Sharing sees both teams are equal, while team B is using a lot more resources cost wise, so they should be more preemptable

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-01-30T10:32:45Z · @monabil08 labels: added `kind/feature`

### 2026-01-30T10:33:10Z · @monabil08 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8902#issuecomment-3823013980)

This is based on my understanding of how things are working today, which might be wrong 🙏

### 2026-02-01T21:01:14Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8902#issuecomment-3832032571)

WDYT of this?

seems like a useful feature.

cc @gabesaba @mimowo @tenzen-y @mwielgus

### 2026-02-02T09:17:01Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8902#issuecomment-3833913713)

Yes, I could see this being useful. Is this the same proposal as https://github.com/kubernetes-sigs/kueue/issues/4857? If yes, we can deduplicate and keep just one of the issues open.

### 2026-02-02T11:47:54Z · @monabil08 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8902#issuecomment-3834651000)

@gabesaba I think https://github.com/kubernetes-sigs/kueue/issues/4857 is more about different resource groups as in CPU v GPU giving them a better weight instead of depending on the max aggregation. What I am proposing is more on the flavour side of things in the same resource type. For GPU for example T4 is much cheaper than A100 so it would have less impact on the weight value.

### 2026-02-05T11:39:24Z · @monabil08 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8902#issuecomment-3853074044)

@kannon92 what would be the next steps if I wanted to contribute and have this feature in, should I get some approval from the community somehow maybe through a KEP, or some other form?

- 2026-02-15T10:41:43Z · @mukund-murali referenced in PR [#9250](https://github.com/kubernetes-sigs/kueue/pull/9250)
- 2026-02-15T12:05:40Z · @mukund-wayve referenced in PR [#9251](https://github.com/kubernetes-sigs/kueue/pull/9251)

### 2026-02-16T17:51:57Z · @mukund-wayve commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8902#issuecomment-3909789074)

@gabesaba I've raised [a KEP](https://github.com/kubernetes-sigs/kueue/pull/9251). Can you review when you can please?

- 2026-02-21T10:01:56Z · @mukund-wayve referenced in issue [#9406](https://github.com/kubernetes-sigs/kueue/issues/9406)
- 2026-04-01T11:18:37Z · @mimowo referenced in issue [#10261](https://github.com/kubernetes-sigs/kueue/issues/10261)
- 2026-05-17T18:27:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8902#issuecomment-4472099453)
- 2026-05-17T18:27:52Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-05-29T16:03:17Z · @mimowo referenced in issue [#11833](https://github.com/kubernetes-sigs/kueue/issues/11833)

### 2026-06-03T04:05:15Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8902#issuecomment-4608970678)

/remove-lifecycle stale

- 2026-06-03T04:05:18Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-07-09T18:15:40Z · @khoover referenced in issue [#12910](https://github.com/kubernetes-sigs/kueue/issues/12910)
- 2026-07-20T08:55:10Z · @mimowo referenced in issue [#13209](https://github.com/kubernetes-sigs/kueue/issues/13209)

### 2026-09-09T20:06:29Z · @sanjay7178 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8902#issuecomment-5608000719)

I'd like to take this forward , I'll use https://github.com/kubernetes-sigs/kueue/pull/9251 as the base KEP and open an updated KEP PR that addresses the remaining review comments .

### 2026-10-05T16:46:38Z · @jackfrancis commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8902#issuecomment-5998949488)

@sanjay7178 Are you still eager to move this forward? We can help coordinate w/ @kannon92 and the kueue community to prioritize if you have priority cycles in the near term.

Thanks!

### 2026-10-05T17:07:39Z · @sanjay7178 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8902#issuecomment-5999286242)

Hi @jackfrancis , I would like to continue writing this proposal , Sorry for the delay I didn’t get a chance to open the PR in the meantime .

### 2026-10-05T17:12:35Z · @jackfrancis commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8902#issuecomment-5999364634)

@sanjay7178 sgtm, let me know if you'd like some help coordinating, I'll stand by :)

- 2026-10-08T11:34:35Z · @sanjay7178 referenced in PR [#16922](https://github.com/kubernetes-sigs/kueue/pull/16922)
