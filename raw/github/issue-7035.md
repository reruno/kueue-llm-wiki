---
kind: issue
number: 7035
title: "Graduate WorkloadRequestUseMergePatch to Beta"
url: "https://github.com/kubernetes-sigs/kueue/issues/7035"
state: open
author: mimowo
author_association: MEMBER
created: 2025-09-29T07:47:47Z
updated: 2026-12-28T12:51:38Z
closed: null
labels: ["kind/feature", "lifecycle/stale"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo", "mszadkow", "mwysokin", "tenzen-y"]
mentioned: ["gabesaba", "mbobrovskyi", "mimowo", "mszadkow", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 16
---

# Issue #7035: Graduate WorkloadRequestUseMergePatch to Beta

## Description

**What would you like to be added**:

To enable graduation of the WorkloadRequestUseMergePatch to Beta we need ensure the Workload conditions are not lost due to patches sent by scheduler: 

https://github.com/kubernetes-sigs/kueue/pull/6765/files#diff-fb3d6b36d3cd727e1dd2353fb86c0aee0bfaae1c900e0f005ab913620021d551R663-R666

Introduced in the https://github.com/kubernetes-sigs/kueue/pull/6765

One idea is to use "strict=true" mode, but for that we need to:
1. investigate the performance impact, analyze the results from the perf tests
2. introduce some retry strategy so that the scheduler could Get the new workload (from informer cache) before patching. See related: https://github.com/kubernetes-sigs/kueue/issues/6992

**Why is this needed**:

Overriding conditions set on workload by other controllers is very tricky.

## Timeline

- 2025-09-29T07:47:48Z · @mimowo labels: added `kind/feature`

### 2025-09-29T07:49:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7035#issuecomment-3345506822)

cc @tenzen-y @mszadkow @mbobrovskyi @mwysokin I think we need to think more how to solve this issue before going to Beta. The implementation in Alpha can "remove" any conditions added to the Workload concurrently by other controllers.

### 2025-09-29T17:19:24Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7035#issuecomment-3348139306)

Ok I synced with @mwysokin . I think the first step should be to test actually the current behavior with `WorkloadRequestUseMergePatch` enabled, and document the risks. Otherwise it remains unclear if we can recommend it already for the users to use or not. 

cc @mszadkow would it be possible to list the remaining user-observable issues when WorkloadRequestUseMergePatch is enabled?

### 2025-09-30T08:38:02Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7035#issuecomment-3350704724)

/assign

- 2025-09-30T08:38:04Z · @k8s-ci-robot assigned @mszadkow

### 2025-10-02T07:11:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7035#issuecomment-3359513770)

Actually, I have an idea that we could introduce another feature gate and graduate Patch as the default mechanism for Eviction already. This will fix the second point here: https://github.com/kubernetes-sigs/kueue/issues/6158 already, and using  Patch from controllers is easy and safe. This is worth doing IMO even if SSA is fixed upstream.

The only currently known complication about Patch is in Scheduler, so we would handle that problem separately.

wdyt @mszadkow @mbobrovskyi @tenzen-y @mwysokin ?

- 2025-10-06T08:21:51Z · @mimowo referenced in PR [#7171](https://github.com/kubernetes-sigs/kueue/pull/7171)
- 2025-10-09T07:07:46Z · @mimowo referenced in issue [#3540](https://github.com/kubernetes-sigs/kueue/issues/3540)

### 2025-10-09T07:19:59Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7035#issuecomment-3384483797)

Ok, I spent some more time playing with the status quo of WorkloadRequestUseMergePatch, and I could confirm that enabling the feature risks dropping some conditions set on the Workload by a controller, or user. 

The options I can see:
1. keep as is,
2. use strict=true mode (comparing ResourceVersion)  in scheduler and let it retry on the next scheduling cycle
3. use strict=true mode in scheduler, and re-try the same patch after fetching the new version in a loop (as proposed in https://github.com/kubernetes-sigs/kueue/issues/6992)

Here is my assessment:
(1.) makes me anxious to recommend as default (moving to Beta). Users may have custom controllers and code interacting with the Workload objects, dropping the conditions will be tricky for them. Also, it makes us long term always wonder during reviews "is it compatible with the dropping of conditions". 
(2.) I think the main concern raised is performance, however I tested it with the PR https://github.com/kubernetes-sigs/kueue/pull/7171 and our scheduler performance tests didn't detect any noticeable impact.
(3.) this will complicate the code noticeable, which is already tricky. Seems like premature optimization at this point. Also, it might be slower in some cases. Say, the generated patch will always conflict, and so we will retry the bad patch multiple times, wasting time. To make sure the patch is correct we need to re-do the entire scheduling cycle.

So my proposed path forward:
Let's go with (2.) as we don't have any experimental evidence the performance of scheduling is significantly worsened. It will keep the code simple to reason about. Then we go with that to Beta. If we have reports saying the performance is worsened (I think unlikely) we can recommend disabling WorkloadRequestUseMergePatch as mitigation, and work on the improvements a'la (3.). 

Please let me know @mwysokin @tenzen-y @gabesaba if you are ok with this plan

### 2025-10-09T08:10:43Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7035#issuecomment-3384667295)

@mimowo I'd go with 2 and consider 3 as graduation criteria to GA if we hear feedback that there are issues with 2.

- 2025-10-13T12:32:08Z · @mimowo changed the title from "Unblock graduation of WorkloadRequestUseMergePatch to Beta"
- 2025-10-13T12:34:52Z · @mimowo referenced in issue [#7245](https://github.com/kubernetes-sigs/kueue/issues/7245)
- 2025-10-13T12:51:34Z · @mszadkow referenced in PR [#7246](https://github.com/kubernetes-sigs/kueue/pull/7246)
- 2025-10-14T08:02:50Z · @mszadkow referenced in PR [#7256](https://github.com/kubernetes-sigs/kueue/pull/7256)
- 2025-10-15T10:40:23Z · @mszadkow referenced in PR [#7274](https://github.com/kubernetes-sigs/kueue/pull/7274)
- 2025-12-01T12:19:24Z · @mimowo referenced in issue [#8019](https://github.com/kubernetes-sigs/kueue/issues/8019)
- 2025-12-02T06:57:44Z · @mbobrovskyi referenced in PR [#8029](https://github.com/kubernetes-sigs/kueue/pull/8029)
- 2025-12-02T08:13:06Z · @mbobrovskyi referenced in PR [#8031](https://github.com/kubernetes-sigs/kueue/pull/8031)
- 2025-12-03T09:27:20Z · @mbobrovskyi referenced in PR [#8056](https://github.com/kubernetes-sigs/kueue/pull/8056)
- 2025-12-03T16:17:06Z · @mbobrovskyi referenced in PR [#8059](https://github.com/kubernetes-sigs/kueue/pull/8059)
- 2025-12-03T16:45:51Z · @mbobrovskyi referenced in PR [#8060](https://github.com/kubernetes-sigs/kueue/pull/8060)
- 2025-12-04T06:24:46Z · @mbobrovskyi referenced in PR [#8063](https://github.com/kubernetes-sigs/kueue/pull/8063)
- 2025-12-08T09:21:23Z · @mbobrovskyi referenced in PR [#8122](https://github.com/kubernetes-sigs/kueue/pull/8122)
- 2025-12-08T09:59:36Z · @mbobrovskyi referenced in PR [#8125](https://github.com/kubernetes-sigs/kueue/pull/8125)
- 2025-12-08T10:44:13Z · @mbobrovskyi referenced in PR [#8126](https://github.com/kubernetes-sigs/kueue/pull/8126)
- 2025-12-08T11:44:50Z · @mbobrovskyi referenced in PR [#8128](https://github.com/kubernetes-sigs/kueue/pull/8128)
- 2025-12-08T11:58:57Z · @mbobrovskyi referenced in PR [#8129](https://github.com/kubernetes-sigs/kueue/pull/8129)
- 2025-12-08T12:04:21Z · @mbobrovskyi referenced in PR [#8130](https://github.com/kubernetes-sigs/kueue/pull/8130)
- 2026-01-11T12:38:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7035#issuecomment-3734499287)
- 2026-01-11T12:38:23Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-01-15T10:55:50Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7035#issuecomment-3754164849)

/remove-lifecycle stale

- 2026-01-15T10:55:53Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-01-15T11:18:36Z · @mimowo referenced in issue [#3476](https://github.com/kubernetes-sigs/kueue/issues/3476)

### 2026-01-15T11:20:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7035#issuecomment-3754250002)

We have this feature planned for 0.16, but I'm considering to postpone that.

First, let's review the motivation from https://github.com/kubernetes-sigs/kueue/issues/6158:
1. It causes this bug: https://github.com/kubernetes-sigs/kueue/issues/3540 (the upstream https://github.com/kubernetes/kubernetes/issues/113482 is unsolved for 3 years and unlikely to be solved any time soon)
2. It makes some features harder than expected, for example MultiKueue clearing of nominatedClusterNames field. This field is expected to be set by external controller, and so Kueue cannot clear it on eviction, or when setting clusterName using SSA. Ticketed under: https://github.com/kubernetes-sigs/kueue/issues/6185

Re 1: this still remains an open issue in k8s core, but we have mitigated the problem for environment variables in Kueue by https://github.com/kubernetes-sigs/kueue/pull/7425. Still, the problem remains for Ports, but I haven't heard a user being affected by this yet.

Re 2: this remains an issue for Kueue, but (1) there exists a workaround - the MultiKueue dispatcher users can use SSA also with the specific manager field, (2) maybe we can restructure the API so that SSA is not a problem here (for v1 or v1beta3). I opened https://github.com/kubernetes-sigs/kueue/issues/8607 to do so.

Also, I'm hesitant because once this feature is enabled on a cluster it is tricky to disable, because SSA may have trouble clearing some fields (eg. status.admission) if this was set by the PATCH.

So for the time being I suggest to (a) stay on SSA by default, (b) consider API for Dispatcher API (current status.nominatedClusterNames) which does not suffer the problem, (c) maintain both mechanisms for the time being.

- 2026-01-15T11:23:59Z · @mimowo referenced in issue [#8607](https://github.com/kubernetes-sigs/kueue/issues/8607)

### 2026-01-15T11:28:34Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7035#issuecomment-3754274888)

> Also, I'm hesitant because once this feature is enabled on a cluster it is tricky to disable, because SSA may have trouble clearing some fields (eg. status.admission) if this was set by the PATCH.

AFAIK, yes. The PATCH doesn't add a field manager. client-side apply (PATCH) manages the object as a unit (does not manage each field separately).

> So for the time being I suggest to (a) stay on SSA by default, (b) consider API for Dispatcher API (current status.nominatedClusterNames) which does not suffer the problem, (c) maintain both mechanisms for the time being.

I agree with this.

- 2026-01-23T16:39:20Z · @mszadkow referenced in issue [#8767](https://github.com/kubernetes-sigs/kueue/issues/8767)
- 2026-04-15T11:36:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7035#issuecomment-4251648073)
- 2026-04-15T11:36:54Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-15T11:40:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7035#issuecomment-4251671655)

/remove-lifecycle stale
let's keep the idea open for a while longer. I haven't thought about this recently

- 2026-04-15T11:40:44Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-07-14T12:24:38Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7035#issuecomment-4969109809)
- 2026-07-14T12:24:41Z · @kubernetes-prow labels: added `lifecycle/stale`

### 2026-07-14T12:37:12Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7035#issuecomment-4969214888)

/remove-lifecycle stale

- 2026-07-14T12:37:15Z · @kubernetes-prow labels: removed `lifecycle/stale`

### 2026-09-29T12:35:52Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7035#issuecomment-5890429040)

/unassign

- 2026-09-29T12:35:54Z · @kubernetes-prow unassigned @mszadkow
- 2026-11-05T08:14:49Z · @thc1006 referenced in PR [#18338](https://github.com/kubernetes-sigs/kueue/pull/18338)
- 2026-12-23T13:16:25Z · @pajakd referenced in PR [#21408](https://github.com/kubernetes-sigs/kueue/pull/21408)
- 2026-12-28T12:51:36Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7035#issuecomment-8150824644)
- 2026-12-28T12:51:38Z · @kubernetes-prow labels: added `lifecycle/stale`
