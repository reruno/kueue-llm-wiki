---
kind: issue
number: 3599
title: "☂️ Release v0.10.0 requirements"
url: "https://github.com/kubernetes-sigs/kueue/issues/3599"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-11-20T08:12:47Z
updated: 2024-12-16T11:35:05Z
closed: 2024-12-16T11:35:01Z
labels: []
milestone: null
assignees: []
participants: ["dgrove-oss", "mimowo", "tenzen-y"]
mentioned: ["dgrove-oss", "kannon92", "kpostoffice", "mwielgus", "mwysokin", "tenzen-y", "yaroslava-serdiuk"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 12
---

# Issue #3599: ☂️ Release v0.10.0 requirements

## Description

We are targeting the release for the first week of Dev 2024. Since the date is close and 0.9 was not so long ago we may skip release candidate.

```[tasklist]
### Must Haves
- [ ] https://github.com/kubernetes-sigs/kueue/pull/3487
- [ ] https://github.com/kubernetes-sigs/kueue/issues/3533
- [ ] https://github.com/kubernetes-sigs/kueue/issues/3658
```

```[tasklist]
### Nice To Haves
- [ ] https://github.com/kubernetes-sigs/kueue/issues/3232
- [ ] https://github.com/kubernetes-sigs/kueue/pull/3616
- [ ] https://github.com/kubernetes-sigs/kueue/issues/3589
- [ ] https://github.com/kubernetes-sigs/kueue/issues/1833
- [ ] https://github.com/kubernetes-sigs/kueue/issues/2936
- [ ] https://github.com/kubernetes-sigs/kueue/issues/3671
- [ ] https://github.com/kubernetes-sigs/kueue/issues/3663
- [ ] https://github.com/kubernetes-sigs/kueue/issues/3645
- [ ] https://github.com/kubernetes-sigs/kueue/pull/3602
```

## Timeline

### 2024-11-20T08:14:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3599#issuecomment-2487843291)

It is going to be a smaller release than before, but we make it to release the TAS rank-based ordering which is awaited by users. Let me know if we you know about some other candidate features that could make it

cc @tenzen-y @mwielgus @mwysokin @dgrove-oss @kannon92

### 2024-11-20T08:19:43Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3599#issuecomment-2487853536)

@dgrove-oss @tenzen-y Maybe we could consider graduating ConfigurableResourceTransformations to Beta?

- 2024-11-20T08:22:09Z · @mimowo changed the title from "Release v0.10.0 requirements"

### 2024-11-20T22:43:14Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3599#issuecomment-2489684189)

> Maybe we could consider graduating ConfigurableResourceTransformations to Beta?

It's relatively low risk (changing the feature gate to enable by default) and doesn't add/change any API.  There hasn't been much time to get user feedback, but that's probably ok.

### 2024-11-22T07:59:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3599#issuecomment-2493107059)

> @dgrove-oss @tenzen-y Maybe we could consider graduating ConfigurableResourceTransformations to Beta?

Does this indicate that we will graduate both ConfigurableResourceTransformations and WorkloadResourceRequestsSummary to beta?

### 2024-11-22T08:04:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3599#issuecomment-2493116616)

Yes, I see no blockers for that

### 2024-11-22T08:09:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3599#issuecomment-2493127255)

> Yes, I see no blockers for that

SGTM, let us collect feedbacks by graduating those to beta

### 2024-11-22T08:11:49Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3599#issuecomment-2493130713)

@dgrove-oss feel free to submit a PR for that

### 2024-11-28T08:08:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3599#issuecomment-2505489701)

I have updated the nice-to-haves with 3 related KEPs:
- https://github.com/kubernetes-sigs/kueue/issues/3589
- https://github.com/kubernetes-sigs/kueue/issues/1833
- https://github.com/kubernetes-sigs/kueue/issues/2936

### 2024-11-28T09:11:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3599#issuecomment-2505610778)

Also, updated the list with TAS-related pending issues.

### 2024-12-05T10:31:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3599#issuecomment-2519915865)

I'm ok to slightly postpone the original release target date to try to include the PRs which look almost ready:
- https://github.com/kubernetes-sigs/kueue/issues/1833
- https://github.com/kubernetes-sigs/kueue/issues/2936

cc @yaroslava-serdiuk @KPostOffice

### 2024-12-16T11:34:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3599#issuecomment-2545379774)

/close
We are in progress of preparing 0.10 already.

- 2024-12-16T11:35:02Z · @k8s-ci-robot closed this (completed)
- 2024-12-16T11:35:03Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3599#issuecomment-2545380011)
