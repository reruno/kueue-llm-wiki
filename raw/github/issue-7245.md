---
kind: issue
number: 7245
title: "☂️ Release 0.15 Plan"
url: "https://github.com/kubernetes-sigs/kueue/issues/7245"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-13T12:34:51Z
updated: 2025-11-24T17:03:23Z
closed: 2025-11-24T17:03:22Z
labels: []
milestone: null
assignees: []
participants: ["amy", "kannon92", "khrm", "mimowo"]
mentioned: ["amy", "gabesaba", "kannon92", "khrm", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 5
comments: 12
---

# Issue #7245: ☂️ Release 0.15 Plan

## Description

As usual it is time to compile the list of issues for 0.15. The tentative release date is 17 th November as per https://github.com/kubernetes-sigs/kueue/issues/3588#issuecomment-2615210474

Nice to Haves

- https://github.com/kubernetes-sigs/kueue/issues/7113
- https://github.com/kubernetes-sigs/kueue/issues/6757 
- https://github.com/kubernetes-sigs/kueue/issues/7035
- https://github.com/kubernetes-sigs/kueue/issues/7214
- https://github.com/kubernetes-sigs/kueue/issues/3258
- https://github.com/kubernetes-sigs/kueue/issues/7220
- https://github.com/kubernetes-sigs/kueue/issues/6915
- https://github.com/kubernetes-sigs/kueue/issues/6334
- https://github.com/kubernetes-sigs/kueue/issues/6488
- https://github.com/kubernetes-sigs/kueue/issues/6184
- https://github.com/kubernetes-sigs/kueue/issues/5313
- https://github.com/kubernetes-sigs/kueue/issues/5704
- https://github.com/kubernetes-sigs/kueue/issues/7244
- https://github.com/kubernetes-sigs/kueue/issues/6714
- https://github.com/kubernetes-sigs/kueue/issues/7213
- https://github.com/kubernetes-sigs/kueue/issues/6658
- https://github.com/kubernetes-sigs/kueue/issues/7610

## Timeline

### 2025-10-13T12:35:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7245#issuecomment-3397351502)

cc @tenzen-y @gabesaba @kannon92 @amy @mwysokin

### 2025-10-13T16:25:11Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7245#issuecomment-3398200984)

LGTM!

- 2025-10-17T06:27:48Z · @mimowo referenced in issue [#6915](https://github.com/kubernetes-sigs/kueue/issues/6915)
- 2025-10-31T07:54:59Z · @mimowo changed the title from "Release 0.15 Plan"

### 2025-11-04T09:33:04Z · @khrm commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7245#issuecomment-3484883513)

Can we plan for #2349 to move to beta?  We have tested it, but we expected a thorough testing to be done either this week or before next week.

### 2025-11-04T09:36:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7245#issuecomment-3484897765)

If no objections I think this is ok, the feature is anyway controlled by configMap knob which provides safety. Yes, some end-to-end testing and adoption will be extra helpful to guide the decision.

### 2025-11-04T12:51:56Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7245#issuecomment-3485852303)

@khrm wouls you be able to put up a PR to promote that feature to beta?

### 2025-11-04T12:56:45Z · @khrm commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7245#issuecomment-3485873561)

Yes. @kannon92 This week we are doing some multicluster performance benchmarking using this feature. I will raise this next week.

### 2025-11-04T17:02:36Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7245#issuecomment-3487074397)

@khrm would be super curious if y'all are allowed to publish the results of the benchmarking

- 2025-11-13T07:08:52Z · @mimowo referenced in issue [#7626](https://github.com/kubernetes-sigs/kueue/issues/7626)

### 2025-11-14T14:54:46Z · @khrm commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7245#issuecomment-3533156455)

@amy Sure. I would share this in next WG call.

### 2025-11-14T18:40:46Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7245#issuecomment-3534085489)

As we are approaching the release, let me list the remaining ones based on priority / time to finish

Still trying to get them in:
- https://github.com/kubernetes-sigs/kueue/issues/6757 
- https://github.com/kubernetes-sigs/kueue/issues/6334
- https://github.com/kubernetes-sigs/kueue/issues/6714
- https://github.com/kubernetes-sigs/kueue/issues/5704
- https://github.com/kubernetes-sigs/kueue/issues/7610

Unlikely at this point:
- https://github.com/kubernetes-sigs/kueue/issues/7035
- https://github.com/kubernetes-sigs/kueue/issues/6488
- https://github.com/kubernetes-sigs/kueue/issues/6915

### 2025-11-17T11:02:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7245#issuecomment-3541194827)

Adding to consider: https://github.com/kubernetes-sigs/kueue/issues/7610

### 2025-11-24T17:03:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7245#issuecomment-3571819884)

/close 
Let's track the remaining discussion under https://github.com/kubernetes-sigs/kueue/issues/7626

- 2025-11-24T17:03:22Z · @k8s-ci-robot closed this (completed)
- 2025-11-24T17:03:23Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7245#issuecomment-3571820233)
