---
kind: issue
number: 5166
title: "revisit building power/s390x?"
url: "https://github.com/kubernetes-sigs/kueue/issues/5166"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-05-05T20:14:36Z
updated: 2025-09-28T17:59:22Z
closed: 2025-09-28T17:58:52Z
labels: []
milestone: null
assignees: []
participants: ["BenTheElder", "dgrove-oss", "dilipgb", "kannon92", "mbobrovskyi", "mimowo", "satyamg1620", "tenzen-y"]
mentioned: ["bentheelder", "dgrove-oss", "kannon92", "mbobrovskyi", "mimowo", "satyamg1620", "tardieu", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 22
---

# Issue #5166: revisit building power/s390x?

## Description

https://github.com/kubernetes/kubernetes/issues/131555

Kubernetes has been discussing supporting 390x and PowerPC over the last few months.

Is there any reason why Kueue builds these images? 

https://github.com/kubernetes-sigs/kueue/blob/3d4725b8553082570b86ad7b81120570c26ea5fa/Makefile#L29

## Timeline

### 2025-05-06T05:58:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5166#issuecomment-2853365132)

IIRC, that has no specific reason. I'm ok with removing it.
However, let me know what you think, IBM folks. > @dgrove-oss @tardieu

### 2025-05-06T06:34:23Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5166#issuecomment-2853428376)

It seems that these platforms are also being used: https://github.com/kubernetes-sigs/kueue/pull/1956.

cc: @satyamg1620

### 2025-05-06T12:56:34Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5166#issuecomment-2854475995)

I think we should follow what upstream Kubernetes does.  It looks fairly certain it will drop the builds and we should be consistent with that.

### 2025-05-06T13:09:11Z · @satyamg1620 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5166#issuecomment-2854521697)

@mbobrovskyi ,s390x and power platforms are also being used.

### 2025-05-06T13:49:14Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5166#issuecomment-2854655132)

> [@mbobrovskyi](https://github.com/mbobrovskyi) ,s390x and power platforms are also being used.

Thank you for the confirmation!

### 2025-05-07T15:07:51Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5166#issuecomment-2858976945)

@kannon92 Do you still think that we should drop the power/s390x building? IIUC, k/k will drop the support due to too much maintenance costs. However, in Kueue, we support those architectures as a soft, which means we do not perform E2E testing for those platforms. We just built the images for those.

### 2025-05-07T15:10:52Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5166#issuecomment-2858988831)

> [@kannon92](https://github.com/kannon92) Do you still think that we should drop the power/s390x building? IIUC, k/k will drop the support due to too much maintenance costs. However, in Kueue, we support those architectures as a soft, which means we do not perform E2E testing for those platforms. We just built the images for those.

It bothers me that we release these images but not test them?

### 2025-05-07T15:11:54Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5166#issuecomment-2858992041)

I think its fine to keep them but I'm unclear on what our stance on support is for this.

If any bugs are reported, do we claim to support/fix these architectures?

### 2025-05-07T15:16:46Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5166#issuecomment-2859009770)

> I think its fine to keep them but I'm unclear on what our stance on support is for this.
> 
> If any bugs are reported, do we claim to support/fix these architectures?

I think we probably face the problem after k/k stops supporting Power PC, since I guess the future k/k codes will have non incompatible codes with Power PC. If Kueue uses those codes as a library, we probably face the issue for power PC.

The key point is which levels should we support for the problems. This is actually an OSS project. So if anyone does not provide any bug fixes, those will never be fixed.

### 2025-05-08T02:45:51Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5166#issuecomment-2861421542)

I chatted with @BenTheElder about this offline. I think Kueue can consider to support power/s390x even if Kubernetes drops support.

It is really up to Kueue project to support or not.

@satyamg1620 mentions these are used so I am inclined to keep the builds. The only downside of this is that it makes our build/push pipelines a lot slower.

### 2025-05-08T04:15:15Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5166#issuecomment-2861697566)

> @satyamg1620 mentions these are used so I am inclined to keep the builds. The only downside of this is that it makes our build/push pipelines a lot slower.

Yeah, that is another drawback. I'm ok with soft supporting if @satyamg1620 uses it in their platform.
However, when we face any problems for the platform, we might remove it.

@mimowo Any thoughts?

### 2025-05-08T05:18:14Z · @BenTheElder commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5166#issuecomment-2861803790)

Your build times feel fast relative to kubernetes/kubernetes :-)

10m is roughly building a kubernetes/kubernetes release just for amd64 on an amd64 host.
10m here seems to get us all platforms even with modest machine sizes.

For local development I would suggest maybe the makefile can be reworked to conveniently build for just the host platform, you almost have that with the kind target currently. https://github.com/kubernetes-sigs/kueue/pull/5193

- 2025-05-08T18:45:47Z · @BenTheElder referenced in kubernetes/kubernetes issue [#131555](https://github.com/kubernetes/kubernetes/issues/131555)

### 2025-05-09T05:46:32Z · @dilipgb commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5166#issuecomment-2865199715)

@BenTheElder @tenzen-y @kannon92 here are some of my thoughts on building the s390x images for kueue.

1. Currently build time for multiarch using docker buildx in emulation mode is taking approximately 10 minutes on s390x and 20 minutes to complete build using docker buildx on x86. 
2. I agree with @BenTheElder suggestion of having native build for host platform and then another block for mutiarch in the Makefile. 
3. We can run multiarch in the nightly jobs and host platform build on each PR. Any issues related to secondary architecture builds like s390x, arm, ppc64le which can be fixed based on the nightly job status and will not block the PR. (Just a thought, we can discuss on potential issues you may foresee with this approach.)
4. We can use multiarch build on release branch and during the release cut by conditionally executing the workflow. Similar approach we implemented for buildpacks lifecycle project (https://github.com/buildpacks/lifecycle/blob/main/.github/workflows/test-s390x.yml)
5. Running the tests can be performed nightly for s390x and we can fix the issues without blocking any PRs. In case any specific feature implementations to s390x can be verified by manually triggering the workflow.

Our team is committed to maintain the CI and keep it green and fix any issue that arises in the build/test process. I'm happy to know your thoughts on this proposal.

### 2025-05-09T05:58:53Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5166#issuecomment-2865230730)

The proposal sounds great to me. We will have faster presubmit PR builds, and at the same time continue to release the images for the architecture in the foreseeable future, plus test on nightly. cc @tenzen-y 

Given the nature of the kueue project, which is relatively high level I don't expect any problems specific to architectures, and don't remember any from the past. Still keeping the nightly build on all architectures is a good sanity check before release. we certainly don't need building all archs on every PR presubmit

### 2025-05-12T14:19:27Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5166#issuecomment-2872770680)

> The proposal sounds great to me. We will have faster presubmit PR builds, and at the same time continue to release the images for the architecture in the foreseeable future, plus test on nightly. cc [@tenzen-y](https://github.com/tenzen-y)
> 
> Given the nature of the kueue project, which is relatively high level I don't expect any problems specific to architectures, and don't remember any from the past. Still keeping the nightly build on all architectures is a good sanity check before release. we certainly don't need building all archs on every PR presubmit

Does `nightly` mean periodic prow CI? If yes, I'm fine with the idea. The periodic CI job is a better way of failure tracking.

### 2025-05-12T14:26:05Z · @dilipgb commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5166#issuecomment-2872794340)

> Does nightly mean periodic prow CI? If yes, I'm fine with the idea. The periodic CI job is a better way of failure tracking.

Yes. A scheduled Job executed everyday on prow CI.

- 2025-05-30T05:00:15Z · @carterpewpew referenced in PR [#5414](https://github.com/kubernetes-sigs/kueue/pull/5414)
- 2025-08-10T14:51:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5166#issuecomment-3172688072)
- 2025-08-10T14:51:49Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-08-11T07:50:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5166#issuecomment-3173628863)

/remove-lifecycle stale

- 2025-08-11T07:50:53Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-08-11T08:05:18Z · @mimowo referenced in issue [#6517](https://github.com/kubernetes-sigs/kueue/issues/6517)

### 2025-08-11T08:08:15Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5166#issuecomment-3173686453)

I merged the first PR towards this, but it causes failures: https://github.com/kubernetes-sigs/kueue/issues/6517

Maybe it is better to revert and first prepare all steps, including (4.), to make sure we continue releasing the custom architecture images.

- 2025-08-11T08:11:36Z · @mimowo referenced in kubernetes/test-infra PR [#35175](https://github.com/kubernetes/test-infra/pull/35175)

### 2025-09-28T17:58:47Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5166#issuecomment-3344009335)

I think we can close this.

/close

- 2025-09-28T17:58:52Z · @k8s-ci-robot closed this (completed)
- 2025-09-28T17:58:53Z · @k8s-ci-robot (bot): @kannon92: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5166#issuecomment-3344009419)

### 2025-09-28T17:59:22Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5166#issuecomment-3344009942)

We are keeping these builds and some refactorings were made to speed this up.
