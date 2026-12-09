---
kind: issue
number: 6179
title: "MK Dispatcher: Extract Incremental mode to a separate controller"
url: "https://github.com/kubernetes-sigs/kueue/issues/6179"
state: closed
state_reason: completed
author: mszadkow
author_association: MEMBER
created: 2025-07-25T08:00:08Z
updated: 2025-09-12T10:22:05Z
closed: 2025-09-12T02:36:09Z
labels: ["kind/feature"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [6601]
reactions: 0
comments: 9
---

# Issue #6179: MK Dispatcher: Extract Incremental mode to a separate controller

## Description

**What would you like to be added**:
Based on the [comment](https://github.com/kubernetes-sigs/kueue/pull/5782#discussion_r2201609035)
We would like to continue  to work on the MK Dispatcher and move Incremental mode implementation into separate controller.

**Why is this needed**:
The reference implementation would be proving that:
A. an external dispatcher can be written,
B. serving an example of how to write one
**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-07-25T08:00:09Z · @mszadkow labels: added `kind/feature`
- 2025-07-25T08:00:33Z · @mszadkow referenced in PR [#5782](https://github.com/kubernetes-sigs/kueue/pull/5782)

### 2025-07-29T12:13:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6179#issuecomment-3132202333)

Let me break it down into two separate issues:
- Move the incremental to a separate controller, but inside Kueue
- Create a separate blueprint project outside of Kueue binary implementing the dispatcher. For example adding clusters one-by-one

Let me retitle then
/retitle MK Dispatcher: Extract Incremental mode to a separate controller

- 2025-07-29T12:13:14Z · @k8s-ci-robot changed the title from "MK Dispatcher: Provide reference implementation of Incremental mode"

### 2025-07-29T12:16:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6179#issuecomment-3132214988)

Split out the second point as: https://github.com/kubernetes-sigs/kueue/issues/6238

### 2025-08-01T13:48:37Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6179#issuecomment-3144658585)

/assign

- 2025-08-01T13:48:39Z · @k8s-ci-robot assigned @mszadkow
- 2025-08-18T10:07:09Z · @mszadkow referenced in PR [#6601](https://github.com/kubernetes-sigs/kueue/pull/6601)
- 2025-09-01T09:24:07Z · @mszadkow referenced in PR [#6700](https://github.com/kubernetes-sigs/kueue/pull/6700)

### 2025-09-01T17:54:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6179#issuecomment-3243020532)

Can we move the AllAtOnce dispatcher to a separate controller as well?

### 2025-09-02T05:57:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6179#issuecomment-3243879510)

> Can we move the AllAtOnce dispatcher to a separate controller as well?

I don't see a blocker, might be a good idea to decompose the code more.

- 2025-09-12T02:36:09Z · @k8s-ci-robot closed this (completed)

### 2025-09-12T02:45:25Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6179#issuecomment-3283450927)

> > Can we move the AllAtOnce dispatcher to a separate controller as well?
> 
> I don't see a blocker, might be a good idea to decompose the code more.

I would still like to decouple the AllAtOnce dispatcher from AC MultiKueue Workload controller to a dedicated reconciler within the kueue-controller-manager the same as incremental dispatcher.

### 2025-09-12T06:11:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6179#issuecomment-3283849862)

sgtm, would you like to open a follow up issue?

- 2025-09-12T09:42:03Z · @mimowo referenced in issue [#6803](https://github.com/kubernetes-sigs/kueue/issues/6803)

### 2025-09-12T09:42:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6179#issuecomment-3284555800)

Actually, I just opened: https://github.com/kubernetes-sigs/kueue/issues/6803

### 2025-09-12T10:22:04Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6179#issuecomment-3284707582)

> Actually, I just opened: [#6803](https://github.com/kubernetes-sigs/kueue/issues/6803)

Thank you!
