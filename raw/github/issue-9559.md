---
kind: issue
number: 9559
title: "Add TASBalancedPlacement as a workload-level setting"
url: "https://github.com/kubernetes-sigs/kueue/issues/9559"
state: open
author: varunsyal
author_association: CONTRIBUTOR
created: 2026-02-27T09:37:21Z
updated: 2026-12-16T10:35:02Z
closed: null
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["mimowo", "pajakd", "varunsyal"]
mentioned: ["dundysm", "mimowo", "mwysokin", "varunsyal"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 6
---

# Issue #9559: Add TASBalancedPlacement as a workload-level setting

## Description

**What would you like to be added**:
Today, we can use the `TASBalancedPlacement` feature gate to set a global cluster-wide placement strategy. Can we add this at the workload-level as well? If it makes sense, the same could be done for other placement strategies supported by Kueue like `BestFit`.

**Why is this needed**:

This could enable use cases, where we can set  one global policy regarding the placement at the cluster level, but allow workloads to specify and override this through an annotation.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [x ] API change
- [x ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-02-27T09:37:22Z · @varunsyal labels: added `kind/feature`
- 2026-05-28T09:57:45Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9559#issuecomment-4562852832)
- 2026-05-28T09:57:47Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-05-28T09:59:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9559#issuecomment-4562865831)

/remove-lifecycle stale
cc @mwysokin

- 2026-05-28T09:59:07Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-10-19T11:41:18Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9559#issuecomment-6266366712)
- 2026-10-19T11:41:21Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-11-18T12:26:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/9559#issuecomment-6978534349)
- 2026-11-18T12:27:02Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-12-16T10:21:34Z · @pajakd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9559#issuecomment-7767215500)

/remove-lifecycle rotten

Reviving this issue to continue discussing an API to replace the `TASBalancedPlacement` feature gate (following up on #21178).

AI disclosure: this comment was drafted and posted with the help of an AI assistant.

- 2026-12-16T10:21:38Z · @kubernetes-prow labels: removed `lifecycle/rotten`
- 2026-12-16T10:29:02Z · @pajakd referenced in PR [#21178](https://github.com/kubernetes-sigs/kueue/pull/21178)

### 2026-12-16T10:35:02Z · @pajakd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9559#issuecomment-7767575268)

cc @mimowo @varunsyal @dundysm

To replace the alpha `TASBalancedPlacement` feature gate with an API we could have a workload/PodSet-level opt-in Annotation: `kueue.x-k8s.io/podset-balanced-placement: "true"` (rejecting any other value), valid only when `podset-preferred-topology` is set. Alternative: an enum (e.g. `BestFit` / `Balanced`)

If this direction looks good and we have agreement on boolean vs. enum (and on demand), the next step is a small update to KEP-2724 before the implementation PR.
