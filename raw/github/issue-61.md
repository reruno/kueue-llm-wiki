---
kind: issue
number: 61
title: "Add E2E test setup and first test"
url: "https://github.com/kubernetes-sigs/kueue/issues/61"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-02-24T16:23:17Z
updated: 2022-11-22T15:32:16Z
closed: 2022-11-22T15:32:16Z
labels: ["kind/feature", "priority/important-longterm", "kind/productionization"]
milestone: null
assignees: ["kannon92", "kerthcet"]
participants: ["ahg-g", "alculquicondor", "kannon92", "kerthcet", "utkarsh-singh1"]
mentioned: ["alculquicondor", "kerthcet"]
issue_type: null
parent: null
sub_issues: []
closed_by: [421]
reactions: 0
comments: 15
---

# Issue #61: Add E2E test setup and first test

## Description

We can use a kind cluster.

The test should create basic Capacity, Queue and a batchv1/Job, and wait for it to complete.

## Timeline

### 2022-02-24T16:23:34Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/61#issuecomment-1050029354)

/kind feature
/priority important-longterm
/size M

- 2022-02-24T16:23:35Z · @k8s-ci-robot labels: added `kind/feature`, `priority/important-longterm`
- 2022-04-12T17:16:53Z · @alculquicondor referenced in issue [#63](https://github.com/kubernetes-sigs/kueue/issues/63)
- 2022-04-13T02:33:18Z · @ahg-g labels: added `kind/productionization`
- 2022-04-15T14:38:25Z · @ahg-g referenced in issue [#222](https://github.com/kubernetes-sigs/kueue/issues/222)

### 2022-05-24T10:40:33Z · @utkarsh-singh1 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/61#issuecomment-1135752612)

Hi everyone , Is there anyone working on this issue, if there is none then I would like to contribute.

### 2022-05-30T19:24:26Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/61#issuecomment-1141430755)

For a change like this, maybe first give us an overview on how you plan to solve it. Otherwise, you can take it.

### 2022-07-16T11:45:34Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/61#issuecomment-1186162853)

I'll take a look of this when I have time.
/assign

- 2022-07-16T11:45:35Z · @k8s-ci-robot assigned @kerthcet
- 2022-08-29T02:25:20Z · @kerthcet referenced in issue [#360](https://github.com/kubernetes-sigs/kueue/issues/360)

### 2022-10-11T14:33:05Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/61#issuecomment-1274793982)

Hello @kerthcet, I'm interested in helping out.  Could I take this issue if you haven't made much progress on it?  

I was going to follow a similar pattern as what is done with https://github.com/kubeflow/mpi-operator/tree/master/v2/test/integration.

### 2022-10-11T14:56:25Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/61#issuecomment-1274833481)

Thanks Kevin, I made some progress months ago, see here https://github.com/kerthcet/kueue/commit/34c78bdb68cd016335d712d4bde1b799e2ee7145, but then moved on to other things. You can work on this if you like. If not, I'll work on the features required in v0.3 firstly and then turn to this feature. 

I hope we can have e2e tests in v0.3.

### 2022-10-11T15:04:29Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/61#issuecomment-1274845327)

Yea I'll take this then.  

/assign

- 2022-10-11T15:04:31Z · @k8s-ci-robot assigned @kannon92

### 2022-10-11T15:19:36Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/61#issuecomment-1274867612)

So where do we want the e2e tests to run?  I see that we use Prow for running our CI.  Do I follow similar behavior for running the CI tests?  Or can I add a github action to run the e2e tests?

### 2022-10-11T15:47:45Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/61#issuecomment-1274912315)

Prow please.

### 2022-10-14T14:37:37Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/61#issuecomment-1279097978)

@alculquicondor Any notes on how to add these e2e tests to Prow?  I don't see anything in the repo and I'm unfamiliar with Prow.

### 2022-10-14T14:43:08Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/61#issuecomment-1279104652)

I'm not fully familiar, but here is where our presubmits are defined https://github.com/kubernetes/test-infra/blob/master/config/jobs/kubernetes-sigs/kueue/kueue-presubmits.yaml

### 2022-10-14T14:44:08Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/61#issuecomment-1279105845)

Maybe you can take the descheduler as reference https://github.com/kubernetes/test-infra/blob/654386a21f6f378024dcedea7e6b167da0b25de7/config/jobs/kubernetes-sigs/descheduler/descheduler-presubmits-master.yaml#L56

### 2022-10-14T14:51:48Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/61#issuecomment-1279114568)

Also, I notice that this project lacks examples (other than samples in config).

I was thinking that I could approach the e2e tests in two ways:

1) Define inline CQ and Workload in the e2e test and run them. 
    - I don't love this because users glancing at a project won't see these as examples
    - It is pretty easy for developers to add though. 
2) Point our e2e test to an example directory and have the e2e test suite run the examples files.  
  - We can create an examples directory and add new features as examples.

I like 2 because I find a project that has examples to be welcoming.  Having them integrated in the e2e test at least verifies that functionally they are correct.  

I'm open to either but I just wanted your thoughts.

### 2022-10-14T16:27:00Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/61#issuecomment-1279217934)

There is already a samples directory https://github.com/kubernetes-sigs/kueue/tree/main/config/samples (maybe it's worth moving it up to the root)

As long as it's easy to setup kubectl in Prow, I'm ok with option 2.

- 2022-10-19T17:56:09Z · @kannon92 referenced in PR [#421](https://github.com/kubernetes-sigs/kueue/pull/421)

### 2022-10-19T18:03:44Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/61#issuecomment-1284385759)

Hello. I have https://github.com/kubernetes-sigs/kueue/pull/421 up but I need a little guidance on it.  I am having trouble with getting the webhooks working with Kind and the controller runtime.  Unsure if this is the right path or if I should try something different.

- 2022-11-02T14:23:39Z · @kannon92 referenced in kubernetes/test-infra PR [#27868](https://github.com/kubernetes/test-infra/pull/27868)
- 2022-11-22T15:32:16Z · @k8s-ci-robot closed this (completed)
- 2023-04-18T23:20:41Z · @ahg-g referenced in kubernetes-sigs/jobset issue [#46](https://github.com/kubernetes-sigs/jobset/issues/46)
