---
kind: issue
number: 3589
title: "Filter manageJobsWithoutQueueNames using a namespaceSelector for all integrations"
url: "https://github.com/kubernetes-sigs/kueue/issues/3589"
state: closed
state_reason: completed
author: "dgrove-oss"
author_association: MEMBER
created: 2024-11-18T22:24:24Z
updated: 2024-12-13T09:49:57Z
closed: 2024-12-13T09:48:58Z
labels: ["kind/feature"]
milestone: null
assignees: ["dgrove-oss"]
participants: ["dgrove-oss", "mimowo", "tenzen-y", "yaroslava-serdiuk"]
mentioned: ["mwielgus", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 14
---

# Issue #3589: Filter manageJobsWithoutQueueNames using a namespaceSelector for all integrations

## Description

**What would you like to be added**:

Add a `manageJobsWithoutQueueNameNamespaceSelector` to the Kueue configuration API and use it to restrict the jobs to which `manageJobsWithoutQueueName` is applied across all integrations.

We can then deprecate `podOptions.namepaceSelector` and eventually remove it from the configuration API. 

**Why is this needed**:

As discussed in the review of #3520,  because the Deployment and StatefulSet integrations are built on top of the Pod integration, they implicitly restrict the scope of `manageJobsWithoutQueueName` by filtering it with `podOptions.namepaceSelector`.   This results in an irregular API that may be confusing to users.  

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-11-18T22:24:24Z · @dgrove-oss labels: added `kind/feature`

### 2024-11-18T22:25:19Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3589#issuecomment-2484261811)

/assign

I will work on drafting a KEP.

- 2024-11-18T22:25:21Z · @k8s-ci-robot assigned @dgrove-oss

### 2024-11-19T09:26:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3589#issuecomment-2485149076)

cc @mwielgus @tenzen-y @mwysokin

### 2024-11-19T17:20:24Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3589#issuecomment-2486309159)

IIRC, we did not introduce this mechanism in the previous discussions: https://github.com/kubernetes-sigs/kueue/issues/2119

Instead of introducing this knob, shouldn't we decouple the Stateful and Deployment integration from Pod integration?
Actually, the StatefulSet integration has dedicated controller, and I'm not sure the reason why we keep depending on the Pod integrations.

### 2024-11-19T18:18:04Z · @dgrove-oss commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3589#issuecomment-2486430446)

This was discussed before (#2119), but what changed since then is the addition of the Deployment and StatefulSet integrations.  

Deployment and StatefulSet have the same fundamental issue with `manageJobsWithoutQueueNames` as Pod (independent of how we choose to implement the integrations).   If `manageJobsWithoutQueueNames` is true and you don't restrict its scope somehow things will break because system namespaces that use Deployments or StatefulSets will unexpectedly be suspended, breaking the system's functionality.   

So, the proposal is to put together a KEP to see what it would take to have a uniform API to modulate manageJobsWithoutQueueNames.  

An alternative that we can discuss in the KEP is to instead deprecate and then remove `manageJobsWithoutQueueNames` entirely in favor of a ValidatingAdmissionPolicy.  I've implemented such a policy as part of our MLBatch project (see [admissionPolicy.yaml](https://github.com/project-codeflare/mlbatch/blob/main/setup.k8s-v1.30/admission-policy.yaml)) and it was subtler than was suggested in the discussion of #2119.  In particular, dealing with child Jobs requires teaching the VAP about ownership links and (at least for me) that was tricky and I'm not convinced it is less complex than the namespaceSelector option.  Note that my VAP only deals with one level of ownership (because that's all I needed for our restricted use case).  A general one would have to deal with crawling several links to get to the "top-level" Job that was being managed by Kueue.

### 2024-11-19T18:31:22Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3589#issuecomment-2486455637)

Regarding the Deployments and StatefulSet via pod-based integration.

The fundamental difference between Deployments, StatefulSet and JobCRDs is that there is no suspend field ( and it is unlikely to be ever added, or it will take a year at very least to get into beta).

So, using scheduling Gates for suspending seems like a good fit, and this is already provided by the pod-based integration, so we are reusing it. I'm open to alternatives, but I think they need to be presented more holistically, and in detail, because they seem vague at the moment to me at least.

- 2024-11-20T02:53:33Z · @dgrove-oss referenced in PR [#3595](https://github.com/kubernetes-sigs/kueue/pull/3595)

### 2024-11-20T02:54:30Z · @dgrove-oss commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3589#issuecomment-2487237751)

Initial draft of the KEP in #3595

### 2024-11-26T14:16:20Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3589#issuecomment-2500918794)

It seems local queue defaulting and manageJobsWithoutQueueNames deprecation solve should solve your issue, right? The admins will create default local queue and it will be used for jobs without queue name.

### 2024-11-26T14:52:06Z · @dgrove-oss commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3589#issuecomment-2501021679)

> It seems local queue defaulting and manageJobsWithoutQueueNames deprecation solve should solve your issue, right? The admins will create default local queue and it will be used for jobs without queue name.

No.   I'm revising the KEP to clarify the point.  Whether it is manageJobsWithoutQueueNames or the local queue defaulting, there still needs to be a way to scope either mechanism to a subset of the namespaces.  Without the namespace scoping for at least `Pod`, `Deployment`, `StatefulSet` and `Job` it is not practical to enable any default management at the level of the Kueue manager for jobs without queue name.

- 2024-11-26T16:04:46Z · @mimowo referenced in issue [#3599](https://github.com/kubernetes-sigs/kueue/issues/3599)
- 2024-12-05T09:18:44Z · @mimowo referenced in PR [#3712](https://github.com/kubernetes-sigs/kueue/pull/3712)

### 2024-12-05T09:21:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3589#issuecomment-2519724635)

As mentioned in https://github.com/kubernetes-sigs/kueue/pull/3712#issuecomment-2519718280 I would like to yet:
- respect the new selector in the webhooks for Deployment and StatefulSet
- add documentation for the new feature - possibly migrate the use of podOptions.namespaceSelector, but could be left for follow up

- 2024-12-05T20:50:31Z · @dgrove-oss referenced in PR [#3748](https://github.com/kubernetes-sigs/kueue/pull/3748)

### 2024-12-05T20:57:03Z · @dgrove-oss commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3589#issuecomment-2521393812)

Documented the new feature in #3748.

I'll do the migration of the documentation for `podOptions.namespaceSelector` in a separate PR to make it easier to review.

### 2024-12-06T10:39:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3589#issuecomment-2522786732)

Thanks, I think we still need to follow up with the implementation, to make the transition from `podOptions.namespaceSelector` possible:
- for deployment and statefulset webhook respect `mangedJobsNamespaceSelector` - to avoid adding the PodGroup levels and annotations to pods which would later not be considered by Kueue
- for pod_webhook respect also `mangedJobsNamespaceSelector` - effectively intersection of both pod and workload

With the changes above user can completely skip setting `podOptions.namespaceSelector` and we can deprecate it

### 2024-12-06T14:44:44Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3589#issuecomment-2523407474)

Agreed on the webhooks... I didn't quite get it done yesterday.  Hoping to get there today.

- 2024-12-06T18:23:51Z · @dgrove-oss referenced in PR [#3765](https://github.com/kubernetes-sigs/kueue/pull/3765)
- 2024-12-09T08:12:22Z · @mimowo referenced in issue [#3767](https://github.com/kubernetes-sigs/kueue/issues/3767)
- 2024-12-09T23:05:11Z · @dgrove-oss referenced in PR [#3778](https://github.com/kubernetes-sigs/kueue/pull/3778)

### 2024-12-12T22:49:16Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3589#issuecomment-2540165146)

I believe #3828 is the last thing to be done.  Once that merges we should be able to close this issue as completed.

### 2024-12-13T09:48:58Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3589#issuecomment-2541017791)

/close 
as https://github.com/kubernetes-sigs/kueue/pull/3828 and https://github.com/kubernetes-sigs/kueue/pull/3817 are merged. I'm ok to handle the podOptions deprecation as a separate issue.

- 2024-12-13T09:48:58Z · @mimowo closed this (completed)
- 2025-01-20T14:50:18Z · @mimowo referenced in PR [#3520](https://github.com/kubernetes-sigs/kueue/pull/3520)
- 2025-02-06T22:12:08Z · @dgrove-oss referenced in issue [#4168](https://github.com/kubernetes-sigs/kueue/issues/4168)
