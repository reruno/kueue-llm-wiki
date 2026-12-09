---
kind: issue
number: 1437
title: "Implement cache dump via signals"
url: "https://github.com/kubernetes-sigs/kueue/issues/1437"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-12-11T21:39:11Z
updated: 2024-01-03T18:52:11Z
closed: 2024-01-03T18:52:10Z
labels: ["kind/feature"]
milestone: null
assignees: ["alculquicondor"]
participants: ["alculquicondor", "mimowo", "tenzen-y"]
mentioned: ["alculquicondor", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1541]
reactions: 0
comments: 4
---

# Issue #1437: Implement cache dump via signals

## Description

**What would you like to be added**:

A cache dump that is activated through a signal, similar to kube-scheduler:

https://github.com/kubernetes/kubernetes/blob/0c645922edcc06adff43c70c02fb56751364bbb5/pkg/scheduler/internal/cache/debugger/debugger.go#L59

**Why is this needed**:

To debug complex issues

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-12-11T21:39:11Z · @alculquicondor labels: added `kind/feature`

### 2023-12-11T21:41:45Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1437#issuecomment-1850934447)

Or we could maybe use the apiserver extension?
But I'm not too eager to use this mechanism for debugging purposes, only for things that end-users might care about visualizing.

wdyt @mimowo?

### 2023-12-12T11:04:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1437#issuecomment-1851819334)

> Or we could maybe use the apiserver extension?
> But I'm not too eager to use this mechanism for debugging purposes, only for things that end-users might care about visualizing.

Yes, I prefer signals, at least as the first iteration. If we add the endpoint we commit to secure and maintain the endpoint, so substantially more work.

### 2023-12-13T08:52:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1437#issuecomment-1853501702)

> Yes, I prefer signals, at least as the first iteration. If we add the endpoint we commit to secure and maintain the endpoint, so substantially more work.

OTOH, the endpoint might be useful when there is no direct access to the VM running Kueue, so I don't hold a strong view.

- 2023-12-28T20:01:38Z · @alculquicondor referenced in PR [#1528](https://github.com/kubernetes-sigs/kueue/pull/1528)

### 2023-12-28T22:12:23Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1437#issuecomment-1871534543)

/assign @alculquicondor

- 2023-12-28T22:12:25Z · @k8s-ci-robot assigned @alculquicondor
- 2024-01-03T16:21:09Z · @alculquicondor referenced in PR [#1541](https://github.com/kubernetes-sigs/kueue/pull/1541)
- 2024-01-03T18:52:11Z · @k8s-ci-robot closed this (completed)
