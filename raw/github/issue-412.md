---
kind: issue
number: 412
title: "Add Job webhook to mark them as suspended on creation"
url: "https://github.com/kubernetes-sigs/kueue/issues/412"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-10-07T11:37:40Z
updated: 2022-11-24T19:20:06Z
closed: 2022-11-24T19:20:06Z
labels: ["kind/feature", "help wanted"]
milestone: null
assignees: ["kerthcet"]
participants: ["alculquicondor", "kerthcet"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [414]
reactions: 0
comments: 3
---

# Issue #412: Add Job webhook to mark them as suspended on creation

## Description

**What would you like to be added**:

A webhook for batch/v1.Job that marks them as suspended, respecting the configuration of [`.manageJobsWithoutQueueName`]( https://github.com/kubernetes-sigs/kueue/blob/15ec4631afb3a788c45689f4e7c4305385e51e5f/apis/config/v1alpha2/configuration_types.go#L44)

**Why is this needed**:

To prevent the job controller from creating unauthorized pods, even if temporary.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-10-07T11:37:40Z · @alculquicondor labels: added `kind/feature`

### 2022-10-07T11:37:46Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/412#issuecomment-1271479074)

/help

- 2022-10-07T11:37:47Z · @k8s-ci-robot (bot): @alculquicondor: This request has been marked as needing help from a contributor. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are t… · [link](https://github.com/kubernetes-sigs/kueue/issues/412#issuecomment-1271479093)
- 2022-10-07T11:37:48Z · @k8s-ci-robot labels: added `help wanted`

### 2022-10-09T06:59:36Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/412#issuecomment-1272472264)

/assign

- 2022-10-09T06:59:37Z · @k8s-ci-robot assigned @kerthcet
- 2022-10-09T10:35:41Z · @kerthcet referenced in PR [#414](https://github.com/kubernetes-sigs/kueue/pull/414)
- 2022-11-24T19:20:06Z · @k8s-ci-robot closed this (completed)
