---
kind: issue
number: 155
title: "Scheduler integration tests should be independent of the job controller"
url: "https://github.com/kubernetes-sigs/kueue/issues/155"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-03-25T20:26:22Z
updated: 2022-08-05T15:49:48Z
closed: 2022-08-05T15:49:48Z
labels: ["good first issue", "help wanted", "kind/cleanup"]
milestone: null
assignees: ["thisisprasad"]
participants: ["ahg-g", "alculquicondor", "kerthcet", "thisisprasad"]
mentioned: ["alculquicondor"]
issue_type: null
parent: null
sub_issues: []
closed_by: [304]
reactions: 0
comments: 10
---

# Issue #155: Scheduler integration tests should be independent of the job controller

## Description

**What would you like to be cleaned**:

The scheduler integration should create QueuedWorkloads instead of Jobs.

**Why is this needed**:

Separation of concerns.

## Timeline

- 2022-03-25T20:26:22Z · @alculquicondor labels: added `kind/cleanup`

### 2022-03-25T20:26:31Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/155#issuecomment-1079408887)

/good-first-issue

- 2022-03-25T20:26:32Z · @k8s-ci-robot (bot): @alculquicondor: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are the… · [link](https://github.com/kubernetes-sigs/kueue/issues/155#issuecomment-1079408899)
- 2022-03-25T20:26:32Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`

### 2022-03-25T20:52:57Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/155#issuecomment-1079425918)

I still think having end-to-end tests like the ones we have are necessary to have.

### 2022-03-25T20:59:35Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/155#issuecomment-1079429847)

we could move them to be under the job controller integration tests.

### 2022-03-28T13:17:27Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/155#issuecomment-1080638903)

We could have a simple test case in the job controller.

But more advanced scenarios should just create a QueuedWorkload.

- 2022-06-26T13:33:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/155#issuecomment-1166534043)
- 2022-06-26T13:33:22Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2022-06-26T13:43:13Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/155#issuecomment-1166536450)

/remove-lifecycle stale

- 2022-06-26T13:43:14Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2022-07-09T12:55:38Z · @thisisprasad commented · [link](https://github.com/kubernetes-sigs/kueue/issues/155#issuecomment-1179538985)

@alculquicondor Here are my findings:
1. we can replace each job in the test by a workload
2. The assertions of the job should also be removed. Assertions should only be done on the basis of workload and its metrics.

Correct me if I'm wrong.
Would like to know more details on this task if there are any.

### 2022-07-09T12:56:08Z · @thisisprasad commented · [link](https://github.com/kubernetes-sigs/kueue/issues/155#issuecomment-1179539040)

I would like to work on this task
/assign

- 2022-07-09T12:56:09Z · @k8s-ci-robot assigned @thisisprasad

### 2022-07-11T13:24:27Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/155#issuecomment-1180406346)

That is correct. Feel free to start.

But remember to leave at least one test that uses a Job. If possible, do it in the job_controller test. But it's fine to be somewhere else if it doesn't make sense from a technical point of view.

- 2022-07-20T08:13:45Z · @thisisprasad referenced in PR [#304](https://github.com/kubernetes-sigs/kueue/pull/304)
- 2022-08-05T15:49:48Z · @k8s-ci-robot closed this (completed)
