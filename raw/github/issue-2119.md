---
kind: issue
number: 2119
title: "namespace-scope configuration of manageJobsWithoutQueueName"
url: "https://github.com/kubernetes-sigs/kueue/issues/2119"
state: closed
state_reason: completed
author: "dgrove-oss"
author_association: MEMBER
created: 2024-05-03T16:32:57Z
updated: 2024-07-18T17:21:26Z
closed: 2024-07-18T17:21:23Z
labels: ["kind/feature"]
milestone: null
assignees: ["IrvingMg"]
participants: ["alculquicondor", "dgrove-oss", "IrvingMg", "mimowo", "tenzen-y", "vladikkuzn"]
mentioned: ["alculquicondor", "irvingmg"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 3
comments: 22
---

# Issue #2119: namespace-scope configuration of manageJobsWithoutQueueName

## Description

**What would you like to be added**:

Kueue supports a global configuration `manageJobsWithoutQueueName`.  We would like to be able
to set this configuration flag to be true only for specific namespaces.

**Why is this needed**:

We would like to be able to use Kueue to manage batch-oriented production clusters where we can
enforce that all workloads submitted in certain namespaces (ie, user namespaces) must be submitted
through a Kueue-managed queue.  Setting `manageJobsWithoutQueueName` to true globally is not viable
without also disabling the `batch/job` integration because when it is enabled it interferes with system 
operations that create Jobs to perform administrative tasks.

Our workaround in Kueue 0.6 is to not use manageJobsWithoutQueueName and instead use RBACs
to deny users in those namespaces the ability to directly create batchv1.Jobs (forcing them to submit 
them via AppWrappers, which can be configured separately from Kueue to act as-if manageJobsWithoutQueueName
were true just for AppWrappers).  This is not optimal, because the extra level of wrapping for a resource type
that Kueue could support natively adds friction to the user experience. 

**Completion requirements**:

It should be possible to provide a list of namespaces where `manageJobsWithoutQueueName` is true as part
of the Kueue configuration.   Ideally it would be possible to update this list dynamically without needing to 
restart the Kueue controller. 

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-05-03T16:32:57Z · @dgrove-oss labels: added `kind/feature`

### 2024-05-24T07:28:53Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2119#issuecomment-2128790476)

/assign

- 2024-05-24T07:28:55Z · @k8s-ci-robot assigned @vladikkuzn

### 2024-05-24T13:33:20Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2119#issuecomment-2129549216)

I'm on the fence on this one.

One of the original principles of Kueue was to be lean, which in this topic means not to be a policy enforcer. We provided some basic namespace selectors in the ClusterQueues, but it's preferable not to expand into more policies.

Have you tried implementing this using a native validating admission policy? https://kubernetes.io/docs/reference/access-authn-authz/validating-admission-policy/

### 2024-05-24T13:51:51Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2119#issuecomment-2129593298)

I think the high-level feedback is that in our usage of Kueue, we've come to realize that a global `manageJobsWithoutQueueNames` is not useful for us as currently implemented.  Globally enabling suspend-by-default behavior for batch/Jobs breaks too many things (especially on OpenShift).  

We can see two possible approaches to making queuing-by-default useful to us:
1. Using a namespace selector to have finer grained-control on whether manageJobsWithoutQueueNames is true/false as proposed in this issue.  
2. Adding a jobOptions to the Kueue configuration with the same functionality as the existing podOptions to enable finer-grained control over queuing of batch/Jobs.  If we had this capability, then I believe the existing global scope for manageJobsWithoutQueueName could do what we need.

If you think option 2 is a better option for Kueue's design point, I'm happy to pursue that instead.

### 2024-05-24T14:18:21Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2119#issuecomment-2129645200)

> Have you tried implementing this using a native validating admission policy? https://kubernetes.io/docs/reference/access-authn-authz/validating-admission-policy/

Thanks for the pointer.  This could be useful to us eventually, but we currently need to support Kubernetes versions back to 1.27.

### 2024-05-24T14:28:23Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2119#issuecomment-2129666890)

`ValidatingAdmissionPolicy` is alpha since v1.27 (disabled by default), and beta since v1.28 (enabled by default).
v1.27 end-of-life is a month from now https://kubernetes.io/releases/

So it doesn't feel like it's the right time to implement this functionality in Kueue.

Any chance you can enable the alpha feature in v1.27?

### 2024-05-24T14:37:55Z · @dgrove-oss commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2119#issuecomment-2129693626)

Turing on an alpha feature isn't viable for us.  But, the long term solution should be viable, so we don't have to do something in Kueue. 

I guess the key question is do you ever intend to have `manageJobsWithoutQueueNames` be true _and_ have the `batch/jobs` integration enabled in Kueue?   Because that combination is broken in subtle and hard to debug ways on clusters where system operations are performed using batch Jobs. 

Is it useful for us to open an issue about that combination in particular?

### 2024-05-24T15:13:47Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2119#issuecomment-2129791575)

I would be leaning towards option (1.), and say that being able to exclude, by namespace selector, some administrative namespaces from `manageJobsWithoutQueueName: true` via Kueue API can be handy. It is similar to what we do for pod integrations, where we exclude some of the namespaces.

### 2024-05-24T15:43:47Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2119#issuecomment-2129860733)

I agree that the functionality is useful. But (1) there is an alternative in 1.28+ and (2) it's hard to say when to stop implementing policies. What might be enough for your use case might not be enough for everyone.

I'm kind of ok with implementing this now, but I just do not want to set a precedent for future feature requests in this area.

### 2024-05-24T15:48:02Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2119#issuecomment-2129867521)

> I guess the key question is do you ever intend to have manageJobsWithoutQueueNames be true and have the batch/jobs integration enabled in Kueue? Because that combination is broken in subtle and hard to debug ways on clusters where system operations are performed using batch Jobs.

It works for some basic clusters that don't have system operations using jobs. But I'm tempted to remove this functionality altogether once we offer a v1 API.

### 2024-05-24T15:57:02Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2119#issuecomment-2129883366)

/unassign

- 2024-05-24T15:57:05Z · @k8s-ci-robot unassigned @vladikkuzn
- 2024-05-24T18:54:30Z · @dgrove-oss referenced in issue [#2277](https://github.com/kubernetes-sigs/kueue/issues/2277)

### 2024-05-24T19:03:14Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2119#issuecomment-2130185264)

I have similar use cases. The option (1) allows us to forcefully suspend all Jobs in the arbitrary namespaces (in general, only user namespaces), right?
But, the ValidatingAdmissionPolicy doesn't bring functionality to forcefully suspend Jobs; that just rejects creation.

I guess that the ValidatingAdmissionPolicy could not replace with option (1), maybe the native Kubernetes need to provide MutatingAdmissionPolicy something.

So, I think that providing option (1) is still valid.
@alculquicondor WDYT?

### 2024-05-24T19:51:42Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2119#issuecomment-2130259075)

> But, the ValidatingAdmissionPolicy doesn't bring functionality to forcefully suspend Jobs; that just rejects creation.

You could reject the creation of Jobs that should have a queue name but don't.

And then you would use `manageJobsWithoutQueueName: false`.

### 2024-05-24T20:00:36Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2119#issuecomment-2130275891)

> > But, the ValidatingAdmissionPolicy doesn't bring functionality to forcefully suspend Jobs; that just rejects creation.
> 
> You could reject the creation of Jobs that should have a queue name but don't.
> 
> And then you would use `manageJobsWithoutQueueName: false`.

Uhm, it sounds reasonable. Even if we forcefully suspend Jobs without queueName, Job has never been inserted into queue since the Job doesn't have queueName. It means that the result is the same as the approach of rejecting of creation by ValidatingAdmissionPolicy.

### 2024-05-24T20:08:58Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2119#issuecomment-2130285411)

And it's even better for the user, as it provides immediate feedback.

### 2024-05-24T20:17:10Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2119#issuecomment-2130294423)

> And it's even better for the user, as it provides immediate feedback.

I agree with you. Here, I'm curious about whether we can provide APIs to create ValidatingAdmissionPolicy something like `blockJobsWithoutQueuName`. Once the feature is enabled, the kueue-manager creates the  ValidatingAdmissionPolicy to reject Jobs without queueName.

This has the advantage of easily introducing policies from the batch admins perspective, but it would bring us (kueue upstream) to increase maintenance costs.

### 2024-05-24T20:22:50Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2119#issuecomment-2130302736)

> > And it's even better for the user, as it provides immediate feedback.
> 
> I agree with you. Here, I'm curious about whether we can provide APIs to create ValidatingAdmissionPolicy something like `blockJobsWithoutQueuName`. Once the feature is enabled, the kueue-manager creates the ValidatingAdmissionPolicy to reject Jobs without queueName.
> 
> This has the advantage of easily introducing policies from the batch admins perspective, but it would bring us (kueue upstream) to increase maintenance costs.

My gut would be that Kueue should just document this (possibly with an example) as a way to achieve a particular kind of cluster configuration.  I think it will be easier for the batch admin if the actual creation of the ValidatingAdmissionPolicy is done using "vanilla" Kubernetes concepts and operations (as opposed to needing to know how to configure Kueue to create it).

### 2024-05-24T21:06:51Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2119#issuecomment-2130358313)

> > > And it's even better for the user, as it provides immediate feedback.
> > 
> > 
> > I agree with you. Here, I'm curious about whether we can provide APIs to create ValidatingAdmissionPolicy something like `blockJobsWithoutQueuName`. Once the feature is enabled, the kueue-manager creates the ValidatingAdmissionPolicy to reject Jobs without queueName.
> > This has the advantage of easily introducing policies from the batch admins perspective, but it would bring us (kueue upstream) to increase maintenance costs.
> 
> My gut would be that Kueue should just document this (possibly with an example) as a way to achieve a particular kind of cluster configuration. I think it will be easier for the batch admin if the actual creation of the ValidatingAdmissionPolicy is done using "vanilla" Kubernetes concepts and operations (as opposed to needing to know how to configure Kueue to create it).

That makes sense, but even if we don't provide the dedicated API like `blockJobsWithoutQueueName`, I think that providing the ValidatingAdmissionPolicy and ValidatingAdmissionPolicyRoleBinding would be worth it.

Because batch admins can define Validations using upstream ValidatingAdmissionPolicyRoleBinding for the custom jobs.
Additionally, we (upstream Kueue) provide the validations for native supporting Jobs (batch/job, rayjob...) using ValidatingAdmissionPolicyRoleBinding.

### 2024-06-25T20:41:20Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2119#issuecomment-2189930137)

/assign @IrvingMg 

Could you create a new task page under https://kueue.sigs.k8s.io/docs/tasks/manage/ explaining how to restrict the creation of jobs without queue name using a ValidatingAdmissionPolicy?

- 2024-06-25T20:41:22Z · @k8s-ci-robot assigned @IrvingMg
- 2024-06-30T16:01:51Z · @IrvingMg referenced in PR [#2507](https://github.com/kubernetes-sigs/kueue/pull/2507)

### 2024-07-18T16:17:48Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2119#issuecomment-2237011932)

As we updated the documentation in https://github.com/kubernetes-sigs/kueue/pull/2507 for this case, is it okay if we close this issue?

### 2024-07-18T17:12:30Z · @dgrove-oss commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2119#issuecomment-2237105626)

Sure.  Fine to close as won't fix -- there's an alternate solution.

### 2024-07-18T17:21:19Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2119#issuecomment-2237118817)

/close

- 2024-07-18T17:21:23Z · @k8s-ci-robot closed this (completed)
- 2024-07-18T17:21:24Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2119#issuecomment-2237118930)
- 2024-08-22T17:54:55Z · @alculquicondor referenced in PR [#2813](https://github.com/kubernetes-sigs/kueue/pull/2813)
- 2024-11-13T21:38:36Z · @dgrove-oss referenced in PR [#3520](https://github.com/kubernetes-sigs/kueue/pull/3520)
- 2024-11-19T17:20:25Z · @tenzen-y referenced in issue [#3589](https://github.com/kubernetes-sigs/kueue/issues/3589)
