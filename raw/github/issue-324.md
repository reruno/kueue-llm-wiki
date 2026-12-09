---
kind: issue
number: 324
title: "Add label to pending_workloads metric to show the inadmissible workloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/324"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-08-11T21:13:56Z
updated: 2022-08-18T15:52:24Z
closed: 2022-08-18T15:52:24Z
labels: ["kind/feature", "help wanted", "priority/important-soon"]
milestone: null
assignees: []
participants: ["alculquicondor"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [335]
reactions: 0
comments: 2
---

# Issue #324: Add label to pending_workloads metric to show the inadmissible workloads

## Description

**What would you like to be added**:

Add a label for the workloads that are inadmissible and are not being retried.

**Why is this needed**:

It's useful to understand the health of kueue and the cluster queues.
For example, if there are inadmissible workloads, the performance of the scheduler is not affected, but it might be an indication of a misconfiguration of the queues, or an attempt from a namespace to use resources that they shouldn't.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-08-11T21:13:56Z · @alculquicondor labels: added `kind/feature`

### 2022-08-11T21:14:25Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/324#issuecomment-1212498861)

/priority important-soon

/help

- 2022-08-11T21:14:26Z · @k8s-ci-robot (bot): @alculquicondor: This request has been marked as needing help from a contributor. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are t… · [link](https://github.com/kubernetes-sigs/kueue/issues/324#issuecomment-1212498879)
- 2022-08-11T21:14:26Z · @k8s-ci-robot labels: added `priority/important-soon`, `help wanted`
- 2022-08-11T21:15:12Z · @alculquicondor referenced in issue [#222](https://github.com/kubernetes-sigs/kueue/issues/222)
- 2022-08-16T15:53:52Z · @alculquicondor referenced in PR [#335](https://github.com/kubernetes-sigs/kueue/pull/335)
- 2022-08-18T15:52:24Z · @k8s-ci-robot closed this (completed)
