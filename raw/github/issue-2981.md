---
kind: issue
number: 2981
title: "Flaky MultiKueue e2e Test"
url: "https://github.com/kubernetes-sigs/kueue/issues/2981"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2024-09-04T15:01:27Z
updated: 2024-09-05T14:24:28Z
closed: 2024-09-05T14:24:27Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["trasc"]
participants: ["gabesaba", "mimowo", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2995]
reactions: 0
comments: 1
---

# Issue #2981: Flaky MultiKueue e2e Test

## Description

MultiKueue [AfterEach] when The connection to a worker cluster is unreliable Should update the cluster status to reflect the connection state

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2971/pull-kueue-test-multikueue-e2e-main/1831326376158826496

## Timeline

- 2024-09-04T15:01:27Z · @gabesaba labels: added `kind/cleanup`

### 2024-09-05T09:28:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2981#issuecomment-2331042371)

/assign @trasc

- 2024-09-05T09:28:18Z · @k8s-ci-robot assigned @trasc
- 2024-09-05T13:16:26Z · @trasc referenced in PR [#2995](https://github.com/kubernetes-sigs/kueue/pull/2995)
- 2024-09-05T14:24:28Z · @k8s-ci-robot closed this (completed)
