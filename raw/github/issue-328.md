---
kind: issue
number: 328
title: "Validate Workload.spec.admission on webhook"
url: "https://github.com/kubernetes-sigs/kueue/issues/328"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-08-12T20:26:16Z
updated: 2022-08-19T19:19:53Z
closed: 2022-08-19T19:19:52Z
labels: ["kind/feature", "help wanted"]
milestone: null
assignees: ["kerthcet"]
participants: ["alculquicondor", "kerthcet"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [342]
reactions: 0
comments: 6
---

# Issue #328: Validate Workload.spec.admission on webhook

## Description

**What would you like to be added**:

The following validations should apply:

- The clusterQueue should be a valid object name.
- The list of podSetFlavors should match the podSets names.
- Each resourceName should be listed in the pod spec, although it might be too cumbersome to validate, so we could ignore it.
- Each flavorName should be a valid object name.

Also validate that, once set, the contents of the admission are immutable, except that it can be set to nil.

**Why is this needed**:

To prevent accidental misuse of this field by administrators.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [x] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-08-12T20:26:16Z · @alculquicondor labels: added `kind/feature`

### 2022-08-12T20:26:23Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/328#issuecomment-1213487289)

/help

- 2022-08-12T20:26:25Z · @k8s-ci-robot (bot): @alculquicondor: This request has been marked as needing help from a contributor. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are t… · [link](https://github.com/kubernetes-sigs/kueue/issues/328#issuecomment-1213487316)
- 2022-08-12T20:26:26Z · @k8s-ci-robot labels: added `help wanted`
- 2022-08-19T08:00:39Z · @kerthcet referenced in issue [#312](https://github.com/kubernetes-sigs/kueue/issues/312)

### 2022-08-19T08:00:49Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/328#issuecomment-1220371539)

/assign

- 2022-08-19T08:00:50Z · @k8s-ci-robot assigned @kerthcet

### 2022-08-19T10:13:46Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/328#issuecomment-1220501300)

I wonder if we should allow parts of podsets to run first when out of resources, then we can release the resources for the left podsets to run. For podgroup pods, we should have a different set of logic.

### 2022-08-19T10:15:08Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/328#issuecomment-1220502506)

And this can be configured.

- 2022-08-19T10:57:29Z · @kerthcet referenced in PR [#342](https://github.com/kubernetes-sigs/kueue/pull/342)

### 2022-08-19T13:34:36Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/328#issuecomment-1220690700)

For now, we are going with the assumption that the entire Workload is all-or-nothing.

- 2022-08-19T19:19:53Z · @k8s-ci-robot closed this (completed)
