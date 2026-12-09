---
kind: issue
number: 8651
title: "Path to Beta for ElasticJobsViaWorkloadSlices - Ray Autoscaling"
url: "https://github.com/kubernetes-sigs/kueue/issues/8651"
state: closed
state_reason: completed
author: sohankunkerkar
author_association: MEMBER
created: 2026-01-17T17:13:45Z
updated: 2026-05-26T05:55:17Z
closed: 2026-05-26T05:55:17Z
labels: ["kind/feature", "priority/important-soon"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["hiboyang", "ichekrygin", "kannon92", "MaysaMacedo", "mimowo", "sohankunkerkar", "tenzen-y"]
mentioned: ["hiboyang", "ichekrygin", "kannon92", "mimowo", "ns-sundar", "sohankunkerkar", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [11242, 11547]
reactions: 6
comments: 25
---

# Issue #8651: Path to Beta for ElasticJobsViaWorkloadSlices - Ray Autoscaling

## Description

**What would you like to be added**:
A path to graduate the ElasticJobsViaWorkloadSlices feature gate to beta for Ray (RayCluster/RayJob) autoscaling support.

**Why is this needed**:
  We have customer demand for autoscaling Ray workloads managed by Kueue. The Ray-specific implementation has already landed:
  - RayCluster autoscaling: #6662 (v0.14)
  - RayJob autoscaling: #7605 / #8082 (backported to v0.14 via #8229)

 However, this functionality is gated behind ElasticJobsViaWorkloadSlices, which is alpha and disabled by default.

The current https://github.com/kubernetes-sigs/kueue/tree/main/keps/77-dynamically-sized-jobs bundles requirements that span multiple integrations (GC policies, metrics, JobSet, PyTorchJob, etc.). This creates a situation where Ray autoscaling may be ready but blocked waiting on unrelated work.

  I had an initial conversation with @mimowo about this. Some points that came up:

  - The current ElasticWorkloads implementation has minimal validation, meaning users can hit issues with unsupported combinations (e.g., TAS + Elastic) late in the process. For beta, we'd need to either support these combinations or add validation to reject them upfront.
  - One option discussed was introducing scoped feature gates for specific integrations that aren't ready (e.g., `ElasticJobsViaWorkloadSlicesForTAS`), allowing the core functionality to graduate while deferring others.
  - Strengthening validation now is preferred since it can be relaxed later, whereas the reverse is harder.

The suggestion was to revisit after 0.17 to assess progress and decide on the graduation path. Sharing this for context. I would love to hear other perspectives on how to approach this.

Looking for feedback on how we can move this forward. I'm willing to actively work on the remaining pieces once we align on an approach.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-01-17T17:13:46Z · @sohankunkerkar labels: added `kind/feature`

### 2026-01-18T01:04:31Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8651#issuecomment-3764554310)

cc @tenzen-y @kannon92

### 2026-01-18T01:39:48Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8651#issuecomment-3764597130)

cc @ichekrygin

### 2026-01-19T16:24:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8651#issuecomment-3769200417)

/priority important-soon

- 2026-01-19T16:24:29Z · @k8s-ci-robot labels: added `priority/important-soon`

### 2026-01-19T17:56:39Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8651#issuecomment-3769558533)

I'm wondering what the right way is to establish supporting ElasticJobs. (WorkloadSlice vs [WorkloadResize](https://github.com/kubernetes-sigs/kueue/issues/5897))

The WorkloadSlice is a slightly non-declarative approach (no API schema safe), and I'm worried about potential debt in the future.

I can understand that the WorkloadSlice approach could be easily shipped because basic implementations have already been completed, but I'd like to revisit if this is truly the right direction.

### 2026-01-20T16:38:38Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8651#issuecomment-3773866737)

> The WorkloadSlice is a slightly non-declarative approach (no API schema safe), and I'm worried about potential debt in the future.

Could you please elaborate a bit more on "non-declarative" part?

- 2026-02-05T22:11:29Z · @mukund-wayve referenced in issue [#975](https://github.com/kubernetes-sigs/kueue/issues/975)

### 2026-03-30T17:05:05Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8651#issuecomment-4156649203)

/assign

- 2026-03-30T17:05:09Z · @k8s-ci-robot assigned @sohankunkerkar
- 2026-04-01T10:56:48Z · @mimowo referenced in issue [#10261](https://github.com/kubernetes-sigs/kueue/issues/10261)

### 2026-04-06T15:12:17Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8651#issuecomment-4193010550)

I followed up with Sohan and I'm not sure he will get to this this month. Going to unassign for now.

/unassign

### 2026-04-06T15:14:33Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8651#issuecomment-4193021600)

@hiboyang
Would you be interested in taking this work?

### 2026-04-06T16:10:06Z · @hiboyang commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8651#issuecomment-4193386608)

I can take this work as a side project (I am working on other projects at the same time). Agree to add scoped feature gates (e.g., ElasticJobsViaWorkloadSlicesForTAS). Also we need to add more E2E testing to prevent future regression. I am working on RayService autoscaling e2e test right now, get some weird issue that there is not RayService pod, still debugging.

### 2026-04-06T16:12:37Z · @hiboyang commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8651#issuecomment-4193398450)

At the same time, there is a lot of discussion in https://github.com/kubernetes-sigs/kueue/issues/9015, are we open to other alternatives for elastic job?

### 2026-04-06T18:17:06Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8651#issuecomment-4194119139)

Thank you @hiboyang!

I'm not really sure on other alternatives. Is there a lot of issues with Elastic jobs and Ray?

### 2026-04-06T22:17:08Z · @hiboyang commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8651#issuecomment-4195312026)

There are several issues with Elastic jobs for Ray. We fixed some issue, like workload slice name conflicting. There is another open PR (https://github.com/kubernetes-sigs/kueue/pull/10272) which @sohankunkerkar is working on.

Current two workload slice design did bring a lot of discussion in https://github.com/kubernetes-sigs/kueue/issues/9015, which contains several options.

Maybe we can have have some community meeting to discuss this, or discuss it in next wg-batch meeting?

### 2026-04-06T23:27:35Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8651#issuecomment-4195555260)

Yea this sounds like a good item for a community call.

### 2026-04-09T17:03:04Z · @hiboyang commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8651#issuecomment-4216043196)

We had some discussion regarding https://github.com/kubernetes-sigs/kueue/issues/9015, feel the right solution is to solve the resource usage/quota counting inconsistency when there are two workloads triggered by autoscaling. @ichekrygin will check what it takes to bring that solution. Thanks @ichekrygin!

### 2026-04-10T20:43:41Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8651#issuecomment-4226620464)

cc @mimowo @tenzen-y @ichekrygin 

I'm having a hard time following if ElasticJobsViaWorkloadSlices for Ray should be promoted to beta or we should keep this functionality in alpha.

It seems there are concerns about the stability of this feature and we are not yet sure we want to commit to supporting this long term.

We have some customers asking for this but I'm leaning towards saying this feature is stable enough yet.

### 2026-04-13T08:37:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8651#issuecomment-4235004219)

> I'm having a hard time following if ElasticJobsViaWorkloadSlices for Ray should be promoted to beta or we should keep this functionality in alpha.

There is no specific feature gate currently for elastic Ray, so this is essentially the same as going to beta with ElasticJobsViaWorkloadSlices. The list of Beta graduation criteria is super long https://github.com/kubernetes-sigs/kueue/tree/main/keps/77-dynamically-sized-jobs#beta, so I think we should re-evaluate some of the points and move to GA rather. 

> It seems there are concerns about the stability of this feature and we are not yet sure we want to commit to supporting this long term.

A lot of the stability issues have been solved recently thanks to the effort of @hiboyang and @sohankunkerkar .
The open issues I know about:
- https://github.com/kubernetes-sigs/kueue/issues/9015, but I think solving this is not a blocker, because this is a corner case, as long as we document this issue
- https://github.com/kubernetes-sigs/kueue/issues/5897 - as much as I like this atomic model, I don't think this is a blocker. We can still develop the alternative while WorkloadSlices are in Beta, because that should be transparent to the end-users if done well.

> We have some customers asking for this but I'm leaning towards saying this feature is stable enough yet.

I think @hiboyang or @ns-sundar may share some more info about the real usage stability already.

### 2026-04-14T16:56:00Z · @hiboyang commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8651#issuecomment-4245699514)

I think ElasticJobsViaWorkloadSlices for RayJob is stable now after recent few fixes.

ElasticJobsViaWorkloadSlices for RayService still has critical issue with KubeRay 1.6.0, see https://github.com/ray-project/kuberay/issues/4686 . This is a very basic scenario (running a RayService with autoscaling), and reproducable with my this Kueue PR (https://github.com/kubernetes-sigs/kueue/pull/10252). I am also trying to see whether there is work around inside Kueue, but so far, did not find good options.

### 2026-04-14T16:57:50Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8651#issuecomment-4245709649)

> ElasticJobsViaWorkloadSlices for RayService still has critical issue with KubeRay 1.6.0, see https://github.com/ray-project/kuberay/issues/4686 . This is a very basic scenario (running a RayService with autoscaling), and reproducable with my this Kueue PR (https://github.com/kubernetes-sigs/kueue/pull/10252). I am also trying to see whether there is work around inside Kueue, but so far, did not find good options.

Do you think it would be to odd to promote this feature to beta for RayJob/RayCluster but alpha for RayService?

Seems hard to explain so should we wait for this bug to be fixed?

### 2026-04-14T17:06:03Z · @hiboyang commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8651#issuecomment-4245758499)

> > ElasticJobsViaWorkloadSlices for RayService still has critical issue with KubeRay 1.6.0, see [ray-project/kuberay#4686](https://github.com/ray-project/kuberay/issues/4686) . This is a very basic scenario (running a RayService with autoscaling), and reproducable with my this Kueue PR ([#10252](https://github.com/kubernetes-sigs/kueue/pull/10252)). I am also trying to see whether there is work around inside Kueue, but so far, did not find good options.
> 
> Do you think it would be to odd to promote this feature to beta for RayJob/RayCluster but alpha for RayService?
> 
> Seems hard to explain so should we wait for this bug to be fixed?

Yes, would suggest to wait for this bug to be fixed. This bug is blocking people to user RayService autoscaling right now. Also better to package workload slicing feature together for RayJob/RaySerivce/RayCluster to avoid fragement.

### 2026-04-30T13:25:18Z · @MaysaMacedo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8651#issuecomment-4352832973)

@kannon92 @hiboyang Given the mentioned bug related to RayService was fixed, do you know if there is anything else preventing the feature `ElasticJobsViaWorkloadSlices` from moving to beta?

### 2026-05-05T03:02:05Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8651#issuecomment-4376246933)

I went through the [beta graduation criteria](https://github.com/kubernetes-sigs/kueue/blob/main/keps/77-dynamically-sized-jobs/README.md#beta) and here is where things stand.

**Already done:**

- MultiKueue elastic race fixed ([#7068](https://github.com/kubernetes-sigs/kueue/pull/7068)). KEP criterion still unchecked, but the original race is fixed and the implementation is in place.
- Workload slice name collision fix ([#9960](https://github.com/kubernetes-sigs/kueue/pull/9960)). Backported to 0.16 and 0.15.
- Dedicated `ElasticJobUngater` controller ([#10272](https://github.com/kubernetes-sigs/kueue/pull/10272)). Backported to 0.17 and 0.16.
- RayService autoscaling E2E ([#10252](https://github.com/kubernetes-sigs/kueue/pull/10252)).
- RayCluster, RayJob, and RayService integrate with the elastic workload flow. Covered by integration tests ([raycluster](https://github.com/kubernetes-sigs/kueue/blob/main/test/integration/singlecluster/controller/jobs/raycluster/raycluster_controller_test.go)) and E2E tests ([kuberay_test.go](https://github.com/kubernetes-sigs/kueue/blob/main/test/e2e/singlecluster/kuberay_test.go)).
- Scale-up/down, slice replacement, sticky flavor, and preemption covered by [scheduler integration tests](https://github.com/kubernetes-sigs/kueue/blob/main/test/integration/singlecluster/scheduler/scheduler_test.go) and [preemption tests](https://github.com/kubernetes-sigs/kueue/blob/main/test/integration/singlecluster/scheduler/preemption_test.go).
- MultiKueue elastic propagation covered by [integration test](https://github.com/kubernetes-sigs/kueue/blob/main/test/integration/multikueue/jobs_test.go#L1681) (scale-up with slice replacement, scale-down, cross-cluster job sync, and completion).
- Workload slice lifecycle visible via `kubectl describe workload` (standard conditions + `WorkloadSliceReplacementFor` annotation).

**Needs work:**

1. Re-scope the KEP beta criteria (need alignment first, see proposal below).
2. Webhook validation: reject elastic annotation on unsupported frameworks (JobSet, PyTorchJob, MPIJob, etc.) and reject PartialAdmission + Elastic on the same job.
3. Slice-specific metrics/events and documentation with examples.

**Needs scoping discussion:**

- GC for finished workload slices: beta requirement or follow-up?
- "All Kueue-managed workloads": should move to GA. Core mechanism works for Ray + `batch/v1.Job`. Block misuse via validation instead of holding beta.
- WorkloadSlice vs WorkloadResize ([#5897](https://github.com/kubernetes-sigs/kueue/issues/5897)) and [#9015](https://github.com/kubernetes-sigs/kueue/issues/9015) (quota gap during slice replacement): neither is a beta blocker per [@mimowo's comment](https://github.com/kubernetes-sigs/kueue/issues/8651#issuecomment-4235004219). Beta commits to the user-facing behavior (elastic annotation, autoscaling works) not the internal mechanism. If WorkloadResize turns out to be better, it can replace WorkloadSlice transparently as @mimowo noted. [#9015](https://github.com/kubernetes-sigs/kueue/issues/9015) should be documented as a known limitation.

**Scoped out (separate alpha gate):**

- TAS criteria track `ElasticJobsViaWorkloadSlicesWithTAS`, stays at alpha.

**Proposal:**

Beta is realistic if we re-scope the KEP:

1. Move the "all frameworks" requirement to GA. Add webhook validation to reject elastic on unsupported frameworks.
2. Decide whether GC is required for beta or can follow shortly after.
3. Add missing validation, metrics/events, and docs.
4. Update the KEP and document [#9015](https://github.com/kubernetes-sigs/kueue/issues/9015) as a known limitation.

### 2026-05-05T14:28:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8651#issuecomment-4380241502)

**Needs work:**

> Webhook validation: reject elastic annotation on unsupported frameworks (JobSet, PyTorchJob, MPIJob, etc.) and reject PartialAdmission + Elastic on the same job.
> Slice-specific metrics/events and documentation with examples.

sgtm

**Needs scoping discussion:**

> GC for finished workload slices: beta requirement or follow-up?

I would say a follow up, but nice-to-have. It is not a pressing need, because we have a generic GC for finished workloads. Yes, we can have a more specific one, say GC if there are more than 3 slices, but I wouldn't say this is needed for Beta.

> "All Kueue-managed workloads": should move to GA. Core mechanism works for Ray + batch/v1.Job. Block misuse via validation instead of holding beta.

Yes, I'm fine for using validation when it doesn't work.

> WorkloadSlice vs WorkloadResize (#5897) and #9015 (quota gap during slice replacement): neither is a beta blocker per @mimowo's comment. Beta commits to the user-facing behavior (elastic annotation, autoscaling works) not the internal mechanism. If WorkloadResize turns out to be better, it can replace WorkloadSlice transparently as @mimowo noted. #9015 should be documented as a known limitation.

I think we could move this as a blocker for GA. However, we just make sure that there are no user-facing (Job/Ray) APIs which leak the implementation details (like slices). For example, the APi for GC might be premature at this point, because it would lose relevance once we have WorkloadResize.

**Scoped out (separate alpha gate):**

> TAS criteria track ElasticJobsViaWorkloadSlicesWithTAS, stays at alpha.

sgtm

**Beta is realistic if we re-scope the KEP:**

> Move the "all frameworks" requirement to GA. Add webhook validation to reject elastic on unsupported frameworks.

support here

> Decide whether GC is required for beta or can follow shortly after.

I would move it out for GA, I would not expose any API facing knobs for that becase the API may lose relevance when we have WorkloadResize, but I'm ok with some hardcoded GC, like remove when 3 or more slices are accumulated.

> Add missing validation, metrics/events, and docs.

sgtm. I consider validation the most relevant here. The metrics and events we may do on best effort basis, and add more once in Beta.

> Update the KEP and document https://github.com/kubernetes-sigs/kueue/issues/9015 as a known limitation.

sgtm

### 2026-05-05T16:13:31Z · @hiboyang commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8651#issuecomment-4381025605)

So far, we tested RayJob/RayService autoscaling in a light to moderate load, it is working. There may be still some race condition as mentioned in https://github.com/kubernetes-sigs/kueue/issues/9015. It would be better to add some stress test to tigger autoscaling heavily/frequently and evaluate the result.

- 2026-05-15T15:08:03Z · @sohankunkerkar referenced in PR [#11242](https://github.com/kubernetes-sigs/kueue/pull/11242)
- 2026-05-18T21:48:02Z · @sohankunkerkar referenced in PR [#11300](https://github.com/kubernetes-sigs/kueue/pull/11300)
- 2026-05-22T17:14:47Z · @k8s-ci-robot closed this (completed)

### 2026-05-22T17:23:23Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8651#issuecomment-4521129619)

/reopen

- 2026-05-22T17:23:28Z · @k8s-ci-robot reopened this
- 2026-05-22T17:23:29Z · @k8s-ci-robot (bot): @sohankunkerkar: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8651#issuecomment-4521130835)
- 2026-05-22T19:47:29Z · @sohankunkerkar referenced in PR [#11547](https://github.com/kubernetes-sigs/kueue/pull/11547)
- 2026-05-26T05:55:17Z · @k8s-ci-robot closed this (completed)
- 2026-07-21T00:03:39Z · @kevin85421 referenced in issue [#13243](https://github.com/kubernetes-sigs/kueue/issues/13243)
