---
kind: issue
number: 3134
title: "Dedicated documentation folder for running Jobs in MultiKueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/3134"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-09-25T10:48:25Z
updated: 2024-11-15T11:05:10Z
closed: 2024-11-15T11:05:07Z
labels: ["kind/feature"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow", "tenzen-y"]
mentioned: ["alculquicondor", "mimowo", "mszadkow", "mwielgus", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 10
---

# Issue #3134: Dedicated documentation folder for running Jobs in MultiKueue

## Description

**What would you like to be added**:

A dedicated docs folder to group together sub-pages of running different Job CRDs on MultiKueue.

Sub-pages documenting Job and JobSet could be the starting point as supported in 0.8.1.

**Why is this needed**:

We already support JobSet, Job, MPIJob, Training Operator, but all the jobs have different level of support, so I think a dedicated page per CRD is justified. Running workloads on MultiKueue is complicated, so having the information in one place rather than scattered will be useful.

It would be a nice place to host the information for the content in https://github.com/kubernetes-sigs/kueue/pull/3126.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-09-25T10:48:25Z · @mimowo labels: added `kind/feature`

### 2024-09-25T10:48:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3134#issuecomment-2373738441)

/assign @mszadkow 
/cc @mwielgus @alculquicondor @tenzen-y

- 2024-09-25T10:48:44Z · @k8s-ci-robot assigned @mszadkow
- 2024-09-25T10:48:49Z · @mimowo referenced in PR [#3126](https://github.com/kubernetes-sigs/kueue/pull/3126)
- 2024-09-25T13:48:33Z · @mszadkow referenced in PR [#3135](https://github.com/kubernetes-sigs/kueue/pull/3135)

### 2024-09-25T17:23:02Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3134#issuecomment-2374716042)

That sounds good to me. Is there any recommendation for the directory structure?
I'm wondering if we can create 2 directories:

- /Tasks/Run Workloads/Single Cluster
- /Tasks/Run Workloads/Multiple Clusters

Any thoughts?

### 2024-09-26T07:00:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3134#issuecomment-2376092101)

>  Is there any recommendation for the directory structure?

I'm proposing in the PR review to just have "/Tasks/Run Workloads/Using MultiKueue" folder, and under it put: Job, JobSet, TrainingOperator/MPIJob.

> I'm wondering if we can create 2 directories:

This could work, but it will mean one more level of nesting (click) to get to the most typical places (single jobs). Also, the MultiKueue folder may not be needed in the long run if we have full support for managedBy across all CRDs (one day).

### 2024-09-26T15:27:41Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3134#issuecomment-2377291762)

> > Is there any recommendation for the directory structure?
> 
> I'm proposing in the PR review to just have "/Tasks/Run Workloads/Using MultiKueue" folder, and under it put: Job, JobSet, TrainingOperator/MPIJob.

In that case, I would propose using the "/Tasks/Run Workloads/Job Dispatching to MultiCluter" since the "MultiKueue" is no generic term. It would be helpful to look for the page for the MultiCluster support.

### 2024-09-27T13:52:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3134#issuecomment-2379338809)

"Job Dispatching to MultiCluster" is fine for me, but how about "Multi-cluster Job dispatching"?

### 2024-09-27T13:54:56Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3134#issuecomment-2379344009)

> "Job Dispatching to MultiCluster" is fine for me, but how about "Multi-cluster Job dispatching"?

SGTM I just wanted to say that using the generic term would be better.

### 2024-11-15T10:09:32Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3134#issuecomment-2478471221)

@mimowo what do you think is needed to close this issue?

### 2024-11-15T10:31:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3134#issuecomment-2478511397)

I think we are done.

### 2024-11-15T11:05:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3134#issuecomment-2478572226)

/close
We can open another issue or directly a PR if something needs more care.

- 2024-11-15T11:05:07Z · @k8s-ci-robot closed this (completed)
- 2024-11-15T11:05:08Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3134#issuecomment-2478572415)
