---
kind: issue
number: 388
title: "Add  a validation for Workload QueueName to validating webhooks"
url: "https://github.com/kubernetes-sigs/kueue/issues/388"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2022-09-10T06:56:59Z
updated: 2022-09-12T13:08:37Z
closed: 2022-09-12T13:08:37Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["alculquicondor", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 2
---

# Issue #388: Add  a validation for Workload QueueName to validating webhooks

## Description

**What would you like to be added**:
I'd like to add validating-webhooks for [Workload QueuName](https://github.com/kubernetes-sigs/kueue/blob/9beead264a17e8845beae2691422b7740c35a38a/apis/kueue/v1alpha2/workload_types.go#L35-L37).

**Why is this needed**:
IIUC, we can set the `QueueName` within the `Workload` that has not been deployed in the tenant namespace.
But I believe the `Workload` should be deployed after the `LocalQueue` has been deployed.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-09-10T06:56:59Z · @tenzen-y labels: added `kind/feature`

### 2022-09-12T13:08:31Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/388#issuecomment-1243715985)

This goes against "eventual consistency"

It is possible that a user creates a Workload and the Queue at the same time and the controller observes the Workload first.
This entire operation should succeed when the controller observes the Queue.

/close

- 2022-09-12T13:08:37Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/388#issuecomment-1243716145)
- 2022-09-12T13:08:37Z · @k8s-ci-robot closed this (completed)
