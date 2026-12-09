---
kind: issue
number: 3258
title: "Add retry mechanism for AdmissionChecks in Kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/3258"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2024-10-17T15:46:21Z
updated: 2025-11-17T10:45:40Z
closed: 2025-11-17T10:45:40Z
labels: ["kind/feature"]
milestone: null
assignees: ["Horiodino"]
participants: ["dhenkel92", "Horiodino", "leipanhz", "mimowo", "PBundyra"]
mentioned: ["dhenkel92", "mimowo", "mwielgus", "mwysokin", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7620]
reactions: 0
comments: 16
---

# Issue #3258: Add retry mechanism for AdmissionChecks in Kueue

## Description

**What would you like to be added**:
Retry mechanism for AdmissionChecks.

**Why is this needed**:
Currently there is no retry mechanism for AdmissionChecks. There is a deprecated field `admissionCheckSpec.retryDelayMinutes` which was never supported and will be remove in API v1beta2. In the AdmissionCheck API there is the `Retry`, however the workload controller evicts the Workload without retrying it. Hence, there is a lot of improvement potential for the retry mechanism.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-10-17T15:46:21Z · @PBundyra labels: added `kind/feature`
- 2024-10-18T08:40:34Z · @PBundyra referenced in PR [#3261](https://github.com/kubernetes-sigs/kueue/pull/3261)
- 2024-10-18T08:56:11Z · @mimowo referenced in issue [#3192](https://github.com/kubernetes-sigs/kueue/issues/3192)
- 2025-01-15T16:42:09Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3258#issuecomment-2593418591)
- 2025-01-15T16:42:12Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-01-16T10:06:09Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3258#issuecomment-2595094544)

/remove-lifecycle stale

- 2025-01-16T10:06:12Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-01-23T08:37:05Z · @Horiodino commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3258#issuecomment-2609166241)

/assign @PBundyra  is this issue still opened ?

- 2025-01-23T08:37:08Z · @k8s-ci-robot assigned @Horiodino

### 2025-01-23T12:58:22Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3258#issuecomment-2609746385)

@PBundyra  can you specify in `AdmissionCheck` API  where is  `Retry` ?

### 2025-01-23T13:58:57Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3258#issuecomment-2609880359)

`Retry` is one of the [states](https://github.com/kubernetes-sigs/kueue/blob/fd2519a76bc4d51b3b464d1f27525136a69b080e/apis/kueue/v1beta1/admissioncheck_types.go#L26-L30) an AdmissionCheck could be in.

We set in some scenarios, such as ProvisioningRequest Retry (see [here](https://github.com/kubernetes-sigs/kueue/blob/fd2519a76bc4d51b3b464d1f27525136a69b080e/pkg/controller/admissionchecks/provisioning/controller.go#L552). However, currently the retry mechanism is coupled to ProvisioningRequest. It means if there are some external ACs they need to retry on their own. 

The issue will require designing the API for a generic mechanism for retrying an AC. However, I believe the issue was created as one of the alternatives to retry ProvisioningRequests (see [Support for configurable ProvisioningRequest retries](https://github.com/kubernetes-sigs/kueue/issues/1353)). In other words: the actual business need of being able to retry ProvisioningRequests had these two competing approaches. Since we started to support retries at the ProvisioningRequest-level I think the relative priority of this issue has decreased. 

While still the mechanism could be useful for other AdmissionChecks, I would like to hear first in the community how much of a need there remains, before investing time into development and reviews.

- 2025-02-10T05:54:05Z · @hy00nc referenced in issue [#3543](https://github.com/kubernetes-sigs/kueue/issues/3543)

### 2025-02-10T23:55:08Z · @leipanhz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3258#issuecomment-2649517541)

> `Retry` is one of the [states](https://github.com/kubernetes-sigs/kueue/blob/fd2519a76bc4d51b3b464d1f27525136a69b080e/apis/kueue/v1beta1/admissioncheck_types.go#L26-L30) an AdmissionCheck could be in.
> 
> We set in some scenarios, such as ProvisioningRequest Retry (see [here](https://github.com/kubernetes-sigs/kueue/blob/fd2519a76bc4d51b3b464d1f27525136a69b080e/pkg/controller/admissionchecks/provisioning/controller.go#L552). However, currently the retry mechanism is coupled to ProvisioningRequest. It means if there are some external ACs they need to retry on their own.
> 
> The issue will require designing the API for a generic mechanism for retrying an AC. However, I believe the issue was created as one of the alternatives to retry ProvisioningRequests (see [Support for configurable ProvisioningRequest retries](https://github.com/kubernetes-sigs/kueue/issues/1353)). In other words: the actual business need of being able to retry ProvisioningRequests had these two competing approaches. Since we started to support retries at the ProvisioningRequest-level I think the relative priority of this issue has decreased.
> 
> While still the mechanism could be useful for other AdmissionChecks, I would like to hear first in the community how much of a need there remains, before investing time into development and reviews.

Hi @mimowo , thanks for documenting this. Retry serves an important role for external admission check to work properly. Imho, the fact it only works with internal provision requests would limit Kueue's applicabilty.

### 2025-02-11T07:36:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3258#issuecomment-2650025807)

> the fact it only works with internal provision requests would limit Kueue's applicabilty.

Right, thanks for emphasizing the need for the feature to support external AdmissionChecks. I believe the retry delay still could be hacked as in ProvisioningRequest AdmissionCheck, but I'm aware it means duplicating and maintaining complex code. 

cc @mwielgus @mwysokin

### 2025-04-02T19:54:11Z · @dhenkel92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3258#issuecomment-2773581934)

We are currently in the process of introducing Kueue to our infrastructure. One reason why we picked it is the ability to run custom admission checks to have more control over whether a workload can/should be run in a cluster or not.

For example: We've created a check that detects if the Kubernetes control-plane of that cluster is overloaded. In this case, the workload should be delayed until the control-plane is healthy again.

Unfortunately, without retries, Kueue will constantly reconcile the workload, which does not help the control-plane recover.
Right now, we've built a workaround for the missing capability by misusing the `.status.requeueState` in our admission checks.
However, this is not maintainable, so it would be great to have a proper solution long term.

In case you have higher priorities, we would love to help.

### 2025-04-02T20:03:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3258#issuecomment-2773599127)

cc @mwielgus 

yes, I fully understand support for retries is required when you use external ACs, and this is also hacked in the ProvReq controller.

Regarding the priorities - yes it does not seem to be top priority now as we have fixed ProvReq, but we would welcome a contribution.

I think we will need some API for that, so we need KEP. One question is how to merry the retries at the AC level with the retries at the ProvReq level (or other controllers).

### 2025-04-03T21:05:03Z · @dhenkel92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3258#issuecomment-2776916829)

Sounds great. 

> I think we will need some API for that, so we need KEP. One question is how to merry the retries at the AC level with the retries at the ProvReq level (or other controllers).

We'll start a KEP and can discuss further there. Is there anything else you think we should take into consideration?

### 2025-04-04T07:46:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3258#issuecomment-2777841444)

Not at the moment, maybe @PBundyra has some suggestions.

### 2025-04-09T09:25:14Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3258#issuecomment-2788980661)

Hi @dhenkel92, thanks for the follow-up on this. You may also take a look on that slack thread https://kubernetes.slack.com/archives/C032ZE66A2X/p1729787805510569
I believe one of your colleague also tried a similar issue so maybe he could also give some piecie of advice

- 2025-04-25T20:03:58Z · @Smuger referenced in issue [#5129](https://github.com/kubernetes-sigs/kueue/issues/5129)
- 2025-07-08T10:21:45Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3258#issuecomment-3048297523)
- 2025-07-08T10:21:49Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-07-08T10:50:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3258#issuecomment-3048391436)

/remove-lifecycle stale

- 2025-07-08T10:50:48Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-07-28T14:07:46Z · @dhenkel92 referenced in PR [#6210](https://github.com/kubernetes-sigs/kueue/pull/6210)
- 2025-08-08T07:24:32Z · @mimowo referenced in issue [#6498](https://github.com/kubernetes-sigs/kueue/issues/6498)
- 2025-10-06T11:42:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3258#issuecomment-3371217132)
- 2025-10-06T11:42:25Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-10-06T11:49:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3258#issuecomment-3371244946)

/remove-lifecycle stale

- 2025-10-06T11:49:45Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-10-13T12:34:52Z · @mimowo referenced in issue [#7245](https://github.com/kubernetes-sigs/kueue/issues/7245)
- 2025-10-23T18:46:26Z · @dhenkel92 referenced in PR [#7370](https://github.com/kubernetes-sigs/kueue/pull/7370)
- 2025-11-12T17:13:10Z · @sohankunkerkar referenced in PR [#7620](https://github.com/kubernetes-sigs/kueue/pull/7620)
- 2025-11-17T10:45:40Z · @k8s-ci-robot closed this (completed)
- 2026-11-02T09:06:43Z · @henry3260 referenced in PR [#18161](https://github.com/kubernetes-sigs/kueue/pull/18161)
- 2026-11-02T10:55:40Z · @henry3260 referenced in PR [#18170](https://github.com/kubernetes-sigs/kueue/pull/18170)
