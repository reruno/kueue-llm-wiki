---
kind: issue
number: 9872
title: "Change workload name generation to ensure max 63 characters (fitting as label)"
url: "https://github.com/kubernetes-sigs/kueue/issues/9872"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-03-13T15:09:18Z
updated: 2026-03-26T18:58:25Z
closed: 2026-03-26T18:58:25Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["kannon92", "mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["gabesaba", "kannon92", "sohankunkerkar", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9973]
reactions: 0
comments: 9
---

# Issue #9872: Change workload name generation to ensure max 63 characters (fitting as label)

## Description

**What would you like to be added**:
I would like to change the workload name generation to cap them at 63 characters. 

I think this is not really breaking, because in Kueue we don't rely on the algorithm. We will just cut them shorter. 

Here is the algorithm generation: https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/jobframework/workload_names.go#L30-L34

For safety we should do it behind a feature gate.

**Why is this needed**:

Some users need to use workload names in external systems as labels.

## Timeline

- 2026-03-13T15:09:20Z · @mimowo labels: added `kind/feature`
- 2026-03-13T15:09:30Z · @mimowo changed the title from "Change workload name generation to ensure max 63 characters"

### 2026-03-13T15:09:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9872#issuecomment-4055878973)

cc @tenzen-y @gabesaba @kannon92 @sohankunkerkar

### 2026-03-13T15:11:10Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9872#issuecomment-4055886655)

I don't have any objections at all, but just curious about the motivation.
Just for readability?

### 2026-03-13T15:18:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9872#issuecomment-4055933275)

I'm reach out to folks to get more details, but for what I know this is not for readability, but fast lookups in some in-house system. Annotations unfortunately don't provide fast lookups.

### 2026-03-13T15:19:30Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9872#issuecomment-4055944145)

Hmm. This could be a problem for Jobset or sub Job integration as we base name on JobSet name plus replicated job name.

I'm not as familiar with this code but do we base the name on the actual workload. If so we could get conflicts if two jobs/jobsets have identical names up to the 64 characters.

### 2026-03-13T15:23:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9872#issuecomment-4055971426)

>  This could be a problem for Jobset or sub Job integration as we base name on JobSet name plus replicated job name.

We have the hash system in Kueue. So we truncate the job name at 57, and append 1 (-) + 5 characters for the hash.

Check the reference code: https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/jobframework/workload_names.go#L30-L34

Currently we truncate further.

### 2026-03-13T15:26:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9872#issuecomment-4055995065)

Actually, we probably already have a bug for that on MultiKueue and LWS because we use workload Name for the PrebuiltWorkloadName: https://github.com/kubernetes-sigs/kueue/blob/f09ca11fcf14f0253ef7aa8b2d2853b393e680ee/pkg/controller/jobs/leaderworkerset/leaderworkerset_pod_reconciler.go#L145

So, I think we could even consider this a bugfix, still certainly need to have a feature gate.

### 2026-03-13T18:58:40Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9872#issuecomment-4057327506)

> I'm reach out to folks to get more details, but for what I know this is not for readability, but fast lookups in some in-house system. Annotations unfortunately don't provide fast lookups.

I see, that sounds good to me.

### 2026-03-18T07:44:59Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9872#issuecomment-4080398887)

/assign

- 2026-03-18T07:45:01Z · @k8s-ci-robot assigned @mbobrovskyi
- 2026-03-18T09:10:44Z · @mbobrovskyi referenced in PR [#9973](https://github.com/kubernetes-sigs/kueue/pull/9973)
- 2026-03-19T17:58:59Z · @mimowo referenced in issue [#10032](https://github.com/kubernetes-sigs/kueue/issues/10032)
- 2026-03-26T17:46:03Z · @mimowo referenced in issue [#10098](https://github.com/kubernetes-sigs/kueue/issues/10098)

### 2026-03-26T17:47:49Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9872#issuecomment-4136956758)

An analogous issue raised by another user: https://github.com/kubernetes-sigs/kueue/issues/10098. As I discuss it there, I'm leaning to have both appraoaches:
1. limit to 63 characters as opt-in
2. fix the bug for MK and LWS integrations by using annotations instead of labels even if the truncation to 63 characters is enabled

- 2026-03-26T18:58:26Z · @k8s-ci-robot closed this (completed)
- 2026-04-13T12:12:17Z · @mimowo referenced in issue [#10425](https://github.com/kubernetes-sigs/kueue/issues/10425)
- 2026-06-10T09:25:43Z · @yankay referenced in ai-dynamo/grove issue [#658](https://github.com/ai-dynamo/grove/issues/658)
- 2026-06-10T15:38:14Z · @yankay referenced in ai-dynamo/grove issue [#660](https://github.com/ai-dynamo/grove/issues/660)
