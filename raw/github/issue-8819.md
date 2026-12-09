---
kind: issue
number: 8819
title: "☂️ Fix the most common flakes 2.0"
url: "https://github.com/kubernetes-sigs/kueue/issues/8819"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-01-27T13:31:56Z
updated: 2026-02-02T15:18:07Z
closed: 2026-02-02T15:18:06Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["mimowo"]
mentioned: ["gabesaba", "mbobrovskyi", "sohankunkerkar", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 2
comments: 3
---

# Issue #8819: ☂️ Fix the most common flakes 2.0

## Description

I would like to make sure we prioritize fixing the following common flakes as they impact many branches:

- https://github.com/kubernetes-sigs/kueue/issues/8752
- https://github.com/kubernetes-sigs/kueue/issues/8733
- https://github.com/kubernetes-sigs/kueue/issues/8809
- https://github.com/kubernetes-sigs/kueue/issues/8736
- https://github.com/kubernetes-sigs/kueue/issues/8850
- https://github.com/kubernetes-sigs/kueue/issues/8911

## Timeline

- 2026-01-27T13:31:57Z · @mimowo labels: added `kind/cleanup`

### 2026-01-27T13:32:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8819#issuecomment-3805242060)

cc @tenzen-y @gabesaba @mbobrovskyi @sohankunkerkar

### 2026-02-02T15:18:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8819#issuecomment-3835784046)

/close
I think https://github.com/kubernetes-sigs/kueue/issues/8911 is not that common, only one occurrence so far. 
Oft I still welcome any PRs fixing the flakes, but I think the purpose of the issue is achieved by eliminating the top 4 flakes.

- 2026-02-02T15:18:06Z · @k8s-ci-robot closed this (completed)
- 2026-02-02T15:18:07Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8819#issuecomment-3835785216)
