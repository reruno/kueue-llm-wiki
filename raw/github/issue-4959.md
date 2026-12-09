---
kind: issue
number: 4959
title: "TAS: support ProvisioningRequests"
url: "https://github.com/kubernetes-sigs/kueue/issues/4959"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-04-14T14:00:27Z
updated: 2025-05-20T10:31:52Z
closed: 2025-05-14T12:49:21Z
labels: ["kind/feature"]
milestone: null
assignees: ["mimowo"]
participants: ["gabesaba", "mimowo", "sohankunkerkar"]
mentioned: ["gabesaba", "mimowo", "mwielgus", "mwysokin", "sohankunkerkar", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5052]
reactions: 0
comments: 13
---

# Issue #4959: TAS: support ProvisioningRequests

## Description

**What would you like to be added**:

Support for ProvisioningRequests .

**Why is this needed**:

To make TAS work with autoscaling.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-04-14T14:00:27Z · @mimowo labels: added `kind/feature`

### 2025-04-14T14:00:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4959#issuecomment-2801816618)

cc @tenzen-y @mwielgus @mwysokin 
/assign

- 2025-04-14T14:00:49Z · @k8s-ci-robot assigned @mimowo
- 2025-04-16T11:55:08Z · @mimowo referenced in issue [#5002](https://github.com/kubernetes-sigs/kueue/issues/5002)

### 2025-04-17T15:54:28Z · @sohankunkerkar commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4959#issuecomment-2813406841)

@mimowo, can I pick up some of the stuff here? I'm happy to shadow you if possible.

### 2025-04-17T16:20:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4959#issuecomment-2813474936)

Hi @sohankunkerkar , sounds great. Currently I'm prototyping the following high-level idea:

If the workload requires TAS and ProvRequest, then:
1. skip computation of TAS assignment in the first pass of scheduler, just assign let it assign QuotaReservation
2. force scheduler to do another pass on the workload when QuotaReserved and all checks are green (incl. ProvReq)
3. the second (delayed) scheduling pass will be consistent with the choices about quota reservation, but more detailed (will include TAS assignments)

When I have something working in a publishable state (hopefully tomorrow) I will push it as a draft PR. I will appreciate working together on the design details, review, testing and other spin off tasks.

- 2025-04-18T18:19:53Z · @mimowo referenced in PR [#5052](https://github.com/kubernetes-sigs/kueue/pull/5052)
- 2025-04-24T12:01:09Z · @mimowo referenced in PR [#5078](https://github.com/kubernetes-sigs/kueue/pull/5078)

### 2025-04-25T17:06:43Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4959#issuecomment-2830966133)

@mimowo Is there anything I can help you with apart from reviewing the KEP? I’d love to get more involved!

### 2025-04-25T17:13:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4959#issuecomment-2830983281)

@sohankunkerkar sure, some early feedback on the impl would be nice. FYI I'm ooo next week.

### 2025-04-25T17:25:06Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4959#issuecomment-2831005100)

Since I'm ooo next week, aside from reviewing, if you want to code a little bit, then we still need the requeuing with exponential delay. Feel free to prototype on your branch (PR based on top of mine). For that I was thinking of either extend the Workload.Info struct with `secondPass {requeueCount, requeueAt}`, or embedded mapping inside the queue. Be aware that the feature is a priority for 0.12, so addressing remarks and merging both PRs will be time sensitive.

### 2025-04-25T17:43:51Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4959#issuecomment-2831045590)

Also, I have another ask, and more isolated and important - prepare a PR which extracts the fix in this code fragment: https://github.com/kubernetes-sigs/kueue/pull/5052/files#diff-fb3d6b36d3cd727e1dd2353fb86c0aee0bfaae1c900e0f005ab913620021d551R213-R228

This bug was discovered by this test: https://github.com/kubernetes-sigs/kueue/pull/5052/files#diff-95ef2b4868044a4fbcc96fcda6df858f3b79548d2e4548fafcd9280114928dfcR1705.

Basically, after restart sometimes the cache is not yet populated, and cq might be still nil. The idea of the fix is to skip based on NoFit, before we call cq.Parent(). 

Ideally, I would like to extract the fix to a separate PR with dedicated test (either TAS or pure quota), so that we can cherry-pick if previous releases are affected., and I think 0.11 is affected: https://github.com/kubernetes-sigs/kueue/blob/ebc7ad9b840fa40ed20e070197fc08e5e5d980b1/pkg/scheduler/scheduler.go#L216. So, ideally, we can write a test which is independent of the new code changes.

- 2025-04-28T18:52:36Z · @sohankunkerkar referenced in PR [#5138](https://github.com/kubernetes-sigs/kueue/pull/5138)
- 2025-05-14T12:49:21Z · @k8s-ci-robot closed this (completed)
- 2025-05-16T08:07:40Z · @mimowo referenced in issue [#5267](https://github.com/kubernetes-sigs/kueue/issues/5267)

### 2025-05-20T10:04:02Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4959#issuecomment-2893752984)

> Also, I have another ask, and more isolated and important - prepare a PR which extracts the fix in this code fragment: https://github.com/kubernetes-sigs/kueue/pull/5052/files#diff-fb3d6b36d3cd727e1dd2353fb86c0aee0bfaae1c900e0f005ab913620021d551R213-R228
> 
> This bug was discovered by this test: https://github.com/kubernetes-sigs/kueue/pull/5052/files#diff-95ef2b4868044a4fbcc96fcda6df858f3b79548d2e4548fafcd9280114928dfcR1705.
> 
> Basically, after restart sometimes the cache is not yet populated, and cq might be still nil. The idea of the fix is to skip based on NoFit, before we call cq.Parent().
> 
> Ideally, I would like to extract the fix to a separate PR with dedicated test (either TAS or pure quota), so that we can cherry-pick if previous releases are affected., and I think 0.11 is affected:
> 
> [kueue/pkg/scheduler/scheduler.go](https://github.com/kubernetes-sigs/kueue/blob/ebc7ad9b840fa40ed20e070197fc08e5e5d980b1/pkg/scheduler/scheduler.go#L216)
> 
> Line 216 in [ebc7ad9](/kubernetes-sigs/kueue/commit/ebc7ad9b840fa40ed20e070197fc08e5e5d980b1)
> 
>  if cq.HasParent() { 
> . So, ideally, we can write a test which is independent of the new code changes.

I think this failure is related: https://github.com/kubernetes-sigs/kueue/pull/5287#issuecomment-2893436998

Did we fix for FairSharing too?

### 2025-05-20T10:07:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4959#issuecomment-2893770486)

> Did we fix for FairSharing too?

Fixing for FairSharing was not considered. It might have been fixed as a side effect of the PR: https://github.com/kubernetes-sigs/kueue/pull/5138, but I didn't check.

### 2025-05-20T10:15:24Z · @gabesaba commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4959#issuecomment-2893799675)

I observe that no unit tests fail (running integration tests now, but I suspect they won't either) when we remove this line https://github.com/kubernetes-sigs/kueue/blob/7da8e0a2ea64c026ed3daf28aec63d711c1d1f72/pkg/scheduler/scheduler.go#L361-L362

I think that should be the centralized place that we do this validation, rather than having some ad-hoc check later in the scheduling code

### 2025-05-20T10:19:50Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4959#issuecomment-2893812860)

One idea is that once we get entries (step 3), we split that list into "validEntries" and "invalidEntries". We only pass validEntries to the iterator

https://github.com/kubernetes-sigs/kueue/blob/7da8e0a2ea64c026ed3daf28aec63d711c1d1f72/pkg/scheduler/scheduler.go#L198-L202

and requeue invalidEntries

### 2025-05-20T10:22:07Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4959#issuecomment-2893820166)

@gabesaba I suggest you open an issue for this proposal(s). This does not refer directly to the issue we are currently discussing in. It was just discovered while working on the issue.

- 2025-05-20T10:31:38Z · @gabesaba referenced in issue [#5291](https://github.com/kubernetes-sigs/kueue/issues/5291)

### 2025-05-20T10:31:51Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4959#issuecomment-2893846021)

> [@gabesaba](https://github.com/gabesaba) I suggest you open an issue for this proposal(s). This does not refer directly to the issue we are currently discussing in. It was just discovered while working on the issue.

Ack. Created https://github.com/kubernetes-sigs/kueue/issues/5291
