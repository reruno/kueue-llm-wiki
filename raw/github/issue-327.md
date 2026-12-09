---
kind: issue
number: 327
title: "Make kueue image multiarch"
url: "https://github.com/kubernetes-sigs/kueue/issues/327"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-08-12T16:06:30Z
updated: 2022-09-07T14:38:41Z
closed: 2022-09-07T14:38:41Z
labels: ["kind/feature", "help wanted", "priority/backlog"]
milestone: null
assignees: ["tenzen-y"]
participants: ["alculquicondor", "tenzen-y"]
mentioned: ["alculquicondor"]
issue_type: null
parent: null
sub_issues: []
closed_by: [375]
reactions: 0
comments: 7
---

# Issue #327: Make kueue image multiarch

## Description

**What would you like to be added**:

Make kueue image multiarch for x86 and arm

**Why is this needed**:

To be able to run in any environment.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-08-12T16:06:30Z · @alculquicondor labels: added `kind/feature`

### 2022-08-12T16:06:40Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/327#issuecomment-1213277211)

/priority backlog
/help

- 2022-08-12T16:06:41Z · @k8s-ci-robot (bot): @alculquicondor: This request has been marked as needing help from a contributor. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are t… · [link](https://github.com/kubernetes-sigs/kueue/issues/327#issuecomment-1213277248)
- 2022-08-12T16:06:41Z · @k8s-ci-robot labels: added `priority/backlog`, `help wanted`

### 2022-09-06T18:15:15Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/327#issuecomment-1238496195)

@alculquicondor Hi.
I'm interested in this. Does this mean [multi-platform image](https://docs.docker.com/build/buildx/multiplatform-images/)?

### 2022-09-06T18:32:05Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/327#issuecomment-1238512201)

Yes :)

You need to find a way to do that from the Makefile and Dockerfile

### 2022-09-06T19:02:47Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/327#issuecomment-1238539835)

@alculquicondor Thanks for clarifying. Can I take this?

### 2022-09-06T19:06:16Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/327#issuecomment-1238542896)

Yes, just write `/assign` in a comment.

### 2022-09-06T19:07:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/327#issuecomment-1238545780)

/assign

- 2022-09-06T19:07:07Z · @k8s-ci-robot assigned @tenzen-y
- 2022-09-06T21:44:08Z · @tenzen-y referenced in PR [#375](https://github.com/kubernetes-sigs/kueue/pull/375)
- 2022-09-07T14:38:41Z · @k8s-ci-robot closed this (completed)
