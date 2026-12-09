---
kind: issue
number: 2207
title: "Add condition WaitingForReplacementPods for pod groups integration"
url: "https://github.com/kubernetes-sigs/kueue/issues/2207"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-05-15T20:08:37Z
updated: 2024-05-24T18:43:11Z
closed: 2024-05-24T18:43:11Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["alculquicondor", "mbobrovskyi", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2234]
reactions: 0
comments: 2
---

# Issue #2207: Add condition WaitingForReplacementPods for pod groups integration

## Description

**What would you like to be added**:

A condition `WaitingForReplacementPods` that is True when Kueue doesn't observe all the Pods declared for the group.

If Kueue was the one to delete Pods (due to preemption, waitForPodsReady, etc), then this should be included in the reason.
This can be achieved if Kueue adds the condition right before deleting Pods. 

This condition can be independent of whether the Workload is admitted or not.

**Why is this needed**:

For visibility and for pod controllers to easily detect whether they need to replace pods.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-05-15T20:08:37Z · @alculquicondor labels: added `kind/feature`

### 2024-05-15T20:08:45Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2207#issuecomment-2113370064)

/assign @trasc

- 2024-05-15T20:08:47Z · @k8s-ci-robot assigned @trasc

### 2024-05-16T07:08:41Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2207#issuecomment-2114232770)

/assign

- 2024-05-16T07:08:42Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-05-17T09:06:50Z · @trasc unassigned @trasc
- 2024-05-20T09:06:51Z · @mbobrovskyi referenced in PR [#2234](https://github.com/kubernetes-sigs/kueue/pull/2234)
- 2024-05-24T18:43:11Z · @k8s-ci-robot closed this (completed)
