---
kind: issue
number: 1834
title: "Copy some labels from Pods/Jobs into the Workload object"
url: "https://github.com/kubernetes-sigs/kueue/issues/1834"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-03-13T19:48:23Z
updated: 2024-07-10T08:41:11Z
closed: 2024-07-10T08:41:09Z
labels: ["kind/feature"]
milestone: null
assignees: ["pajakd"]
participants: ["alculquicondor", "pajakd", "tenzen-y"]
mentioned: ["alculquicondor", "pajakd", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1959]
reactions: 1
comments: 16
---

# Issue #1834: Copy some labels from Pods/Jobs into the Workload object

## Description

**What would you like to be added**:

The ability to copy the labels from a Job or Pod (when using pod groups) into the Workload object.

This can be configurable through the configuration API, so that we don't necessarily copy every label.

**Why is this needed**:

This improves the UX for administrators, when trying to list groups of Workloads.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-03-13T19:48:23Z · @alculquicondor labels: added `kind/feature`
- 2024-04-09T09:39:17Z · @pajakd referenced in PR [#1959](https://github.com/kubernetes-sigs/kueue/pull/1959)
- 2024-04-12T15:04:51Z · @k8s-ci-robot closed this (completed)

### 2024-04-12T15:11:38Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1834#issuecomment-2051953680)

It's worth having a mention of this feature in the documentation for Workload.

### 2024-04-15T19:03:49Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1834#issuecomment-2057609974)

> It's worth having a mention of this feature in the documentation for Workload.

I think that opening this issue would be better to avoid forgetting docs.
/reopen

- 2024-04-15T19:03:53Z · @k8s-ci-robot reopened this
- 2024-04-15T19:03:54Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1834#issuecomment-2057610120)

### 2024-04-15T19:05:58Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1834#issuecomment-2057613628)

@pajakd can your write `/assign` in a comment?

### 2024-04-16T07:20:05Z · @pajakd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1834#issuecomment-2058404123)

/assign

- 2024-04-16T07:20:06Z · @k8s-ci-robot assigned @pajakd

### 2024-06-25T20:54:03Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1834#issuecomment-2189949384)

Fixed by #1959

/close

- 2024-06-25T20:54:07Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1834#issuecomment-2189949467)
- 2024-06-25T20:54:07Z · @k8s-ci-robot closed this (completed)

### 2024-06-26T07:40:40Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1834#issuecomment-2191030434)

@alculquicondor @pajakd Actually, we have never seen documentation for this feature, right?
So, could you add documentation?

/reopen

- 2024-06-26T07:40:44Z · @k8s-ci-robot reopened this
- 2024-06-26T07:40:45Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1834#issuecomment-2191030551)

### 2024-06-26T07:57:49Z · @pajakd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1834#issuecomment-2191059707)

@tenzen-y I assumed that documentation of field `LabelKeysToCopy` here: https://pkg.go.dev/sigs.k8s.io/kueue@v0.7.0/apis/config/v1beta1#Integrations is sufficient. Should I add something more?

### 2024-06-26T13:42:54Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1834#issuecomment-2191736681)

Maybe a quick mention in the Workload page.

### 2024-07-08T15:03:43Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1834#issuecomment-2214371519)

> Maybe a quick mention in the Workload page.

Yes, that is my assumption.
@pajakd Could you open a PR?

### 2024-07-09T06:59:13Z · @pajakd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1834#issuecomment-2216748359)

Sure, sorry for the delay: https://github.com/kubernetes-sigs/kueue/pull/2558

### 2024-07-10T08:41:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1834#issuecomment-2219911573)

resolved by #2558

### 2024-07-10T08:41:05Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1834#issuecomment-2219911684)

/close

- 2024-07-10T08:41:09Z · @k8s-ci-robot closed this (completed)
- 2024-07-10T08:41:10Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1834#issuecomment-2219911839)
