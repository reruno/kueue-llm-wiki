---
kind: issue
number: 9711
title: "Support TAS defragmentation triggered by JobSet restart"
url: "https://github.com/kubernetes-sigs/kueue/issues/9711"
state: closed
state_reason: not_planned
author: mimowo
author_association: MEMBER
created: 2026-03-06T12:10:09Z
updated: 2026-12-29T07:52:42Z
closed: 2026-12-29T07:52:41Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mimowo", "sanposhiho"]
mentioned: ["giuseppett", "mwielgus", "mwysokin", "sanposhiho"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 9
---

# Issue #9711: Support TAS defragmentation triggered by JobSet restart

## Description

**What would you like to be added**:

When a JobSet is fully restarting, all Jobs are restarted it is a good opportunity to find new TAS placement for the Pods, maybe more optimal. However, currently the TAS domain assignments are not re-computed. The re-computation happens on re-admission. 

A relatively simple idea is to evict the restarting JobSet to trigger the full re-admission cycle. For that we need some APIs to communicate the express the intent.

My current idea is to have two permanent annotations, added by user on JobSet creation: 
- `kueue.x-k8s.io/evict-on-suspend: true` - instructs Kueue to "evict whenever suspended"
- `jobset.x-k8s.io/suspend-on-restart: true` - instructs JobSet controller to set `spec.suspend=true` on restart. I think this could be the same request as bumping `jobSet.status.restarts += 1`

**Why is this needed**:

To defragment capacity when full JobSet restart is required anyway.

**Completion requirements**:

Maybe there are alternative approaches to communicate the intention, so a small KEP would be userful.

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-03-06T12:10:10Z · @mimowo labels: added `kind/feature`

### 2026-03-06T12:10:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9711#issuecomment-4011384163)

cc @sanposhiho @mwysokin @mwielgus @GiuseppeTT

### 2026-03-07T01:02:21Z · @sanposhiho commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9711#issuecomment-4015064773)

This is very nice way for "opportunistic" defrag, like keep bin-packing nicely without any actual interruption (preempt running jobs).

The proposed solution looks great as a starting point. But I see the future where such rescheduling has to evolve further. e.g., in some environment, moving jobs from one to another comes with a cost even if that runs at jobset restarts. That cost might be acceptable when moving enhances the bin-packing situation, but otherwise no.
So, eventually, I would expect this feature to evict->reschedule jobsets based on the situation that the jobset is in. Like, when two mid-sized jobs fully occupy the whole rack, they don't have to be moved to somewhere else at restart as the rack is fully utilized. But, when one of them completes and now the whole rack is only partially utilized just for one mid-sized job, then it has to be moved to somewhere else possibly at restarts.

- 2026-06-07T19:07:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9711#issuecomment-4643718000)
- 2026-06-07T19:07:48Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-06-08T00:12:50Z · @sanposhiho commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9711#issuecomment-4644529706)

/remove-lifecycle stale

- 2026-06-08T00:12:52Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-10-19T23:42:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9711#issuecomment-6279801691)
- 2026-10-19T23:42:18Z · @kubernetes-prow labels: added `lifecycle/stale`

### 2026-10-30T06:17:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9711#issuecomment-6516350182)

/remove-lifecycle stale

- 2026-11-29T07:15:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/9711#issuecomment-7252356459)
- 2026-11-29T07:15:08Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-12-29T07:52:36Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/9711#issuecomment-8178623067)
- 2026-12-29T07:52:41Z · @kubernetes-prow closed this (not_planned)
- 2026-12-29T07:52:42Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/9711#issuecomment-8178625511)
