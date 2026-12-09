---
kind: issue
number: 9428
title: "Scheduler may occasionally send multiple preemption requests to the same workload (emitting multiple events)"
url: "https://github.com/kubernetes-sigs/kueue/issues/9428"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-23T16:12:33Z
updated: 2026-02-27T17:19:33Z
closed: 2026-02-27T17:19:33Z
labels: ["kind/bug"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["mimowo", "sohankunkerkar"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [9437]
reactions: 0
comments: 1
---

# Issue #9428: Scheduler may occasionally send multiple preemption requests to the same workload (emitting multiple events)

## Description

**What happened**:

Scheduler may issue multiple preemption requests for workloads which it already preempted.

**What you expected to happen**:

A single preemption request is sent, and a single event emitted.

**How to reproduce it (as minimally and precisely as possible)**:

I'm not sure how common this is, but we definitely observe that in longs on some deployments. 

**Anything else we need to know?**:

I think the bug is likely around this line: https://github.com/kubernetes-sigs/kueue/blob/main/pkg/scheduler/preemption/preemption.go#L173

One idea for solving is to use the in-memory "PreemptionExpectation" which are added by scheduler when preempting and removed by workload_controller when the workload is updated ("PreemptionExpectation" is observed). Before the "PreemptionExpectation" is observed the scheduler skips sending the request and emitting the event.

## Timeline

- 2026-02-23T16:12:34Z · @mimowo labels: added `kind/bug`

### 2026-02-23T22:03:28Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9428#issuecomment-3947577387)

/assign

- 2026-02-23T22:03:30Z · @k8s-ci-robot assigned @sohankunkerkar
- 2026-02-24T06:19:44Z · @sohankunkerkar referenced in PR [#9437](https://github.com/kubernetes-sigs/kueue/pull/9437)
- 2026-02-27T17:19:33Z · @k8s-ci-robot closed this (completed)
