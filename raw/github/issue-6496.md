---
kind: issue
number: 6496
title: "Metric measuring how long a workload is pending at head of CQ"
url: "https://github.com/kubernetes-sigs/kueue/issues/6496"
state: closed
state_reason: completed
author: amy
author_association: MEMBER
created: 2025-08-07T13:03:21Z
updated: 2025-09-18T19:29:47Z
closed: 2025-09-18T19:29:46Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["amy"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 2
---

# Issue #6496: Metric measuring how long a workload is pending at head of CQ

## Description

**What would you like to be added**:
Related to: https://github.com/kubernetes-sigs/kueue/issues/6143
Context: https://github.com/kubernetes-sigs/kueue/issues/6143#issuecomment-3162699319

We want to gauge how long a workload is pending at the head of a CQ

**Why is this needed**:
Want to be able to potentially help detect when a pod is stuck at the head of CQ despite having guarantees. This is probably only useful for this particular problem if the workload has guarantees and the admitting workload can fit. But besides that use case, it could also give us statistics on overall trends in how long cq heads remain pending.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-08-07T13:03:23Z · @amy labels: added `kind/feature`
- 2025-08-07T13:04:11Z · @amy referenced in issue [#6143](https://github.com/kubernetes-sigs/kueue/issues/6143)

### 2025-09-18T19:29:41Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6496#issuecomment-3309308685)

/close 

Thought about it some more and its not a particularly useful stat

- 2025-09-18T19:29:46Z · @k8s-ci-robot closed this (completed)
- 2025-09-18T19:29:47Z · @k8s-ci-robot (bot): @amy: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6496#issuecomment-3309309042)
- 2026-07-28T00:20:51Z · @amy referenced in PR [#13556](https://github.com/kubernetes-sigs/kueue/pull/13556)
