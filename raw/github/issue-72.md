---
kind: issue
number: 72
title: "Ensure test cases are independent"
url: "https://github.com/kubernetes-sigs/kueue/issues/72"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-02-25T20:20:38Z
updated: 2023-02-07T13:19:03Z
closed: 2023-02-07T13:19:03Z
labels: ["good first issue", "help wanted", "priority/backlog"]
milestone: null
assignees: ["shuheiktgw", "tenzen-y"]
participants: ["ahg-g", "alculquicondor", "shuheiktgw", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [262, 538]
reactions: 0
comments: 9
---

# Issue #72: Ensure test cases are independent

## Description

In an effort to get a binary that "works", we wrote some tests where a test case depends on the state left by previous test cases.

This is problematic for debugging problems and it tends to lead to a lot of test changes when there is a behavior change or you want to insert a case in the middle of the existing ones.

Places that I'm aware of:

- [ ] TestCacheCapacityOperations in https://github.com/kubernetes-sigs/kueue/blob/main/pkg/capacity/capacity_test.go
- [ ] TestCacheWorkloadOperations in https://github.com/kubernetes-sigs/kueue/blob/main/pkg/capacity/capacity_test.go
- [ ] Scheduler suite https://github.com/kubernetes-sigs/kueue/blob/main/test/integration/scheduler/scheduler_test.go

And there are similar situations in the following, but it's more like a single complex test case in each:
- [ ] TestSnapshot in https://github.com/kubernetes-sigs/kueue/blob/main/pkg/capacity/snapshot_test.go
- [ ] TestFIFOQueue in https://github.com/kubernetes-sigs/kueue/blob/main/pkg/queue/queue_test.go

/priority backlog

## Timeline

- 2022-02-25T20:20:40Z · @k8s-ci-robot labels: added `priority/backlog`

### 2022-03-09T01:25:04Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/72#issuecomment-1062459418)

/help
/good-first-issue

- 2022-03-09T01:25:05Z · @k8s-ci-robot (bot): @ahg-g: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any co… · [link](https://github.com/kubernetes-sigs/kueue/issues/72#issuecomment-1062459429)
- 2022-03-09T01:25:06Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`
- 2022-03-16T14:05:57Z · @alculquicondor referenced in PR [#104](https://github.com/kubernetes-sigs/kueue/pull/104)

### 2022-05-13T00:14:31Z · @shuheiktgw commented · [link](https://github.com/kubernetes-sigs/kueue/issues/72#issuecomment-1125535116)

Let me work on this issue!
/assign

- 2022-05-13T00:14:32Z · @k8s-ci-robot assigned @shuheiktgw

### 2022-05-13T00:15:59Z · @shuheiktgw commented · [link](https://github.com/kubernetes-sigs/kueue/issues/72#issuecomment-1125535795)

Seems like TestCacheCapacityOperations does not exist anyomre?

### 2022-05-13T15:15:18Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/72#issuecomment-1126165919)

It's now `TestCacheClusterQueueOperations`

- 2022-05-14T02:38:07Z · @shuheiktgw referenced in PR [#262](https://github.com/kubernetes-sigs/kueue/pull/262)

### 2022-05-15T01:16:14Z · @shuheiktgw commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/72#issuecomment-1126836908)

Looks like the issue with TestCacheCapacityOperations (TestCacheClusterQueueOperations) was already resolved in https://github.com/kubernetes-sigs/kueue/pull/133 🙂  Looking into the scheduler integration test

### 2022-05-17T00:21:19Z · @shuheiktgw commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/72#issuecomment-1128265233)

I found the problem with the scheduler integration tests was resolved in https://github.com/kubernetes-sigs/kueue/pull/90
I'm looking into snapshot_test.go next

- 2022-05-24T00:24:30Z · @shuheiktgw referenced in PR [#269](https://github.com/kubernetes-sigs/kueue/pull/269)
- 2022-05-26T13:23:24Z · @k8s-ci-robot closed this (completed)

### 2023-01-05T20:30:24Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/72#issuecomment-1372709532)

/reopen
/assign

- 2023-01-05T20:30:26Z · @k8s-ci-robot assigned @tenzen-y
- 2023-01-05T20:30:28Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/72#issuecomment-1372709594)
- 2023-01-05T20:30:28Z · @k8s-ci-robot reopened this
- 2023-01-30T15:56:00Z · @tenzen-y referenced in PR [#538](https://github.com/kubernetes-sigs/kueue/pull/538)
- 2023-02-07T13:19:04Z · @k8s-ci-robot closed this (completed)
