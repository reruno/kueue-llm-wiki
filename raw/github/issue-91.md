---
kind: issue
number: 91
title: "Create an event and update workload status when failing to schedule a workload"
url: "https://github.com/kubernetes-sigs/kueue/issues/91"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-03-03T02:45:50Z
updated: 2022-04-01T18:06:47Z
closed: 2022-04-01T18:06:47Z
labels: ["kind/feature", "good first issue", "help wanted", "priority/important-soon"]
milestone: null
assignees: ["uroy-personal", "ArangoGutierrez"]
participants: ["ahg-g", "alculquicondor", "ArangoGutierrez", "uroy-personal"]
mentioned: ["ahg-g", "alculquicondor", "arangogutierrez", "uroy-personal"]
issue_type: null
parent: null
sub_issues: []
closed_by: [160]
reactions: 0
comments: 17
---

# Issue #91: Create an event and update workload status when failing to schedule a workload

## Description

Probably for the workloads that wasn't returned in this loop: https://github.com/kubernetes-sigs/kueue/blob/9912f26234f40a9b43f48b5f2cf3abfde15c55bf/pkg/scheduler/scheduler.go#L142

## Timeline

- 2022-03-03T02:45:50Z · @ahg-g labels: added `kind/feature`, `priority/important-soon`
- 2022-03-03T02:46:32Z · @ahg-g referenced in issue [#63](https://github.com/kubernetes-sigs/kueue/issues/63)

### 2022-03-03T14:07:44Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/91#issuecomment-1058076599)

Let's block this on #87

### 2022-03-08T21:14:36Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/91#issuecomment-1062218343)

Actually, it shouldn't conflict much.

Related: #102

### 2022-03-08T21:19:45Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/91#issuecomment-1062222763)

/help

- 2022-03-08T21:19:46Z · @k8s-ci-robot (bot): @ahg-g: This request has been marked as needing help from a contributor. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any… · [link](https://github.com/kubernetes-sigs/kueue/issues/91#issuecomment-1062222782)
- 2022-03-08T21:19:47Z · @k8s-ci-robot labels: added `help wanted`

### 2022-03-08T21:21:14Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/91#issuecomment-1062223973)

/good-first-issue

- 2022-03-08T21:21:15Z · @k8s-ci-robot (bot): @ahg-g: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any co… · [link](https://github.com/kubernetes-sigs/kueue/issues/91#issuecomment-1062223981)
- 2022-03-08T21:21:15Z · @k8s-ci-robot labels: added `good first issue`

### 2022-03-14T15:36:01Z · @uroy-personal commented · [link](https://github.com/kubernetes-sigs/kueue/issues/91#issuecomment-1066961040)

Hi @ahg-g,

I am interested on working on this issue if it is not being worked upon at the moment.  Please let me know if I can assign this issue to myself.
Thanks,
Have a nice Day..

### 2022-03-14T15:37:38Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/91#issuecomment-1066965289)

if it's not assigned and it's marked as "good first issue" it's free to take :)

### 2022-03-14T15:46:18Z · @uroy-personal commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/91#issuecomment-1066976142)

> marked

Thanks @alculquicondor..

### 2022-03-14T15:46:28Z · @uroy-personal commented · [link](https://github.com/kubernetes-sigs/kueue/issues/91#issuecomment-1066976333)

/assign

- 2022-03-14T15:46:29Z · @k8s-ci-robot assigned @uroy-personal

### 2022-03-14T17:49:35Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/91#issuecomment-1067114820)

This is great, thanks @uroy-personal , please let us know if you need help; are you planning on working on it soon?

### 2022-03-14T17:51:53Z · @uroy-personal commented · [link](https://github.com/kubernetes-sigs/kueue/issues/91#issuecomment-1067116853)

> This is great, thanks @uroy-personal , please let us know if you need help; are you planning on working on it soon?

Yes of course. I will start later today. Will keep you posted on progress and will reach out to you on slack if I get any queries. Thanks for providing me the opportunity to be part of this project.

### 2022-03-21T16:59:51Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/91#issuecomment-1074161460)

@ArangoGutierrez for this one, I guess we could simply create an event in the same place where you are updating the conditions, right?

### 2022-03-21T17:01:33Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/91#issuecomment-1074163127)

yup, the wrapper func looks like the right place

### 2022-03-21T17:01:40Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/91#issuecomment-1074163298)

/assign

- 2022-03-21T17:01:41Z · @k8s-ci-robot assigned @ArangoGutierrez
- 2022-03-24T03:47:13Z · @uroy-personal referenced in PR [#145](https://github.com/kubernetes-sigs/kueue/pull/145)

### 2022-03-28T00:59:09Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/91#issuecomment-1080070258)

@ArangoGutierrez I assume you will be working on this, correct?

### 2022-03-28T01:10:23Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/91#issuecomment-1080076579)

Yes, i started working on this late Friday, planning on opening PR tomorrow Monday.

- 2022-03-29T15:26:09Z · @ArangoGutierrez referenced in PR [#160](https://github.com/kubernetes-sigs/kueue/pull/160)
- 2022-04-01T18:06:47Z · @k8s-ci-robot closed this (completed)
