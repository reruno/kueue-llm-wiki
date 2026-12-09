---
kind: issue
number: 690
title: "Set up milestone automatically for new PRs"
url: "https://github.com/kubernetes-sigs/kueue/issues/690"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-04-11T15:58:04Z
updated: 2023-05-31T16:25:48Z
closed: 2023-05-31T16:25:48Z
labels: ["kind/feature", "help wanted"]
milestone: null
assignees: []
participants: ["alculquicondor", "ArangoGutierrez"]
mentioned: ["arangogutierrez"]
issue_type: null
parent: null
sub_issues: []
closed_by: [29610]
reactions: 0
comments: 6
---

# Issue #690: Set up milestone automatically for new PRs

## Description

**What would you like to be added**:

Set the milestone v0.4 automatically for PRs in the main branch and v0.3 for the release-0.3 branch.

**Why is this needed**:

Having a milestone has two purposes:
- historical record: being able to tell when a PR was introduced.
- (potentially): block a PR from merging unless it has a milestone, to implement code-freezes later on.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-04-11T15:58:05Z · @alculquicondor labels: added `kind/feature`

### 2023-04-11T15:58:13Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/690#issuecomment-1503669859)

Rough instructions https://kubernetes.slack.com/archives/C1TU9EB9S/p1679586290890489

- 2023-04-11T18:02:52Z · @alculquicondor referenced in kubernetes/test-infra PR [#29275](https://github.com/kubernetes/test-infra/pull/29275)

### 2023-04-25T14:12:11Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/690#issuecomment-1521863292)

@ArangoGutierrez it looks like something is missing. New PRs aren't getting the tag automatically

### 2023-04-25T15:00:19Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/690#issuecomment-1521945353)

I enabled the PROW side, I guess more is needed on this. let me check what's left, I'll be back here

### 2023-05-23T19:22:00Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/690#issuecomment-1560004633)

/help

- 2023-05-23T19:22:01Z · @k8s-ci-robot (bot): @alculquicondor: This request has been marked as needing help from a contributor. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are t… · [link](https://github.com/kubernetes-sigs/kueue/issues/690#issuecomment-1560004656)
- 2023-05-23T19:22:02Z · @k8s-ci-robot labels: added `help wanted`

### 2023-05-24T12:06:12Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/690#issuecomment-1560998166)

It seems to be adding a milestone correctly for the `release-0.3` branch, but not `main`.

- 2023-05-26T14:20:47Z · @alculquicondor referenced in kubernetes/test-infra PR [#29610](https://github.com/kubernetes/test-infra/pull/29610)
- 2023-05-31T16:25:48Z · @k8s-ci-robot closed this (completed)
