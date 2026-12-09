---
kind: issue
number: 405
title: "Add support for max runtime for workloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/405"
state: closed
state_reason: not_planned
author: "kannon92"
author_association: MEMBER
created: 2022-09-26T19:13:36Z
updated: 2023-01-26T21:21:20Z
closed: 2023-01-26T00:57:55Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["alculquicondor", "kannon92", "kerthcet"]
mentioned: ["kannon92"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 10
---

# Issue #405: Add support for max runtime for workloads

## Description

**What would you like to be added**:
It would be useful if ClusterQueues had a way to enforce walltime limit. 

This would enforce a walltime limit for any workload that is admitted into the ClusterQueue.   

**Why is this needed**:

In HPC schedulers, it is common to have multiple layers where users can request a job with a set walltime limit.  It is also common for admins to set up walltime limits.

A Batch user can submit a workload and should also be able to request a walltime limit for their job.  This can be useful because it allows a user to have greater control over how long their job will run for.  

An admin can design queues with various lengths for run time.  I've seen this in some HPC centers as a way to have dedicated queues for short lived jobs.  

One question I have is where should the user requested walltime limit live?   

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-09-26T19:13:36Z · @kannon92 labels: added `kind/feature`

### 2022-09-27T07:00:20Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/405#issuecomment-1259069444)

What do you need in addition to terminating the job once the deadline is hit?

Such field already exists in Job: https://kubernetes.io/docs/concepts/workloads/controllers/job/#job-termination-and-cleanup
Although we don't utilize that information in kueue.

### 2022-09-27T14:17:07Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/405#issuecomment-1259576759)

Yea I saw that as I posted this.  In the Kueue design docs, it talks about having workloads as an abstraction for Jobs/CustomJobObjects.  That link is obviously specific to Jobs but I was wondering for other custom controllers.  But maybe we can call it solved for the JobController at the moment.  And other Job implementations would need their own deadline implemented.  

And are you okay with the addition to CQ?  Even if most users puts a deadline on their job, it may be good to have default limits on Queues for those that do not.

### 2022-09-27T16:10:55Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/405#issuecomment-1259728334)

#83 discusses this topic a bit, however, as a signal for preemption, instead of a hard deadline. We can certainly discuss making it more aggressive.

As for defaults, probably LocalQueue might be enough.

I'm working on a KEP for preemption that I hope to share next week.

- 2022-10-21T21:45:59Z · @kannon92 referenced in PR [#410](https://github.com/kubernetes-sigs/kueue/pull/410)
- 2022-12-26T16:21:30Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/405#issuecomment-1365273660)
- 2022-12-26T16:21:31Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2022-12-27T00:43:24Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/405#issuecomment-1365524364)

/lifecycle rotten

- 2022-12-27T00:43:25Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2023-01-26T00:57:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/405#issuecomment-1404428953)
- 2023-01-26T00:57:55Z · @k8s-ci-robot closed this (not_planned)
- 2023-01-26T00:57:56Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/405#issuecomment-1404428984)

### 2023-01-26T13:32:31Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/405#issuecomment-1405012953)

@kannon92 please have a look at the preemption KEP https://github.com/kubernetes-sigs/kueue/tree/main/keps/83-workload-preemption #83 

Please reopen if you would like to still have some form of max runtime even with preemption.

### 2023-01-26T13:33:20Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/405#issuecomment-1405013838)

Also you could have a look at #477

### 2023-01-26T21:21:19Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/405#issuecomment-1405668357)

Yea no worries.   I created this when I was thinking a bit about interactive jobs.  But not sure if there was a strong interest from anyone on that one.  I think it'd be nice to eventually have a max walltime on a queueing solution but I think there are higher priority items that are more useful atm
