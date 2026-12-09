---
kind: issue
number: 922
title: "Extend the unit-test coverage for jobframework,"
url: "https://github.com/kubernetes-sigs/kueue/issues/922"
state: closed
state_reason: completed
author: trasc
author_association: MEMBER
created: 2023-06-29T08:55:32Z
updated: 2023-07-27T15:48:11Z
closed: 2023-07-27T15:48:11Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["stuton"]
participants: ["alculquicondor", "stuton", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [979]
reactions: 0
comments: 4
---

# Issue #922: Extend the unit-test coverage for jobframework,

## Description

**What would you like to be cleaned**:
Extend the unit-test coverage for jobframework,
ref: https://github.com/kubernetes-sigs/kueue/pull/762/files#r1245444318
**Why is this needed**:

## Timeline

- 2023-06-29T08:55:32Z · @trasc labels: added `kind/cleanup`
- 2023-06-29T08:56:22Z · @trasc referenced in PR [#762](https://github.com/kubernetes-sigs/kueue/pull/762)

### 2023-06-29T11:04:36Z · @stuton commented · [link](https://github.com/kubernetes-sigs/kueue/issues/922#issuecomment-1612904842)

/assign

- 2023-06-29T11:04:37Z · @k8s-ci-robot assigned @stuton

### 2023-06-29T12:00:26Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/922#issuecomment-1613016995)

There are two alternatives:
- Create a FakeJob implementation to test the jobframework package itself.
- Test each of the job packages (job, mpijob, jobset) using a fake client and the reconciler code.

I have a preference for the second.

### 2023-06-30T13:40:51Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/922#issuecomment-1614668762)

> There are two alternatives:
> 
> * Create a FakeJob implementation to test the jobframework package itself.
> * Test each of the job packages (job, mpijob, jobset) using a fake client and the reconciler code.
> 
> I have a preference for the second.

going with the second one we will have a lot of duplicate tests.

### 2023-06-30T14:14:33Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/922#issuecomment-1614715978)

It's not really duplicate, as some jobs might behave differently and implement optional extensions.

- 2023-07-06T14:53:44Z · @alculquicondor referenced in PR [#934](https://github.com/kubernetes-sigs/kueue/pull/934)
- 2023-07-11T13:32:21Z · @alculquicondor referenced in issue [#974](https://github.com/kubernetes-sigs/kueue/issues/974)
- 2023-07-12T13:56:48Z · @achernevskii referenced in epam/kubernetes-kueue PR [#6](https://github.com/epam/kubernetes-kueue/pull/6)
- 2023-07-12T15:35:02Z · @stuton referenced in PR [#979](https://github.com/kubernetes-sigs/kueue/pull/979)
- 2023-07-27T15:48:12Z · @k8s-ci-robot closed this (completed)
