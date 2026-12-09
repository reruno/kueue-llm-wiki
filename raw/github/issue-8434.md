---
kind: issue
number: 8434
title: "Waiting queue lock issue"
url: "https://github.com/kubernetes-sigs/kueue/issues/8434"
state: closed
state_reason: completed
author: "flysee100"
author_association: NONE
created: 2026-01-01T04:31:18Z
updated: 2026-02-13T01:40:01Z
closed: 2026-02-13T01:40:01Z
labels: ["kind/bug", "priority/important-longterm"]
milestone: null
assignees: ["yashnib"]
participants: ["flysee100", "mimowo", "yashnib"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [9137]
reactions: 0
comments: 4
---

# Issue #8434: Waiting queue lock issue

## Description

May I ask…
In the sigs.k8s.io/kueue/pkg/cache/queue package, the CleanUpOnContext function does not acquire a lock on the broadcast when it is called, which may lead to conflicts.
If the waiting queue has not yet entered wait, then the Broadcast signal will be lost, causing it to remain stuck in wait.

## Timeline

### 2026-01-07T10:26:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8434#issuecomment-3718227495)

I think you are right. Would you like to submit a PR?

/kind bug

Still, it seems not urgent as it would only affect Kueue which is already stopping anyway, and the new replica should take over the work.
/priority important-longterm

- 2026-01-07T10:26:34Z · @k8s-ci-robot labels: added `kind/bug`, `priority/important-longterm`

### 2026-01-12T21:46:40Z · @yashnib commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8434#issuecomment-3740640223)

I’d like to take this issue. I think that there’s a lost-broadcast race in Heads() due to the select { default: m.cond.Wait() } pattern: the context can be canceled after the default branch is chosen but before Wait() begins, so CleanUpOnContext()’s broadcast can be missed and Heads() may block indefinitely.

Plan: update Heads() to check ctx.Err() under the mutex before waiting (no select/default), and update CleanUpOnContext() to acquire m.Lock() before broadcasting (without changing Manager.Broadcast() to avoid deadlocks since many callers already hold the lock). I’ll also add a regression test that would previously hang and now returns when the context is canceled. 

Does that sound OK, or is there a preferred approach/test pattern you’d like me to follow?

### 2026-01-16T11:40:29Z · @flysee100 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8434#issuecomment-3759656926)

I think this approach makes sense. Since this lock affects core functionality, I suggest running more tests.

### 2026-02-12T03:42:47Z · @yashnib commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8434#issuecomment-3888503678)

/assign

- 2026-02-12T03:42:50Z · @k8s-ci-robot assigned @yashnib
- 2026-02-12T04:15:19Z · @yashnib referenced in PR [#9137](https://github.com/kubernetes-sigs/kueue/pull/9137)
- 2026-02-13T01:40:01Z · @k8s-ci-robot closed this (completed)
