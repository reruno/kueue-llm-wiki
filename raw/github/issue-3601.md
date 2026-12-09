---
kind: issue
number: 3601
title: "Cleanup legacy preemption logic (where MultiplePreemptions=false)"
url: "https://github.com/kubernetes-sigs/kueue/issues/3601"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2024-11-20T14:01:38Z
updated: 2024-11-28T13:00:59Z
closed: 2024-11-28T13:00:59Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["gabesaba"]
participants: ["gabesaba"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [3602]
reactions: 0
comments: 1
---

# Issue #3601: Cleanup legacy preemption logic (where MultiplePreemptions=false)

## Description

**What would you like to be cleaned**:
The branch where this does not hold.

https://github.com/kubernetes-sigs/kueue/blob/0b0b00305da2ed221c967925614f5409f68095bb/pkg/scheduler/scheduler.go#L259

**Why is this needed**:
Simplify the code base. The new logic allows more accurate preemptions, and easier to understand

## Timeline

- 2024-11-20T14:01:38Z · @gabesaba labels: added `kind/cleanup`

### 2024-11-20T14:01:42Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3601#issuecomment-2488664875)

/assign

- 2024-11-20T14:01:43Z · @k8s-ci-robot assigned @gabesaba
- 2024-11-20T14:08:28Z · @gabesaba referenced in PR [#3602](https://github.com/kubernetes-sigs/kueue/pull/3602)
- 2024-11-28T13:00:59Z · @k8s-ci-robot closed this (completed)
