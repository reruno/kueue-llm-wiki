---
kind: issue
number: 2064
title: "Cleanup creation of conditions"
url: "https://github.com/kubernetes-sigs/kueue/issues/2064"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-04-25T08:23:22Z
updated: 2024-04-26T07:56:25Z
closed: 2024-04-26T07:56:25Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["kaisoz"]
participants: ["kaisoz", "mimowo"]
mentioned: ["kaisoz"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2071]
reactions: 0
comments: 1
---

# Issue #2064: Cleanup creation of conditions

## Description

**What would you like to be cleaned**:

We should apply `api.TruncateConditionMessage` consistently to ensure the messages are not too long, for example [here](https://github.com/kubernetes-sigs/kueue/blob/9ea94ac20f4a4b5546ab899c60f3627b23bd0a74/pkg/workload/workload.go#L446C26-L446C33) we might be missing the protection.

Also, we don't need to set `LastTransitionTime` to `now`, since this is set in the `SetStatusCondition` function.

**Why is this needed**:

Make sure that users don't hit an issue with too long messages. Also, code consistency.

## Timeline

- 2024-04-25T08:23:22Z · @mimowo labels: added `kind/cleanup`

### 2024-04-25T08:23:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2064#issuecomment-2076639993)

/assign @kaisoz

- 2024-04-25T08:23:32Z · @k8s-ci-robot assigned @kaisoz
- 2024-04-25T19:52:48Z · @kaisoz referenced in PR [#2071](https://github.com/kubernetes-sigs/kueue/pull/2071)
- 2024-04-26T07:56:25Z · @k8s-ci-robot closed this (completed)
