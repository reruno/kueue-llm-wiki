---
kind: issue
number: 7113
title: "☂️ Graduate API to v1beta2"
url: "https://github.com/kubernetes-sigs/kueue/issues/7113"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-01T08:22:22Z
updated: 2025-11-17T08:02:48Z
closed: 2025-11-17T08:02:47Z
labels: ["kind/feature"]
milestone: null
assignees: ["mimowo"]
participants: ["amy", "kannon92", "mimowo", "tenzen-y"]
mentioned: ["amy", "gabesaba", "kannon92", "mbobrovskyi", "mwielgus", "mwysokin", "nerdeveloper", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 2
comments: 20
---

# Issue #7113: ☂️ Graduate API to v1beta2

## Description

**What would you like to be added**:

I would like to graduate the API to v1beta2.

I've done preliminary review of the wishlist in the [doc](https://docs.google.com/document/d/1UK_DnZ1Q4sUz8u9hYUTJexfw79z8pYwd9dtXEvXoEuE/).

This is going to be an interim step before [v1 graduation](https://github.com/kubernetes-sigs/kueue/issues/768).

**Why is this needed**:

To eliminate the API issues reported in the [v1beta2 wishlist](https://github.com/kubernetes-sigs/kueue/issues/768).

## Timeline

- 2025-10-01T08:22:23Z · @mimowo labels: added `kind/feature`

### 2025-10-01T08:22:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7113#issuecomment-3355262353)

/assign

- 2025-10-01T08:22:30Z · @k8s-ci-robot assigned @mimowo

### 2025-10-01T08:22:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7113#issuecomment-3355263786)

cc @tenzen-y @gabesaba @mwysokin @mwielgus @kannon92 @amy

### 2025-10-01T12:09:54Z · @amy commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7113#issuecomment-3356020029)

(maybe as a separate thread) would it be possible to also discuss a conversion webhook?

If there's any API change that involves changing CRD versions and underlying field types in the CRD, upgrading would be complicated and interrupting without one.

### 2025-10-01T12:11:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7113#issuecomment-3356026659)

Yes, conversion webhook is going to be part of the solution. I think we will need to maintain v1beta1 for 2 releases at least.

### 2025-10-01T13:09:20Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7113#issuecomment-3356222609)

Before we open the final PR for graduation, we could open a PR that has just new Go scheme just for API review which does not have conversion webhooks, and controller code changes.

After we reviewed the PR, we can open new final PR which has every scheme and implementation changes.

### 2025-10-01T13:23:47Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7113#issuecomment-3356303811)

Yes, my goal is to make reviewing easy, so my idea for PRs is something like:
1 v1beta2 is just copy of v1beta1
2. update changes for v1beta2 (main diff)
3. implementation is using v1beta2
4. conversion webhooks

To make this happen fully we should start in two weeks or so.

### 2025-10-01T14:04:38Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7113#issuecomment-3356512805)

> Yes, my goal is to make reviewing easy, so my idea for PRs is something like: 1 v1beta2 is just copy of v1beta1 2. update changes for v1beta2 (main diff) 3. implementation is using v1beta2 4. conversion webhooks
> 
> To make this happen fully we should start in two weeks or so.

SGTM, thanks.

### 2025-10-01T14:24:11Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7113#issuecomment-3356602670)

This may be too teeny of a detail to add here. But let's fold this in for workload version upgrade: https://github.com/kubernetes-sigs/kueue/issues/6938#issuecomment-3356598779

### 2025-10-09T16:26:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7113#issuecomment-3386598857)

Here is a refined [graduation plan doc](https://docs.google.com/document/d/1VpSKMZP5cWXvr7NbVM2ay2HyQA6XeymwVGXxdqdhE6Q/) we discussed today on wg-batch. PTAL

- 2025-10-13T12:34:52Z · @mimowo referenced in issue [#7245](https://github.com/kubernetes-sigs/kueue/issues/7245)
- 2025-10-14T15:03:19Z · @mimowo referenced in PR [#7265](https://github.com/kubernetes-sigs/kueue/pull/7265)
- 2025-10-14T16:26:21Z · @mimowo referenced in PR [#7267](https://github.com/kubernetes-sigs/kueue/pull/7267)
- 2025-10-15T08:03:11Z · @ganczak-commits referenced in PR [#7271](https://github.com/kubernetes-sigs/kueue/pull/7271)
- 2025-10-15T09:44:06Z · @mimowo referenced in PR [#7272](https://github.com/kubernetes-sigs/kueue/pull/7272)

### 2025-10-15T17:06:28Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7113#issuecomment-3407453487)

Looking at the KAI linter, one item I see is that our spec fields are essentially optional.

Should we make spec fields required? What was the motivation behind not requiring a spec?

- 2025-10-15T17:13:39Z · @mimowo referenced in PR [#7282](https://github.com/kubernetes-sigs/kueue/pull/7282)

### 2025-10-17T05:13:24Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7113#issuecomment-3413919086)

I created the Google Documentation to describe the API differences intuitively so that it can help with migration and API review.
Please let me know if  I am missing anything else.

https://docs.google.com/document/d/1-PNiVsSr-gETw1QSXSHfqYkQhWYvvMMYwZZ_J6ffkzs/edit?usp=sharing

- 2025-10-17T07:47:23Z · @mimowo referenced in PR [#7304](https://github.com/kubernetes-sigs/kueue/pull/7304)
- 2025-10-20T07:45:18Z · @mimowo referenced in PR [#7318](https://github.com/kubernetes-sigs/kueue/pull/7318)
- 2025-10-23T11:19:16Z · @mimowo referenced in issue [#7361](https://github.com/kubernetes-sigs/kueue/issues/7361)
- 2025-10-23T11:20:30Z · @mimowo referenced in issue [#7362](https://github.com/kubernetes-sigs/kueue/issues/7362)

### 2025-10-23T11:21:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7113#issuecomment-3436420395)

As the conversion webhooks are merged I open issues / tasks for the remaining conversions needed:
- https://github.com/kubernetes-sigs/kueue/issues/7362
- https://github.com/kubernetes-sigs/kueue/issues/7361

### 2025-10-23T12:26:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7113#issuecomment-3436662572)

Also x-refrencing this API change: https://github.com/kubernetes-sigs/kueue/issues/7342

- 2025-10-23T12:26:42Z · @mimowo referenced in issue [#7342](https://github.com/kubernetes-sigs/kueue/issues/7342)
- 2025-10-23T17:48:36Z · @mimowo referenced in PR [#7369](https://github.com/kubernetes-sigs/kueue/pull/7369)
- 2025-10-24T06:40:14Z · @mimowo referenced in issue [#7373](https://github.com/kubernetes-sigs/kueue/issues/7373)
- 2025-10-24T06:41:03Z · @mimowo referenced in issue [#7374](https://github.com/kubernetes-sigs/kueue/issues/7374)

### 2025-10-24T06:41:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7113#issuecomment-3441334889)

I have also extracted two parts:
- https://github.com/kubernetes-sigs/kueue/issues/7373
- https://github.com/kubernetes-sigs/kueue/issues/7374
Since they can be worked on independently.

### 2025-10-27T11:55:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7113#issuecomment-3450902041)

Also opened the task for documentation update:
- https://github.com/kubernetes-sigs/kueue/issues/7408

- 2025-10-27T13:33:54Z · @mimowo referenced in PR [#7410](https://github.com/kubernetes-sigs/kueue/pull/7410)
- 2025-10-30T08:32:09Z · @mimowo referenced in issue [#7437](https://github.com/kubernetes-sigs/kueue/issues/7437)

### 2025-10-30T08:32:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7113#issuecomment-3466651179)

another follow up:
- https://github.com/kubernetes-sigs/kueue/issues/7437

- 2025-10-31T07:55:11Z · @mimowo changed the title from "Graduate API to v1beta2"
- 2025-10-31T08:32:32Z · @mimowo referenced in issue [#7472](https://github.com/kubernetes-sigs/kueue/issues/7472)

### 2025-10-31T08:37:23Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7113#issuecomment-3471888262)

Summary of the remaining tasks:
- [ ] https://github.com/kubernetes-sigs/kueue/issues/7119
- [ ] https://github.com/kubernetes-sigs/kueue/issues/7342
- [ ] https://github.com/kubernetes-sigs/kueue/issues/7361
- [ ] https://github.com/kubernetes-sigs/kueue/issues/7362
- [ ] https://github.com/kubernetes-sigs/kueue/issues/7437
- [ ] https://github.com/kubernetes-sigs/kueue/issues/7472
- [ ] https://github.com/kubernetes-sigs/kueue/issues/7220
- [ ] https://github.com/kubernetes-sigs/kueue/issues/7394
- [ ] https://github.com/kubernetes-sigs/kueue/issues/5032
- [ ] https://github.com/kubernetes-sigs/kueue/issues/7584
- [ ] https://github.com/kubernetes-sigs/kueue/issues/7547
- [ ] https://github.com/kubernetes-sigs/kueue/issues/7656

Ofc let me know if something is missing.

cc @kannon92 @mbobrovskyi  @nerdeveloper

### 2025-10-31T14:29:37Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7113#issuecomment-3473347736)

FYI: I did an experiment of testing what will happen in 0.16 when we change storage to v1beta2 and all tests passed: https://github.com/kubernetes-sigs/kueue/pull/7484, so seems like we are good to go (had to only tweak importer which only operates on the storage version).

- 2025-11-03T08:20:32Z · @mimowo referenced in issue [#5032](https://github.com/kubernetes-sigs/kueue/issues/5032)
- 2025-11-06T07:50:19Z · @mimowo referenced in issue [#7547](https://github.com/kubernetes-sigs/kueue/issues/7547)
- 2025-11-07T16:14:15Z · @mimowo referenced in issue [#7584](https://github.com/kubernetes-sigs/kueue/issues/7584)
- 2025-11-14T09:07:31Z · @mimowo referenced in issue [#7656](https://github.com/kubernetes-sigs/kueue/issues/7656)

### 2025-11-17T08:02:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7113#issuecomment-3540434640)

/close
All the tasks are complete for the umbrella issue. 

Let us know if something is missing we can address it in a dedicated issue.

- 2025-11-17T08:02:47Z · @k8s-ci-robot closed this (completed)
- 2025-11-17T08:02:48Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7113#issuecomment-3540434946)
- 2025-11-17T08:03:33Z · @mimowo referenced in issue [#768](https://github.com/kubernetes-sigs/kueue/issues/768)
- 2025-11-19T16:10:53Z · @mimowo referenced in issue [#7767](https://github.com/kubernetes-sigs/kueue/issues/7767)
- 2025-11-24T07:26:26Z · @mimowo referenced in PR [#7826](https://github.com/kubernetes-sigs/kueue/pull/7826)
