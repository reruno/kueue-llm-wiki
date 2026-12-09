---
kind: issue
number: 16
title: "Make the process of `calculateRequirementsForAssignments` parallel."
url: "https://github.com/kubernetes-sigs/kueue/issues/16"
state: closed
state_reason: completed
author: denkensk
author_association: MEMBER
created: 2022-02-18T11:00:46Z
updated: 2024-06-25T21:08:10Z
closed: 2024-06-25T21:07:41Z
labels: ["kind/feature", "help wanted", "priority/backlog", "lifecycle/frozen", "kind/productionization"]
milestone: null
assignees: []
participants: ["ahg-g", "alculquicondor", "denkensk", "kannon92"]
mentioned: ["ahg-g", "alculquicondor", "denkensk", "gabesaba", "kannon92"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 17
---

# Issue #16: Make the process of `calculateRequirementsForAssignments` parallel.

## Description

This can be done in parallel

https://github.com/kubernetes-sigs/kueue/blob/f3b25fd960ec04eaa973cc318965e0d50d36b3f8/pkg/scheduler/scheduler.go#L74-L76

We should check what else can be parallelized and set the number of threads via configuration.

/kind feature

## Timeline

- 2022-02-18T11:00:47Z · @k8s-ci-robot labels: added `kind/feature`

### 2022-02-18T11:01:06Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/16#issuecomment-1044341185)

/cc @ahg-g @alculquicondor 
/assign @denkensk

- 2022-02-18T11:01:06Z · @k8s-ci-robot assigned @denkensk
- 2022-02-18T13:52:50Z · @ahg-g labels: added `priority/backlog`
- 2022-04-13T13:43:52Z · @ahg-g labels: added `kind/productionization`
- 2022-07-12T14:23:11Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/16#issuecomment-1181824662)
- 2022-07-12T14:23:13Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2022-07-12T14:30:54Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/16#issuecomment-1181834284)

/lifecycle frozen

- 2022-07-12T14:30:57Z · @k8s-ci-robot labels: added `lifecycle/frozen`; removed `lifecycle/stale`

### 2022-08-11T21:07:07Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/16#issuecomment-1212492999)

This should be simple enough

/help

- 2022-08-11T21:07:08Z · @k8s-ci-robot (bot): @alculquicondor: This request has been marked as needing help from a contributor. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are t… · [link](https://github.com/kubernetes-sigs/kueue/issues/16#issuecomment-1212493009)
- 2022-08-11T21:07:09Z · @k8s-ci-robot labels: added `help wanted`

### 2022-09-01T20:21:50Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/16#issuecomment-1234740936)

Hello!  I'm interested in pulling this issue.  

I think the code changed a bit since this was posted.  

Is https://github.com/kubernetes-sigs/kueue/blob/6eeb73b1c6b9338f101ab095a39b1434a2f926ba/pkg/scheduler/scheduler.go#L185 this the code that we want to run in parallel now?

### 2022-09-01T20:38:13Z · @ahg-g commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/16#issuecomment-1234755108)

Thanks Kevin and welcome to Kueue :)

Until we create scalability tests to understand where the bottlenecks are, this issue may not be a priority.

But another issue that needs some attention is https://github.com/kubernetes-sigs/kueue/issues/259; would you be interested in that one?

### 2022-09-01T20:47:14Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/16#issuecomment-1234763634)

Yea, that sounds great!  And thank you!  

I've been attending the calls for the working group so I'm interested in helping out where I can.

### 2022-09-01T20:50:44Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/16#issuecomment-1234766261)

Sounds good, feel free to assign it to yourself, for some reason I can't.

### 2023-01-11T14:21:15Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/16#issuecomment-1378826693)

@kannon92 any progress on this?

### 2023-01-11T14:24:58Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/16#issuecomment-1378831547)

I have made 0 progress on this.

### 2023-01-11T14:52:25Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/16#issuecomment-1378872998)

Should we leave it open for other contributors or can you still handle it?

### 2023-01-11T14:58:06Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/16#issuecomment-1378885672)

Yea, anyone who is interested should feel free to take it.

### 2023-01-11T15:24:40Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/16#issuecomment-1378941171)

/help

### 2023-01-11T15:26:50Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/16#issuecomment-1378945914)

/unassign @denkensk

- 2023-01-11T15:26:51Z · @k8s-ci-robot unassigned @denkensk

### 2024-06-25T21:07:37Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/16#issuecomment-2189972026)

/close

So far the biggest bottlenecks in Kueue have been the API calls, which @gabesaba optimized.

I don't think we need to introduce parallel computations yet.

EDIT: using locks could even cause performance regressions.

- 2024-06-25T21:07:41Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/16#issuecomment-2189972131)
- 2024-06-25T21:07:41Z · @k8s-ci-robot closed this (completed)
