---
kind: issue
number: 40
title: "Match workload tolerations with capacity taints"
url: "https://github.com/kubernetes-sigs/kueue/issues/40"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-02-21T02:05:30Z
updated: 2022-02-24T01:15:35Z
closed: 2022-02-24T01:15:35Z
labels: ["kind/feature", "priority/important-soon"]
milestone: null
assignees: ["ahg-g"]
participants: ["ahg-g"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [46]
reactions: 0
comments: 1
---

# Issue #40: Match workload tolerations with capacity taints

## Description

During workload scheduling, a workload's tolerations should be matched against the taints of the resource flavors. This allows a workload to opt-in to specific flavors.

/kind feature
/priority important-soon

## Timeline

- 2022-02-21T02:05:32Z · @k8s-ci-robot labels: added `kind/feature`, `priority/important-soon`

### 2022-02-22T04:42:57Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/40#issuecomment-1047420199)

/assign

- 2022-02-22T04:42:57Z · @k8s-ci-robot assigned @ahg-g
- 2022-02-22T05:01:18Z · @ahg-g referenced in PR [#46](https://github.com/kubernetes-sigs/kueue/pull/46)
- 2022-02-24T01:15:35Z · @k8s-ci-robot closed this (completed)
