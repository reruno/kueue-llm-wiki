---
kind: issue
number: 2858
title: "Document labels/annotations that Kueue use in well-known labels/annotations"
url: "https://github.com/kubernetes-sigs/kueue/issues/2858"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2024-08-19T17:07:04Z
updated: 2024-10-08T16:26:47Z
closed: 2024-10-03T08:17:21Z
labels: ["kind/documentation"]
milestone: null
assignees: []
participants: ["alculquicondor", "kannon92", "mbobrovskyi", "mimowo", "sftim", "tenzen-y"]
mentioned: ["alculquicondor", "kannon92", "mbobrovskyi", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 3
comments: 21
---

# Issue #2858: Document labels/annotations that Kueue use in well-known labels/annotations

## Description

It has came to my attention that kubernetes-sig related projects should publish their labels/annotations on the Kubernetes website.

We should document the labels/annotations that Kueue sets and publish them [here](https://kubernetes.io/docs/reference/labels-annotations-taints/).

This came up during a review of our blog post for JobSet (ref: https://github.com/kubernetes/website/issues/47373).

## Timeline

### 2024-08-19T17:13:13Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2858#issuecomment-2297049916)

/kind documentation

- 2024-08-19T17:13:16Z · @k8s-ci-robot labels: added `kind/documentation`

### 2024-08-19T17:16:04Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2858#issuecomment-2297054726)

TBH I wanted to help with this one but I can't find labels/annotations that Kueue actually uses. Is there a single location where we have this?

### 2024-09-11T16:01:45Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2858#issuecomment-2344072095)

> TBH I wanted to help with this one but I can't find labels/annotations that Kueue actually uses. Is there a single location where we have this?

Actually, we have some annotations and labels, but we did not summarize those. One things are here: https://github.com/kubernetes-sigs/kueue/blob/d4331979e09c7096f1f17426c9551476b3fe77fc/pkg/constants/constants.go

### 2024-09-11T16:20:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2858#issuecomment-2344111920)

+1 on the summary / list of those.

> Actually, we have some annotations and labels, but we did not summarize those. One things are here: https://github.com/kubernetes-sigs/kueue/blob/d4331979e09c7096f1f17426c9551476b3fe77fc/pkg/constants/constants.go

This would be a good starting point. We may also add `provreq.kueue.x-k8s.io/maxRunDurationSeconds` which proves to be useful per https://github.com/kubernetes-sigs/kueue/issues/2802.

### 2024-09-27T12:42:57Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2858#issuecomment-2379189568)

@mimowo @tenzen-y I'm trying to summarize these, and here's what I've found:

**Labels:**

https://github.com/kubernetes-sigs/kueue/blob/d4331979e09c7096f1f17426c9551476b3fe77fc/pkg/constants/constants.go#L46-L47

https://github.com/kubernetes-sigs/kueue/blob/d4331979e09c7096f1f17426c9551476b3fe77fc/apis/kueue/v1alpha1/multikueue_types.go#L27-L29

https://github.com/kubernetes-sigs/kueue/blob/d4331979e09c7096f1f17426c9551476b3fe77fc/pkg/controller/constants/constants.go#L20-L21

https://github.com/kubernetes-sigs/kueue/blob/d4331979e09c7096f1f17426c9551476b3fe77fc/pkg/controller/constants/constants.go#L28-L29

https://github.com/kubernetes-sigs/kueue/blob/d4331979e09c7096f1f17426c9551476b3fe77fc/pkg/controller/constants/constants.go#L31-L33

https://github.com/kubernetes-sigs/kueue/blob/d4331979e09c7096f1f17426c9551476b3fe77fc/pkg/controller/constants/constants.go#L35-L38

https://github.com/kubernetes-sigs/kueue/blob/d4331979e09c7096f1f17426c9551476b3fe77fc/pkg/controller/jobs/pod/pod_webhook.go#L46

**Annotations:**

https://github.com/kubernetes-sigs/kueue/blob/d4331979e09c7096f1f17426c9551476b3fe77fc/pkg/controller/jobs/pod/pod_controller.go#L68

https://github.com/kubernetes-sigs/kueue/blob/d4331979e09c7096f1f17426c9551476b3fe77fc/pkg/controller/jobs/pod/pod_webhook.go#L47-L49

https://github.com/kubernetes-sigs/kueue/blob/d4331979e09c7096f1f17426c9551476b3fe77fc/pkg/controller/jobs/job/job_controller.go#L54-L56

### 2024-09-30T11:23:57Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2858#issuecomment-2382913510)

@mbobrovskyi thanks for the summary. 

I think only a small subset of labels and annotations are well known here. Here is my thinking about them:

1. Important / well known:
- kueue.x-k8s.io/queue-name 

2. Relevant for some features:
- kueue.x-k8s.io/pod-group-total-count, kueue.x-k8s.io/pod-group-name (pod groups)
- kueue.x-k8s.io/job-min-parallelism (partial preemption, but is buggy in 0.8*)

3. Somewhat relevant for end-users for some less popular features or use-cases:
- kueue.x-k8s.io/prebuilt-workload-name (generic feature, but not used outside of MK yet)
- kueue.x-k8s.io/job-completions-equal-parallelism
- kueue.x-k8s.io/managed
- kueue.x-k8s.io/priority-class
- kueue.x-k8s.io/retriable-in-group

4. Not relevant for end users, unless for very niche use-cases (mostly debugging):
- kueue.x-k8s.io/is-group-workload
- kueue.x-k8s.io/multikueue-origin
- kueue.x-k8s.io/job-uid
- kueue.x-k8s.io/stopping
- kueue.x-k8s.io/role-hash

I think for upstream documentation starting with (1.) is enough. WDYT @tenzen-y @alculquicondor @kannon92 ?

### 2024-10-01T17:28:33Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2858#issuecomment-2386572455)

@mbobrovskyi Thanks for great summarization!

@mimowo I think that which labels should be included in the upstream docs depending on the k/k policy / criteria.
Do you know those?

Or, we may want to ask SIG Docs which labels should be included in the upstream docs based on your category.

### 2024-10-01T22:16:29Z · @sftim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2858#issuecomment-2387182610)

> It has came to my attention that kubernetes-sig related projects should publish their labels/annotations on the Kubernetes website.

This isn't quite true. Instead, you can choose an option:
- don't use `k8s.io` or `kubernetes.io` (eg, Karpenter uses `karpenter.sh` for its vendor-neutral annotations)
- register the annotations / label that are in the kubernetes.io or k8s.io domains
- a mix of the above

See https://kubernetes.io/docs/reference/labels-annotations-taints/

### 2024-10-01T22:19:02Z · @sftim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2858#issuecomment-2387185418)

You might like to register `kueue.kubernetes.io/queue-name` and support that **in addition to** `kueue.x-k8s.io/queue-name` - because `x-k8s.io` is kind of unofficial and for things less finished.

If you do, you can promote `kueue.kubernetes.io/queue-name` and tuck the legacy `kueue.x-k8s.io/queue-name` away in a footnote. Obviously it needs some care about how you roll that out, but it's feasible to do.

But that's entirely optional.

### 2024-10-01T22:22:29Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2858#issuecomment-2387189098)

We intentionally used `x-k8s.io` to match our API group. We would like to use `kubernetes.io` (or `k8s.io`) once we migrate the CRDs to the `k8s.io` domain as well.

This should probably happen when we target a `v1` API and a `v1.0` release.

### 2024-10-01T22:27:18Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2858#issuecomment-2387194468)

> We intentionally used `x-k8s.io` to match our API group. We would like to use `kubernetes.io` (or `k8s.io`) once we migrate the CRDs to the `k8s.io` domain as well.
> 
> This should probably happen when we target a `v1` API and a `v1.0` release.

Basically sgtm. The only unclear point is the meaning of the "v1" API. This just indicates graduating the API to GA in this repo, or promoting APIs to k/k. Maybe I guess that it means just GA graduation in this repo, though.

### 2024-10-01T22:28:31Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2858#issuecomment-2387195901)

Anyway, we can keep parking here without any actions now.

### 2024-10-01T22:42:43Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2858#issuecomment-2387212343)

It would be great to do both together. Although maybe it's even worth migrating to `k8s.io` as we migrate to v1beta2.

### 2024-10-01T22:55:55Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2858#issuecomment-2387225630)

> It would be great to do both together. Although maybe it's even worth migrating to `k8s.io` as we migrate to v1beta2.

That sounds a great idea. When we graduate APIs from Beta to GA, I wouldn't like to introduce new concepts including API domain.
Additionally, by supporting deprecating (x-k8s.io) and new domain (k8s.io) in the v1beta2 API, we can give users a reprieve for the domain switching.

If we can move any commonly conceptual API to k/k, it would be great. As far as I know, the gateway-api is progressing to contribute the ReferenceGrant API to k/k sig-auth.

### 2024-10-03T07:51:02Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2858#issuecomment-2390751778)

As summarized in my [comment](https://github.com/kubernetes-sigs/kueue/issues/2858#issuecomment-2382913510) there are big differences between the usage scope of labels, so I would like to have a strategy which allows us to promote only a selected subset of "well known" labels to the k/k documentation. The reason being that we have a bunch of very low-level labels which are just to control the mechanics within Kueue. So, I think documenting such labels in k/k, even if GA, will be polluting the k8s documentation as users are not supposed to interact with them directly.

I like as the idea in [comment](https://github.com/kubernetes-sigs/kueue/issues/2858#issuecomment-2387185418) to support `kueue.kubernetes.io/queue-name` along with `kueue.x-k8s.io/queue-name`. IIUC we could do this even with API v1beta2. WDYT @alculquicondor @tenzen-y ?

### 2024-10-03T08:05:33Z · @sftim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2858#issuecomment-2390779703)

I think for now we can close this issue; there is nothing to do yet (ie `/close not-planned`)

- 2024-10-03T08:16:11Z · @mimowo referenced in issue [#768](https://github.com/kubernetes-sigs/kueue/issues/768)

### 2024-10-03T08:17:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2858#issuecomment-2390801763)

/close 
For now, as there is no immediate action and we need to promote the labels (or a subset of them) first to the k8s domain. I added a point to https://github.com/kubernetes-sigs/kueue/issues/768 to revisit it then as a reminder.

- 2024-10-03T08:17:21Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2858#issuecomment-2390801933)
- 2024-10-03T08:17:21Z · @k8s-ci-robot closed this (completed)

### 2024-10-08T15:57:00Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2858#issuecomment-2400234931)

> /close For now, as there is no immediate action and we need to promote the labels (or a subset of them) first to the k8s domain. I added a point to #768 to revisit it then as a reminder.

@mimowo Could we open an issue to add those labels to our documentation page (https://kueue.sigs.k8s.io/docs/)?

### 2024-10-08T16:04:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2858#issuecomment-2400251065)

Sure, it is fair to start with Kueue docs. Feel free to open one.

- 2024-10-08T16:26:36Z · @tenzen-y referenced in issue [#3198](https://github.com/kubernetes-sigs/kueue/issues/3198)

### 2024-10-08T16:26:46Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2858#issuecomment-2400325806)

> Sure, it is fair to start with Kueue docs. Feel free to open one.

Opened: https://github.com/kubernetes-sigs/kueue/issues/3198
