---
kind: issue
number: 6777
title: "Consider deprecating and dropping LocalQueueFlavorStatus on v1beta2"
url: "https://github.com/kubernetes-sigs/kueue/issues/6777"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-09-10T07:55:18Z
updated: 2025-10-24T07:21:36Z
closed: 2025-10-24T07:21:36Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["iomarsayed"]
participants: ["iomarsayed", "mimowo"]
mentioned: ["dgrove-oss", "gabesaba", "kannon92", "kpostoffice", "mimowo", "mwielgus", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7337]
reactions: 0
comments: 9
---

# Issue #6777: Consider deprecating and dropping LocalQueueFlavorStatus on v1beta2

## Description

We had some discussions if we should keep LocalQueueFlavorStatus. This was introduced under the [KEP-3122: Expose Flavors in LocalQueue Status](https://github.com/kubernetes-sigs/kueue/tree/main/keps/3122-expose-flavors-in-localqueue-status), see [thread](https://github.com/kubernetes-sigs/kueue/pull/4543#discussion_r1989906588).

I think the KEP introduced the API in status back before we had the on-demand API, so we didn't have a clear alternative. I think on-demand API would have been a better fit, but we already have the API.

Now, as we are approaching v1beta2 (hopefully in 0.15) I would like to align on the approach here:
1. deprecate in 0.14, drop in v1beta2 along without replacement
2. deprecate in 0.14, drop in v1beta2 along with on-demand API replacement
3. keep supported in v1beta2, but plan for the on-demand API for similar use-cases. Plan migration when ready, possibly v1beta3 of v1.
4. keep supported in v1beta2, no specific plans for on-demand API until we have contributors willing to take it

## Timeline

- 2025-09-10T07:55:19Z · @mimowo labels: added `kind/cleanup`

### 2025-09-10T07:59:28Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6777#issuecomment-3273787390)

(1.) is least amount of work but would be breaking, cc @KPostOffice @dgrove-oss @kannon92 who might be using the feature (I don't know)
(2.) is probably the cleanest, but we should act quickly if we want to do it, so that we can develop the replacement without delaying v1beta2 (similarly as we dropped QueueVisibility in favor of on-demand API)
(3.) "keep as is and defer decisions for later"
(4.) "keep as is", because the maintenance of the APi is not too high.

### 2025-09-10T07:59:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6777#issuecomment-3273788305)

cc @tenzen-y @mwielgus @mwysokin

### 2025-09-10T07:59:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6777#issuecomment-3273788595)

cc @gabesaba

### 2025-09-10T10:44:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6777#issuecomment-3274370878)

I think ideally we would like to deprecate it and ultimately drop (1.) or (2.). 

The question which could help the decision making process is if we need replacement (2.), and if we have contributors willing to work on it?

Looking for  any hints in the  community, but particularly from RedHat as I think there was some interest in the feature in the past, cc @kannon92

- 2025-09-26T08:32:37Z · @mimowo referenced in issue [#3122](https://github.com/kubernetes-sigs/kueue/issues/3122)

### 2025-10-13T16:27:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6777#issuecomment-3398207659)

As discussed on wg-batch on 9th Oct we prefer to drop the feature entirely. Still, I would prefer to do it in two steps, so the first PR would only deprecate, even if we send the follow up PR in the same release. This way we can easily rollback the dropping if it turns out that we need to keep the feature.

- 2025-10-15T07:34:33Z · @mimowo referenced in issue [#7247](https://github.com/kubernetes-sigs/kueue/issues/7247)

### 2025-10-16T13:59:53Z · @iomarsayed commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6777#issuecomment-3411038411)

/assign

- 2025-10-16T13:59:55Z · @k8s-ci-robot assigned @iomarsayed

### 2025-10-20T10:20:16Z · @iomarsayed commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6777#issuecomment-3421445123)

@mimowo 

What are the chances we will just entirely drop it for the release?
I am asking the question, because if we will drop it in the same release, why do we need to deprecate first and not just go for the drop instantly?

I think we will have the ability to rollback in both cases (If we depreciate then drop ... or just drop entirely).

Correct me if I am wrong at any point.

### 2025-10-20T10:34:00Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6777#issuecomment-3421510509)

I would deprecate for now. And potentially drop in the follow up PR.

The chances that we drop in this release are some, but dropping is a bit aggressive given the k8s deprecation policy: https://kubernetes.io/docs/reference/using-api/deprecation-policy/#deprecating-a-feature-or-behavior: "Rule #7: Deprecated behaviors must function for no less than 1 year after their announced deprecation.". 

While this is a guideline there are also exceptions https://kubernetes.io/docs/reference/using-api/deprecation-policy/#exceptions, so if the community agrees we could proceed dropping in 0.15. Also, this is k8s guideline, and in Kueue we move a bit faster, so I'm happy to consider dropping in 0.15. However, here the chances are 50% I would say. 

I want to raise this topic on the next wg-batch meeting. Note that I mentioned that on the last community meeting and there were no objections for dropping.

### 2025-10-20T11:33:45Z · @iomarsayed commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6777#issuecomment-3421696807)

Okay great, Will proceed with deprecation first.

- 2025-10-21T11:39:51Z · @iomarsayed referenced in PR [#7337](https://github.com/kubernetes-sigs/kueue/pull/7337)
- 2025-10-24T07:21:37Z · @k8s-ci-robot closed this (completed)
- 2026-08-05T05:42:29Z · @sohankunkerkar referenced in issue [#13854](https://github.com/kubernetes-sigs/kueue/issues/13854)
