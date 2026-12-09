# Issue #975: ☂️ Partial preemption of workloads

**Summary**: ☂️ Partial preemption of workloads

**Sources**: https://github.com/kubernetes-sigs/kueue/issues/975

**Last updated**: 2026-12-04T17:19:20Z

---

## Metadata

- **State**: open (reopened)
- **Author**: [@ahg-g](https://github.com/ahg-g)
- **Created**: 2023-07-11T17:25:03Z
- **Updated**: 2026-12-04T17:19:20Z
- **Closed**: —
- **Labels**: `kind/feature`
- **Assignees**: [@zhengchenyu](https://github.com/zhengchenyu)
- **Comments**: 40

## Description

<!-- Please only use this template for submitting enhancement requests -->

**What would you like to be added**:
Partial preemption of workloads. Currently preemption is performed for the whole workload, for example when giving back borrowed capacity. This is too aggressive for workloads that tolerate downscaling (e.g., a Ray cluster).

We can come up with a heuristic to select which podset to downscale, could be as simple as going by their order in addition to having a flag indicating which ones can downscale and which can't (and so at the extreme just preempt the whole workload).

**Why is this needed**:
To limit disruptions caused by preemption.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc: https://github.com/kubernetes-sigs/kueue/pull/14589
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Discussion

### Comment by [@kerthcet](https://github.com/kerthcet) — 2023-07-19T02:54:50Z

/cc

### Comment by [@k8s-triage-robot](https://github.com/k8s-triage-robot) — 2024-01-24T20:07:03Z

The Kubernetes project currently lacks enough contributors to adequately respond to all issues.

This bot triages un-triaged issues according to the following rules:
- After 90d of inactivity, `lifecycle/stale` is applied
- After 30d of inactivity since `lifecycle/stale` was applied, `lifecycle/rotten` is applied
- After 30d of inactivity since `lifecycle/rotten` was applied, the issue is closed

You can:
- Mark this issue as fresh with `/remove-lifecycle stale`
- Close this issue with `/close`
- Offer to help out with [Issue Triage][1]

Please send feedback to sig-contributor-experience at [kubernetes/community](https://github.com/kubernetes/community).

/lifecycle stale

[1]: https://www.kubernetes.dev/docs/guide/issue-triage/

### Comment by [@tenzen-y](https://github.com/tenzen-y) — 2024-01-25T16:57:09Z

/remove-lifecycle stale

### Comment by [@gu-san](https://github.com/gu-san) — 2024-02-21T23:26:19Z

Thanks for the great project.  We have a very similar requirement to what @ahg-g outlines.
We are keen to learn if there have been any design discussions on this topic, and if we could help contribute to the implementation/discussion?

### Comment by [@tenzen-y](https://github.com/tenzen-y) — 2024-02-22T02:57:45Z

> Thanks for the great project. We have a very similar requirement to what @ahg-g outlines. We are keen to learn if there have been any design discussions on this topic, and if we could help contribute to the implementation/discussion?

We have yet to discuss this feature, but we're open to discussion.

### Comment by [@k8s-triage-robot](https://github.com/k8s-triage-robot) — 2024-05-22T03:38:24Z

The Kubernetes project currently lacks enough contributors to adequately respond to all issues.

This bot triages un-triaged issues according to the following rules:
- After 90d of inactivity, `lifecycle/stale` is applied
- After 30d of inactivity since `lifecycle/stale` was applied, `lifecycle/rotten` is applied
- After 30d of inactivity since `lifecycle/rotten` was applied, the issue is closed

You can:
- Mark this issue as fresh with `/remove-lifecycle stale`
- Close this issue with `/close`
- Offer to help out with [Issue Triage][1]

Please send feedback to sig-contributor-experience at [kubernetes/community](https://github.com/kubernetes/community).

/lifecycle stale

[1]: https://www.kubernetes.dev/docs/guide/issue-triage/

### Comment by [@tenzen-y](https://github.com/tenzen-y) — 2024-05-22T03:43:21Z

/remove-lifecycle stale

### Comment by [@k8s-triage-robot](https://github.com/k8s-triage-robot) — 2024-08-20T04:29:21Z

The Kubernetes project currently lacks enough contributors to adequately respond to all issues.

This bot triages un-triaged issues according to the following rules:
- After 90d of inactivity, `lifecycle/stale` is applied
- After 30d of inactivity since `lifecycle/stale` was applied, `lifecycle/rotten` is applied
- After 30d of inactivity since `lifecycle/rotten` was applied, the issue is closed

You can:
- Mark this issue as fresh with `/remove-lifecycle stale`
- Close this issue with `/close`
- Offer to help out with [Issue Triage][1]

Please send feedback to sig-contributor-experience at [kubernetes/community](https://github.com/kubernetes/community).

/lifecycle stale

[1]: https://www.kubernetes.dev/docs/guide/issue-triage/

### Comment by [@tenzen-y](https://github.com/tenzen-y) — 2024-08-20T15:33:33Z

/remove-lifecycle stale

### Comment by [@k8s-triage-robot](https://github.com/k8s-triage-robot) — 2024-11-18T16:31:54Z

The Kubernetes project currently lacks enough contributors to adequately respond to all issues.

This bot triages un-triaged issues according to the following rules:
- After 90d of inactivity, `lifecycle/stale` is applied
- After 30d of inactivity since `lifecycle/stale` was applied, `lifecycle/rotten` is applied
- After 30d of inactivity since `lifecycle/rotten` was applied, the issue is closed

You can:
- Mark this issue as fresh with `/remove-lifecycle stale`
- Close this issue with `/close`
- Offer to help out with [Issue Triage][1]

Please send feedback to sig-contributor-experience at [kubernetes/community](https://github.com/kubernetes/community).

/lifecycle stale

[1]: https://www.kubernetes.dev/docs/guide/issue-triage/

### Comment by [@tenzen-y](https://github.com/tenzen-y) — 2024-11-27T13:16:37Z

/remove-lifecycle stale

### Comment by [@mimowo](https://github.com/mimowo) — 2024-12-06T16:29:08Z

A related, but more specialized issue: https://github.com/kubernetes-sigs/kueue/issues/3762

### Comment by [@k8s-triage-robot](https://github.com/k8s-triage-robot) — 2025-03-06T17:01:56Z

The Kubernetes project currently lacks enough contributors to adequately respond to all issues.

This bot triages un-triaged issues according to the following rules:
- After 90d of inactivity, `lifecycle/stale` is applied
- After 30d of inactivity since `lifecycle/stale` was applied, `lifecycle/rotten` is applied
- After 30d of inactivity since `lifecycle/rotten` was applied, the issue is closed

You can:
- Mark this issue as fresh with `/remove-lifecycle stale`
- Close this issue with `/close`
- Offer to help out with [Issue Triage][1]

Please send feedback to sig-contributor-experience at [kubernetes/community](https://github.com/kubernetes/community).

/lifecycle stale

[1]: https://www.kubernetes.dev/docs/guide/issue-triage/

### Comment by [@tenzen-y](https://github.com/tenzen-y) — 2025-03-06T23:40:57Z

/remove-lifecycle stale

### Comment by [@k8s-triage-robot](https://github.com/k8s-triage-robot) — 2025-06-05T00:10:04Z

The Kubernetes project currently lacks enough contributors to adequately respond to all issues.

This bot triages un-triaged issues according to the following rules:
- After 90d of inactivity, `lifecycle/stale` is applied
- After 30d of inactivity since `lifecycle/stale` was applied, `lifecycle/rotten` is applied
- After 30d of inactivity since `lifecycle/rotten` was applied, the issue is closed

You can:
- Mark this issue as fresh with `/remove-lifecycle stale`
- Close this issue with `/close`
- Offer to help out with [Issue Triage][1]

Please send feedback to sig-contributor-experience at [kubernetes/community](https://github.com/kubernetes/community).

/lifecycle stale

[1]: https://www.kubernetes.dev/docs/guide/issue-triage/

### Comment by [@tenzen-y](https://github.com/tenzen-y) — 2025-06-05T11:07:21Z

/remove-lifecycle stale

### Comment by [@k8s-triage-robot](https://github.com/k8s-triage-robot) — 2025-09-03T11:54:35Z

The Kubernetes project currently lacks enough contributors to adequately respond to all issues.

This bot triages un-triaged issues according to the following rules:
- After 90d of inactivity, `lifecycle/stale` is applied
- After 30d of inactivity since `lifecycle/stale` was applied, `lifecycle/rotten` is applied
- After 30d of inactivity since `lifecycle/rotten` was applied, the issue is closed

You can:
- Mark this issue as fresh with `/remove-lifecycle stale`
- Close this issue with `/close`
- Offer to help out with [Issue Triage][1]

Please send feedback to sig-contributor-experience at [kubernetes/community](https://github.com/kubernetes/community).

/lifecycle stale

[1]: https://www.kubernetes.dev/docs/guide/issue-triage/

### Comment by [@k8s-triage-robot](https://github.com/k8s-triage-robot) — 2025-10-03T12:29:20Z

The Kubernetes project currently lacks enough active contributors to adequately respond to all issues.

This bot triages un-triaged issues according to the following rules:
- After 90d of inactivity, `lifecycle/stale` is applied
- After 30d of inactivity since `lifecycle/stale` was applied, `lifecycle/rotten` is applied
- After 30d of inactivity since `lifecycle/rotten` was applied, the issue is closed

You can:
- Mark this issue as fresh with `/remove-lifecycle rotten`
- Close this issue with `/close`
- Offer to help out with [Issue Triage][1]

Please send feedback to sig-contributor-experience at [kubernetes/community](https://github.com/kubernetes/community).

/lifecycle rotten

[1]: https://www.kubernetes.dev/docs/guide/issue-triage/

### Comment by [@tenzen-y](https://github.com/tenzen-y) — 2025-10-03T14:13:52Z

/remove-lifecycle rotten

### Comment by [@yaroslava-serdiuk](https://github.com/yaroslava-serdiuk) — 2025-12-17T13:20:45Z

/cc

### Comment by [@mukund-wayve](https://github.com/mukund-wayve) — 2026-02-05T22:11:28Z

We've been running Kueue in production. It's been working pretty well and are now enabling it for our RayJobs. Our main concern is that preemption today is all-or-nothing -- when reclaiming borrowed capacity, a running RayJob gets fully preempted even if only a fraction of its resources need to be freed. We plan to run several RayJobs concurrently on shared clusters, and downscaling a running job would be far less disruptive than killing it entirely.

There's related discussion on the WorkloadResize approach (#5897) and the ElasticJobsViaWorkloadSlices beta path (#8651). I'm new to the Kueue contributor community but happy to help with testing, prototyping, or whatever else would be useful to move this forward.

### Comment by [@k8s-triage-robot](https://github.com/k8s-triage-robot) — 2026-05-06T22:40:43Z

The Kubernetes project currently lacks enough contributors to adequately respond to all issues.

This bot triages un-triaged issues according to the following rules:
- After 90d of inactivity, `lifecycle/stale` is applied
- After 30d of inactivity since `lifecycle/stale` was applied, `lifecycle/rotten` is applied
- After 30d of inactivity since `lifecycle/rotten` was applied, the issue is closed

You can:
- Mark this issue as fresh with `/remove-lifecycle stale`
- Close this issue with `/close`
- Offer to help out with [Issue Triage][1]

Please send feedback to sig-contributor-experience at [kubernetes/community](https://github.com/kubernetes/community).

/lifecycle stale

[1]: https://www.kubernetes.dev/docs/guide/issue-triage/

### Comment by [@sohankunkerkar](https://github.com/sohankunkerkar) — 2026-06-04T22:44:43Z

/remove-lifecycle stale

### Comment by [@zhengchenyu](https://github.com/zhengchenyu) — 2026-08-18T13:34:58Z

@ahg-g @mimowo @amy @tenzen-y @sohankunkerkar   I have implemented partial preemption for our Spark-on-Kubernetes use case. And I submit a POC PR https://github.com/kubernetes-sigs/kueue/pull/14590 and a KEP PR https://github.com/kubernetes-sigs/kueue/pull/14589. Can you please review this proposal?

### Comment by [@mimowo](https://github.com/mimowo) — 2026-09-29T07:57:01Z

/retitle ☂️ Partial preemption of workloads

This is now umbrella issue for (x-referencing) :
- https://github.com/kubernetes-sigs/kueue/issues/12146
- https://github.com/kubernetes-sigs/kueue/issues/16233

### Comment by [@sohankunkerkar](https://github.com/sohankunkerkar) — 2026-11-15T18:26:02Z

/reopen

### Comment by [@kubernetes-prow[bot]](https://github.com/apps/kubernetes-prow) — 2026-11-15T18:26:08Z

@sohankunkerkar: Reopened this issue.

<details>

In response to [this](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-6899156185):

>/reopen


Instructions for interacting with me using PR comments are available [here](https://git.k8s.io/community/contributors/guide/pull-requests.md).  If you have questions or suggestions related to my behavior, please file an issue against the [kubernetes-sigs/prow](https://github.com/kubernetes-sigs/prow/issues/new?title=Prow%20issue:) repository.
</details>

### Comment by [@mimowo](https://github.com/mimowo) — 2026-11-20T13:12:12Z

/reopen
We still need to do some follow ups as mentioned in https://github.com/kubernetes-sigs/kueue/pull/14590#pullrequestreview-5993198325. They are not blocking for Alpha1, but really nice to have them:
- [ ] Algorithm fixes for Fair Sharing  (@mimowo)
- [ ] Algorithm for Classical Preemption should do bucketing per priority, cc @zhengchenyu 
- [x] Spark integration, cc @reruno 
- [x] KubeRay integration, cc @sweinberg-netflix

### Comment by [@kubernetes-prow[bot]](https://github.com/apps/kubernetes-prow) — 2026-11-20T13:12:18Z

@mimowo: Reopened this issue.

<details>

In response to [this](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-7040409182):

>/reopen
>We still need to do some follow ups as mentioned in https://github.com/kubernetes-sigs/kueue/pull/14590#pullrequestreview-5993198325. They are not blocking for Alpha1, but really nice to have them:
>- [ ] Algorithm fixes for Fair Sharing  (@mimowo)
>- [ ] Algorithm for Classical Preemption should do bucketing per priority, cc @zhengchenyu 
>- [ ] Spark integration, cc @reruno 
>- [x] KubeRay integration, cc @sweinberg-netflix 


Instructions for interacting with me using PR comments are available [here](https://git.k8s.io/community/contributors/guide/pull-requests.md).  If you have questions or suggestions related to my behavior, please file an issue against the [kubernetes-sigs/prow](https://github.com/kubernetes-sigs/prow/issues/new?title=Prow%20issue:) repository.
</details>

### Comment by [@mimowo](https://github.com/mimowo) — 2026-11-25T15:25:30Z

Inspired by previous discussions and the WIP PR: https://github.com/kubernetes-sigs/kueue/pull/19519 I started to expore approaches.

I arrived with something like this: https://github.com/kubernetes-sigs/kueue/compare/main...mimowo:kueue:partial-preemption-bucketing2

It looks reasonable, but I'm still reviewing gain / effort and risk, because this is a lot of new code, and we haven't collected prod based feedback about the current algorithm yet.

So, I'm thinking one release with plain (shrinkPass -> evictionPass) might be healthy to collect feedback and assess real importance of the bucketing / cost model. I'm open to improvements, and I can fully understand why other cost models might be better, at the same time, I think it is healthy to start simple and keep improving.

let me know your opinion folks, cc @zhengchenyu @sweinberg-netflix @sohankunkerkar @tenzen-y @reruno

### Comment by [@zhengchenyu](https://github.com/zhengchenyu) — 2026-11-27T01:49:54Z

@mimowo This is a great abstraction — it allows a single codebase to implement both bucket partial preemption and ordinary partial preemption.

I have issue: we do all this abstraction to be compatible with fair preemption. But I feel that perhaps iterBands doesn't quite fit fair preemption. I think for fair preemption, the bands should be divided based on priorities within the ClusterQueue, and the next candidate should be selected from the ClusterQueue with the lowest DRS. Therefore, the candidate ordering for fair preemption is not sorted by band.

Another issue: when we iterate through the candidates, we assume that a candidate has been completely removed in order to determine whether to select it as a victim. Should we consider selecting a candidate based on a snapshot state in which only partial of the candidate has been removed?

### Comment by [@mimowo](https://github.com/mimowo) — 2026-11-27T08:15:45Z

Yes, I intentionally simplified the FairSharing (single band) just to minimize the diff. I think it can be easily extended to cover the model your describe.

### Comment by [@zhengchenyu](https://github.com/zhengchenyu) — 2026-11-27T12:52:19Z

> Yes, I intentionally simplified the FairSharing (single band) just to minimize the diff. I think it can be easily extended to cover the model your describe.

I'm afraid fair preemption cannot work with a single band. If within a single queue we still want to first shrink+evict lower-priority jobs before shrinking+evicting higher-priority jobs, it seems that bands are still needed within each queue.

### Comment by [@mimowo](https://github.com/mimowo) — 2026-11-27T13:17:45Z

Yes, I know, that was just a simplifying assumption for the prototype.

### Comment by [@zhengchenyu](https://github.com/zhengchenyu) — 2026-12-01T11:25:25Z

> Yes, I know, that was just a simplifying assumption for the prototype.

@mimowo Got it, that makes sense for FairSharing with a single band: each ClusterQueue iterates its own priority levels internally, so from the outside `iterBands` sees only one band.

About https://github.com/kubernetes-sigs/kueue/compare/main...mimowo:kueue:partial-preemption-bucketing2: I understand that much of the new code exists to keep the same order as full eviction. Could we simplify it by iterating `strategy.candidates` directly? I think this also preserves the original order. The only difference is that partial victims come first, which is the expected behavior. It would make the code simpler.

### Comment by [@reruno](https://github.com/reruno) — 2026-12-02T14:06:17Z

Hi @zhengchenyu, are you actively working on the priority bucketing for partial preemption (the classical preemption item in the list above)? If not, I can take it. If you are, I am happy to help with reviews or a part of the work.

cc @mimowo

### Comment by [@mimowo](https://github.com/mimowo) — 2026-12-02T14:13:06Z

Folks, I think the prototype from me was just a quick feasibility check for the approach. 

I think the next step is a KEP update to propose the new algorithm, and refined prototype.

### Comment by [@zhengchenyu](https://github.com/zhengchenyu) — 2026-12-03T00:41:34Z

@reruno I submitted https://github.com/kubernetes-sigs/kueue/pull/19426, using two independent way. @mimowo made a suggestion to unify the code with iterBands in https://github.com/kubernetes-sigs/kueue/compare/main...mimowo:kueue:partial-preemption-bucketing2. What is your suggestion?

I like iterBands, cycling through shrink->eviction within each band — it makes the code look quite elegant. However, should we consider simplifying it slightly?

### Comment by [@zhengchenyu](https://github.com/zhengchenyu) — 2026-12-03T02:39:28Z

@mimowo 

I think this approach solves two problems in  https://github.com/kubernetes-sigs/kueue/compare/main...mimowo:kueue:partial-preemption-bucketing2:

* (1) It introduces the `iterBands` abstraction.
* (2) It fixes over-preemption caused by selecting too many victims. Example (queue X has nominal quota 10; a has 6 with floor 3; b has 8 with floor 4): the shrink pass shrinks a (6→3) and b (8→4), and the eviction pass then evicts a (6→0). The final plan evicts a and also shrinks b, so X's usage drops to 4, far below its nominal quota of 10. That is more preemption than needed.

I agree with (1), but (2) adds a lot of complexity. I would suggest solving it differently:

- (a) Walk the candidates as full eviction does. This never over-selects victims, but it may miss cases where partial preemption alone would be enough.
- (b) Do not revert the snapshot after the shrink pass, and walk the eviction candidates on the shrunk snapshot. We already prefer shrinking to evicting, so there is no need to keep the eviction order the same as before.

I prefer (b). What do you think?
> Note:  here is a simplified example: https://github.com/zhengchenyu/kueue/commit/11e7cfd736cdb2c7e3aa36bd7a7d9e0f15b5b7ca for (b)

Also, I understood you were working on the priority bucketing. Could I simplify on this where possible? Or we ignore (2) and first focus on the iterBands abstraction to solve the priority issue.

### Comment by [@reruno](https://github.com/reruno) — 2026-12-04T17:19:20Z

I made my own prototype to understand the problem better.

The main addition is the `bandPass` function, which is called in `searchTargets`. This new functionality is behind a new feature gate.

In classical mode, a band is a combination of `segment` + `priority`. In fair sharing, a band is a combination of `clusterQueue` + `priority`.

`bandPass` works like this:

1. A high-priority workload comes.
2. Go through each candidate in the default order (the first candidates are the first for preemption).
3. Shrink every candidate until the next candidate has a different band. If the high-priority workload still doesn't fit after each candidate is shrunk, start evicting whole candidates.
4. Repeat the Shrink -> Evict step (3) until there is free space for the high-priority workload.

The usual preemption path is not touched in my prototype.

I am still wondering if we could fuse `bandPass` and the usual preemption code into one unified code path for usual preemption and partial preemption with priority bands. I will think about it.

diff: https://github.com/kubernetes-sigs/kueue/compare/main...reruno:kueue:issue-975-partial-preemption-single-walk

I think my prototype roughly matches (a) approach that @zhengchenyu proposed here https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-7365713902

cc @mimowo @zhengchenyu @sweinberg-netflix
