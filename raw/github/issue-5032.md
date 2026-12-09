---
kind: issue
number: 5032
title: "v1beta2: Delete .enable field from FairSharing API in config"
url: "https://github.com/kubernetes-sigs/kueue/issues/5032"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-04-17T09:05:24Z
updated: 2025-11-13T17:07:41Z
closed: 2025-11-13T17:07:41Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["gabesaba", "kannon92", "mbobrovskyi", "mimowo", "PBundyra"]
mentioned: ["dgrove-oss", "gabesaba", "mimowo", "mwielgus", "mwysokin", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7583]
reactions: 0
comments: 14
---

# Issue #5032: v1beta2: Delete .enable field from FairSharing API in config

## Description

**What would you like to be cleaned**:
- Remove `.enable` field from the FairSharing config API

**Why is this needed**:
With changes introduced by https://github.com/kubernetes-sigs/kueue/pull/4252 we have two modes of FairSharing. One of them is defined by `.preemptionStrategies`, and the second one by `.admissionFairSharing` field. Hence, the `.enable` field is redundant and allows user defining invalid states e.g. when `enabled=true` but both `preemptionStrategies` and `admissionFairSharing` are empty

## Timeline

- 2025-04-17T09:05:24Z · @PBundyra labels: added `kind/cleanup`

### 2025-04-17T09:06:17Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5032#issuecomment-2812257224)

Is we agree on this change, I'll add it to v1beta2 wishlist
cc @mimowo @tenzen-y @gabesaba @mwielgus

### 2025-04-17T09:14:53Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5032#issuecomment-2812277076)

I support this change. It will make the API more intuitive for users, and harder to misconfigure.

We may want to add to the v1beta2 wishlist:

A dedicated field for PreemptionFairSharing (perhaps with a better name), and one for AdmissionFairSharing, so it is crystal clear that preemptionStrategies is applying to this preemption mode. It will also allow those modes to be cleanly extended/modified as needed in the future

### 2025-04-17T09:40:21Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5032#issuecomment-2812336788)

sounds reasonable, the reason we introduced the "enable" field in knobs for some features was to enable administrators to enable / disable a feature without losing the configuration. This seemed like a reasonable use-case, but I'm not sure if this is "best practice" or commonly used strategy in other projects. 

If we decide on that I would suggest to apply the same approach to other configuration aspects, such as WaitForPodsReady too, for consistency and clear approach. I'm personally ok either way.

cc @tenzen-y @dgrove-oss wdyt?

### 2025-04-18T13:07:09Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5032#issuecomment-2815417777)

+1 on this. I do think we should maybe not delete a field from a beta API though. I would be happy with deprecation for a release and then a removal. 

We could also remove it when we promote the config apis to v1?

- 2025-04-18T14:07:34Z · @PBundyra referenced in PR [#4252](https://github.com/kubernetes-sigs/kueue/pull/4252)
- 2025-04-24T15:42:50Z · @mimowo referenced in PR [#4581](https://github.com/kubernetes-sigs/kueue/pull/4581)
- 2025-05-05T13:28:50Z · @gabesaba referenced in PR [#4687](https://github.com/kubernetes-sigs/kueue/pull/4687)
- 2025-08-03T13:56:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5032#issuecomment-3148440444)
- 2025-08-03T13:56:36Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-08-04T08:16:03Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5032#issuecomment-3149588466)

/remove-lifecycle stale

- 2025-08-04T08:16:05Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-11-02T09:02:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5032#issuecomment-3477694656)
- 2025-11-02T09:02:07Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-11-03T08:19:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5032#issuecomment-3479373612)

/remove-lifecycle stale

- 2025-11-03T08:19:53Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-11-03T08:20:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5032#issuecomment-3479375583)

Oh, we forgot to add it to v1beta2 wishlist. Let me add it still as a nice to have here: https://github.com/kubernetes-sigs/kueue/issues/7113

### 2025-11-03T08:20:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5032#issuecomment-3479376213)

/retitle v1beta2: Delete .enable field from FairSharing API in config

- 2025-11-03T08:20:47Z · @k8s-ci-robot changed the title from "Delete `.enable` field from FairSharing API in config"
- 2025-11-03T08:21:14Z · @mimowo referenced in issue [#7113](https://github.com/kubernetes-sigs/kueue/issues/7113)

### 2025-11-03T08:24:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5032#issuecomment-3479387012)

I'm not totally sure if we want to drop the "enable" field, maybe just adding validation to prevent this: "Hence, the .enable field is redundant and allows user defining invalid states e.g. when enabled=true but both preemptionStrategies and admissionFairSharing are empty" - basically validate against "enable=true" and empty preemptionStrategies, wdyt @PBundyra ?

### 2025-11-04T12:52:14Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5032#issuecomment-3485853486)

I still think having `.enable` field in the API is a bad design

>  the reason we introduced the "enable" field in knobs for some features was to enable administrators to enable / disable a feature without losing the configuration

I don't think we should be hinted by such a motivation. An admin is able to copy and save the old configuration and it's fairly easy. If there's no technical setback of improving this API, and it's mainly about ease of use for an admin (switching the field vs saving old configuration) then I wouldn't treat it as a blocker

### 2025-11-04T13:02:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5032#issuecomment-3485903445)

I'm ok with that, but then should we also adjust waitaforapodsaready and inetrnalCertManagement, seems desired to have consistent API.

 cc @mwysokin as it may potentially also impact upgrades

### 2025-11-07T14:52:14Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5032#issuecomment-3503011514)

/assign

- 2025-11-07T14:52:16Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-11-07T15:46:00Z · @mbobrovskyi referenced in PR [#7583](https://github.com/kubernetes-sigs/kueue/pull/7583)
- 2025-11-07T16:13:56Z · @mimowo referenced in issue [#7584](https://github.com/kubernetes-sigs/kueue/issues/7584)
- 2025-11-13T17:07:41Z · @k8s-ci-robot closed this (completed)
