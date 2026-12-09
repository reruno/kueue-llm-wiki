---
kind: issue
number: 1176
title: "A mechanism for admin to requeue a Job after some time"
url: "https://github.com/kubernetes-sigs/kueue/issues/1176"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-10-03T12:24:01Z
updated: 2023-10-04T19:41:32Z
closed: 2023-10-04T19:41:31Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["alculquicondor"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #1176: A mechanism for admin to requeue a Job after some time

## Description

**What would you like to be added**:

A mechanism for an admin to requeue a Job (and clear the flavor assignment).

**Why is this needed**:

After a job has been assigned to a flavor, an admin should have the ability to requeue the workload.

The admin might want to requeue a job for multiple reasons like:
- the job is stuck in a flavor that cannot be provided
- the job is running, but the admin seems appropriate for it to be run in a different flavor (manual preemption).

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-10-03T12:24:01Z · @alculquicondor labels: added `kind/feature`

### 2023-10-03T12:26:03Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1176#issuecomment-1744862827)

I'm confirming the full requirements. Do not take this yet.

### 2023-10-04T19:41:26Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1176#issuecomment-1747524823)

/close

This doesn't offer much improvement over the existing mechanism of WaitForPodsReady.

- 2023-10-04T19:41:31Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1176#issuecomment-1747524947)
- 2023-10-04T19:41:31Z · @k8s-ci-robot closed this (completed)
