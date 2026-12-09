---
kind: issue
number: 2835
title: "Add a guide for deleting ClusterQueues"
url: "https://github.com/kubernetes-sigs/kueue/issues/2835"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-08-13T18:08:49Z
updated: 2024-08-28T16:14:58Z
closed: 2024-08-28T16:14:58Z
labels: ["kind/feature", "help wanted", "kind/documentation"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["alculquicondor", "mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2921]
reactions: 1
comments: 6
---

# Issue #2835: Add a guide for deleting ClusterQueues

## Description

**What would you like to be added**:

A task page for how to delete a ClusterQueue that has running workloads.

Alternatives include using the `kubectl kueue` plugin or directly using `kubectl edit`.

**Why is this needed**:

It's not immediately obvious what `kubectl delete clusterqueue` does. It currently just looks like the command is hanging.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-08-13T18:08:50Z · @alculquicondor labels: added `kind/feature`

### 2024-08-13T18:09:05Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2835#issuecomment-2286834074)

/kind documentation
/help

- 2024-08-13T18:09:07Z · @k8s-ci-robot (bot): @alculquicondor: This request has been marked as needing help from a contributor. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are t… · [link](https://github.com/kubernetes-sigs/kueue/issues/2835#issuecomment-2286834160)
- 2024-08-13T18:09:08Z · @k8s-ci-robot labels: added `kind/documentation`, `help wanted`

### 2024-08-27T18:17:01Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2835#issuecomment-2313221790)

> Alternatives include using the kubectl kueue plugin plugin

The `kubectl kueue delete` command is essentially a pass-through to `kubectl delete`. Should we add logic to force delete `ClusterQueue`? Or is it sufficient to mention that this can be done using `kueuectl`?

### 2024-08-27T18:43:06Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2835#issuecomment-2313265512)

I'm not asking for a guide to force delete. I'm asking for an explanation of what happens when you do a delete, what we are waiting for and how to get out of the situation.

Likely, you might want to do a drain before deleting the queue.

### 2024-08-27T18:48:30Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2835#issuecomment-2313276105)

Ah, I see. Thanks for the explanation.

### 2024-08-27T19:48:01Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2835#issuecomment-2313379857)

/assign

- 2024-08-27T19:48:03Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-08-28T06:05:38Z · @mbobrovskyi referenced in PR [#2921](https://github.com/kubernetes-sigs/kueue/pull/2921)
- 2024-08-28T16:14:58Z · @k8s-ci-robot closed this (completed)
