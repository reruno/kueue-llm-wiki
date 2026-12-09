---
kind: issue
number: 4615
title: "Unexport Kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/4615"
state: open
author: gabesaba
author_association: MEMBER
created: 2025-03-14T12:17:32Z
updated: 2026-10-22T18:43:53Z
closed: null
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["dgrove-oss", "gabesaba", "mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 3
comments: 22
---

# Issue #4615: Unexport Kueue

## Description

**What would you like to be cleaned**:
We currently export Kueue as a library. By moving from `pkg` to `internal`, we can unexport it.

Let's discuss whether we want to do this. If so, we need to determine what actually needs to be exported, if anything (JobFramework?)

**Downsides:**
1. Disruptive to developers
2. Maybe docs disappear from https://pkg.go.dev/sigs.k8s.io/kueue@v0.10.2/pkg (maybe reappear in internal?)

I argue that these downsides are minimal, and it seems pretty straightforward: https://github.com/kubernetes-sigs/kueue/commit/52b75f17fa8c56586dbd8637aa841a2e4534c862

**Why is this needed**:
Prevent users from taking dependencies on Kueue internals

## Timeline

- 2025-03-14T12:17:32Z · @gabesaba labels: added `kind/cleanup`

### 2025-03-14T12:35:45Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4615#issuecomment-2724554186)

> Let's discuss whether we want to do this. If so, we need to determine what actually needs to be exported, if anything (JobFramework?)

At least, we want to expose utility functions so that the external JobFramework can leverage those.
However, I agree with moving core logic like queue and scheduler to internal.

### 2025-03-14T12:51:45Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4615#issuecomment-2724596030)

In `kjob`, we use constants such as labels and annotations from `/pkg/controller/constants` and utilities from `/pkg/util`.

### 2025-03-14T12:56:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4615#issuecomment-2724609749)

Declarations of labels and annotations should be moved to api packages, as these objects are anyway api surface, so hiding constants doesn't do good. Analogously we export labels as api constants in core k8s: https://github.com/kubernetes/kubernetes/blob/611abd3bcdeb8ee513ab7814c4ac251575e48cbd/pkg/apis/batch/types.go#L26-L56

### 2025-03-14T13:41:34Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4615#issuecomment-2724747142)

> Declarations of labels and annotations should be moved to api packages, as these objects are anyway api surface, so hiding constants doesn't do good. Analogously we export labels as api constants in core k8s: https://github.com/kubernetes/kubernetes/blob/611abd3bcdeb8ee513ab7814c4ac251575e48cbd/pkg/apis/batch/types.go#L26-L56

We want to select labels and annotations that we need to expose since I guess all labels and annotations do not need to be exposed, right?

### 2025-03-14T13:47:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4615#issuecomment-2724762093)

> We want to select labels and annotations that we need to expose since I guess all labels and annotations do not need to be exposed, right?

Maybe, probably alpha-level labels & annots don't need to be exposed.
Certainly all labels & annotations used by kjob should be exposed, so that we don't use the util package.

- 2025-03-14T13:49:34Z · @mimowo referenced in kubernetes-sigs/kjob issue [#79](https://github.com/kubernetes-sigs/kjob/issues/79)

### 2025-03-14T13:50:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4615#issuecomment-2724768399)

Opened the issue for kjob: https://github.com/kubernetes-sigs/kjob/issues/79, it will require both PRs in Kueue and kjob

### 2025-03-18T19:00:33Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4615#issuecomment-2734424427)

fwiw, in the AppWrapper 1.0.x branch (which is AppWrapper as an external framework against Kueue 0.10), we imported the following Kueue packages:
```
	utilslices "sigs.k8s.io/kueue/pkg/util/slices"
	utilmaps "sigs.k8s.io/kueue/pkg/util/maps"
	"sigs.k8s.io/kueue/pkg/podset"
	"sigs.k8s.io/kueue/pkg/controller/jobframework"
```

### 2025-03-19T07:38:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4615#issuecomment-2735605949)

Packages representing APIs and jobfframework will continue to be exported. 

However the other packages like utils for maps we will unexport at some point, so I would suggest to migrate away from them in AppWrapper, as we did in kjob. So that at least the project we know about don't use the packages which are going to be unexported.

### 2025-03-19T13:50:56Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4615#issuecomment-2736724203)

> Packages representing APIs and jobfframework will continue to be exported.
> 
> However the other packages like utils for maps we will unexport at some point, so I would suggest to migrate away from them in AppWrapper, as we did in kjob. So that at least the project we know about don't use the packages which are going to be unexported.

Right.  We did eliminate imports of the all the non-API packages in AppWrapper 0.11 (built against Kueue 0.11.0-rc.0).   Part of that was having our own copy of `maps.MergeKeepFirst` and `maps.HaveConflict` because AppWrapper needs that functionality internally to provide the utility used by`RunWithPodSetsInfo`.

- 2025-04-10T15:00:27Z · @mimowo referenced in issue [#4921](https://github.com/kubernetes-sigs/kueue/issues/4921)
- 2025-06-17T13:59:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4615#issuecomment-2980500204)
- 2025-06-17T13:59:24Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-17T14:00:04Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4615#issuecomment-2980502540)

/remove-lifecycle stale

- 2025-06-17T14:00:06Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-06-24T06:43:21Z · @mimowo referenced in PR [#5729](https://github.com/kubernetes-sigs/kueue/pull/5729)
- 2025-08-05T14:32:31Z · @mimowo referenced in PR [#6210](https://github.com/kubernetes-sigs/kueue/pull/6210)
- 2025-09-15T14:33:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4615#issuecomment-3292496018)
- 2025-09-15T14:33:41Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-15T14:48:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4615#issuecomment-3292580839)

/remove-lifecycle stale

- 2025-09-15T14:48:07Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-12-14T15:14:09Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4615#issuecomment-3651446390)
- 2025-12-14T15:14:11Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-13T16:02:43Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4615#issuecomment-3745145006)
- 2026-01-13T16:02:45Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-01-13T16:07:26Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4615#issuecomment-3745167574)

/remove-lifecycle rotten

- 2026-01-13T16:07:29Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-04-13T16:08:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4615#issuecomment-4237878618)
- 2026-04-13T16:08:52Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-13T16:10:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4615#issuecomment-4237887863)

/remove-lifecycle stale

- 2026-04-13T16:10:25Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-07-12T16:43:32Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4615#issuecomment-4951961250)
- 2026-07-12T16:43:34Z · @kubernetes-prow labels: added `lifecycle/stale`

### 2026-07-13T05:26:54Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4615#issuecomment-4954719907)

/remove-lifecycle stale

- 2026-07-13T05:26:56Z · @kubernetes-prow labels: removed `lifecycle/stale`
- 2026-08-06T01:22:14Z · @thc1006 referenced in issue [#13886](https://github.com/kubernetes-sigs/kueue/issues/13886)
- 2026-10-22T17:17:28Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4615#issuecomment-6346786041)
- 2026-10-22T17:17:31Z · @kubernetes-prow labels: added `lifecycle/stale`

### 2026-10-22T18:43:50Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4615#issuecomment-6348534644)

/remove-lifecycle stale

- 2026-10-22T18:43:53Z · @kubernetes-prow labels: removed `lifecycle/stale`
