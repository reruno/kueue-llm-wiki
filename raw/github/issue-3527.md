---
kind: issue
number: 3527
title: "Imprecise log line: LocalQueue for workload didn't exist"
url: "https://github.com/kubernetes-sigs/kueue/issues/3527"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2024-11-13T14:58:49Z
updated: 2024-12-13T09:56:27Z
closed: 2024-12-13T09:56:27Z
labels: ["kind/bug", "good first issue", "help wanted", "kind/cleanup"]
milestone: null
assignees: ["7h3-3mp7y-m4n"]
participants: ["7h3-3mp7y-m4n", "gabesaba", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [3605]
reactions: 1
comments: 5
---

# Issue #3527: Imprecise log line: LocalQueue for workload didn't exist

## Description

**What would you like to be cleaned**:
When [AddOrUpdateWorkloadWithoutLock](https://github.com/kubernetes-sigs/kueue/blob/2c8e7da1a23f2bc7218a2f08a2c9858a316fb053/pkg/queue/manager.go#L328) returns false, there are several lines which may log that a LocalQueue does not exist

e.g. 
https://github.com/kubernetes-sigs/kueue/blob/2c8e7da1a23f2bc7218a2f08a2c9858a316fb053/pkg/controller/core/workload_controller.go#L732-L734

Unfortunately, this function can also return false when the ClusterQueue is not located
https://github.com/kubernetes-sigs/kueue/blob/2c8e7da1a23f2bc7218a2f08a2c9858a316fb053/pkg/queue/manager.go#L336-L339

We should differentiate whether the ClusterQueue or LocalQueue is missing in the log lines which depend on (directly or indirectly) the return value of this function.

**Why is this needed**:
To assist with future debugging, and to make our logging more precise.

## Timeline

- 2024-11-13T14:58:49Z · @gabesaba labels: added `kind/cleanup`

### 2024-11-20T08:28:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3527#issuecomment-2487876091)

it seems like
/good-first-issue

- 2024-11-20T08:28:58Z · @k8s-ci-robot (bot): @mimowo: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any c… · [link](https://github.com/kubernetes-sigs/kueue/issues/3527#issuecomment-2487876178)
- 2024-11-20T08:28:59Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`

### 2024-11-20T19:33:37Z · @7h3-3mp7y-m4n commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3527#issuecomment-2489393999)

I'll pick it up :)

- 2024-11-20T20:27:10Z · @7h3-3mp7y-m4n referenced in PR [#3605](https://github.com/kubernetes-sigs/kueue/pull/3605)

### 2024-11-20T20:27:47Z · @7h3-3mp7y-m4n commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3527#issuecomment-2489483069)

/assign

- 2024-11-20T20:27:49Z · @k8s-ci-robot assigned @7h3-3mp7y-m4n

### 2024-12-13T09:30:33Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3527#issuecomment-2540982156)

/kind bug
because the logs are not just not precise - they are misleading - as pointed out in the description the message `LocalQueue for workload didn't exist or not active; ignored for now` can be logged when ClusterQueue does not exist.

- 2024-12-13T09:30:35Z · @k8s-ci-robot labels: added `kind/bug`
- 2024-12-13T09:56:27Z · @k8s-ci-robot closed this (completed)
