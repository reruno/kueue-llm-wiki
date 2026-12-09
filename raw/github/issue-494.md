---
kind: issue
number: 494
title: "Use a fake clock to avoid sleep in the podsready integration tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/494"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2022-12-22T17:13:46Z
updated: 2023-05-08T10:50:04Z
closed: 2023-05-08T10:50:03Z
labels: []
milestone: null
assignees: ["mimowo"]
participants: ["mimowo", "tenzen-y"]
mentioned: ["mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #494: Use a fake clock to avoid sleep in the podsready integration tests

## Description

In the `podsready` integration test we sleep for a second to ensure the two created workloads have different creation timestamps: https://github.com/kubernetes-sigs/kueue/blob/e688dccea0c3683a35bd51e9d67dba40a3997d83/test/integration/scheduler/podsready/scheduler_test.go#L131. This can be avoided if the test could use a fake clock. This will require refactoring of some controllers to enable injecting the fake clock.

## Timeline

- 2022-12-22T17:14:54Z · @mimowo referenced in PR [#491](https://github.com/kubernetes-sigs/kueue/pull/491)

### 2023-01-03T08:01:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/494#issuecomment-1369478189)

/assign

- 2023-01-03T08:01:09Z · @k8s-ci-robot assigned @mimowo
- 2023-01-03T08:02:01Z · @mimowo referenced in PR [#498](https://github.com/kubernetes-sigs/kueue/pull/498)
- 2023-04-03T08:32:45Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/494#issuecomment-1493903561)
- 2023-04-03T08:32:46Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2023-05-03T09:05:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/494#issuecomment-1532683946)
- 2023-05-03T09:05:52Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2023-05-08T09:56:18Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/494#issuecomment-1538090903)

/remove-lifecycle rotten

@mimowo Are there any leaving tasks to complete this issue?

- 2023-05-08T09:56:20Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2023-05-08T10:30:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/494#issuecomment-1538143097)

I haven't started implementation (no PRs). It remains a question if the return is worth the investment. 

Currently, there are only two tests which use sleep 1s to order workloads based on their creation time (https://github.com/kubernetes-sigs/kueue/search?q=time.Sleep). Given that there are only 2s to gain, and the integration tests which use real clocks are more valuable, we can defer the refactoring. So, I suggest to close it for now and reopen when we see a need, or bigger benefit.

Also, with the latest lookup to the `Evicted.LastTranstionTime` condition we may eliminate the sleeps, although in a workaround-ish way.

### 2023-05-08T10:42:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/494#issuecomment-1538157842)

> Given that there are only 2s to gain, and the integration tests which use real clocks are more valuable, we can defer the refactoring. 

It makes sense.

> So, I suggest to close it for now and reopen when we see a need, or bigger benefit.

To avoid forgetting this issue, adding a `lifecycle/frozen` label might be better instead of closing the issue although I'm also ok with closing this.

### 2023-05-08T10:50:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/494#issuecomment-1538166943)

/close 
Let me close as this will probably not be needed for a while and can make the backlog if issues look cleaner. We will reassess the need in the future.

- 2023-05-08T10:50:03Z · @k8s-ci-robot closed this (completed)
- 2023-05-08T10:50:04Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/494#issuecomment-1538167017)
