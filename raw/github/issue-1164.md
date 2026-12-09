---
kind: issue
number: 1164
title: "[rayjob] status update not as timely as expected"
url: "https://github.com/kubernetes-sigs/kueue/issues/1164"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2023-09-26T15:50:54Z
updated: 2024-01-30T09:34:52Z
closed: 2024-01-30T09:34:51Z
labels: ["kind/feature", "lifecycle/stale"]
milestone: null
assignees: []
participants: ["alculquicondor", "kerthcet"]
mentioned: ["achernevskii"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #1164: [rayjob] status update not as timely as expected

## Description

**What would you like to be added**:

When rayjob is admitted, the status is not updated, it should be `Pending` I think.
Also, when rayjob is preempted and status transmit to `STOPPED`. Then when rayjob is `admitted` again, the status should transmit to `Pending` rather stays in `STOPPED`.

**Why is this needed**:

Better describe the job status.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-09-26T15:50:54Z · @kerthcet labels: added `kind/feature`

### 2023-09-27T13:06:50Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1164#issuecomment-1737365069)

Isn't this on the rayjob side? the implementation of suspend?

### 2023-10-10T16:44:13Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1164#issuecomment-1755831325)

@achernevskii can you take this one?
It seems to me that this would be in kuberay side, not kueue.

### 2023-10-11T07:14:02Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1164#issuecomment-1756995822)

Sorry, I just recorded here in case of forgotten, sorry for the confusion, I will dig into the reason and close this if necessary.

- 2024-01-30T03:14:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1164#issuecomment-1915998129)
- 2024-01-30T03:14:47Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-01-30T09:31:45Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1164#issuecomment-1916422621)

/close as not kueue's responsibility.

- 2024-01-30T09:34:52Z · @kerthcet closed this (completed)
