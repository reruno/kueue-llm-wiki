---
kind: issue
number: 6943
title: "MultiKueue: address generic JSON adapter follow ups"
url: "https://github.com/kubernetes-sigs/kueue/issues/6943"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-09-22T11:29:59Z
updated: 2025-09-26T10:04:20Z
closed: 2025-09-26T10:04:20Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["khrm", "mimowo"]
mentioned: ["khrm"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7006]
reactions: 0
comments: 3
---

# Issue #6943: MultiKueue: address generic JSON adapter follow ups

## Description

**What would you like to be cleaned**:

I would like to address the following comments:
1. [comment1](https://github.com/kubernetes-sigs/kueue/pull/6760#discussion_r2360759231)
2. [comment2](https://github.com/kubernetes-sigs/kueue/pull/6760#discussion_r2360795591)

**Why is this needed**:

1. To provide validation feedback to the user in a consistent manner
2. To save on the test time, because running this `It` is just copy-paste from another test and does not icrease coverage

## Timeline

- 2025-09-22T11:30:01Z · @mimowo labels: added `kind/cleanup`

### 2025-09-22T11:30:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6943#issuecomment-3318416441)

cc @khrm

- 2025-09-22T11:31:13Z · @mimowo referenced in PR [#6760](https://github.com/kubernetes-sigs/kueue/pull/6760)

### 2025-09-22T12:01:28Z · @khrm commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6943#issuecomment-3318554575)

Sure. I would do this on Wednesday. Atm I am on PTO and traveling.

### 2025-09-22T12:10:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6943#issuecomment-3318604265)

Awesome, enjoy!

- 2025-09-25T10:42:04Z · @khrm referenced in PR [#7006](https://github.com/kubernetes-sigs/kueue/pull/7006)
- 2025-09-26T10:04:20Z · @k8s-ci-robot closed this (completed)
