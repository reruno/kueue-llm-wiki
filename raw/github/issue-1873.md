---
kind: issue
number: 1873
title: "Make queueingStrategy mutable"
url: "https://github.com/kubernetes-sigs/kueue/issues/1873"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-03-20T19:59:19Z
updated: 2024-04-04T17:11:51Z
closed: 2024-04-04T17:11:51Z
labels: ["kind/feature"]
milestone: null
assignees: ["mimowo"]
participants: ["alculquicondor", "mimowo"]
mentioned: ["mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1934]
reactions: 0
comments: 1
---

# Issue #1873: Make queueingStrategy mutable

## Description

**What would you like to be added**:

Make queueingStrategy in a ClusterQueue mutable.
This would cause a regeneration of the ClusterQueue priority queue in the kueue cache.

**Why is this needed**:

Currently, changing the strategy is only possible by draining the ClusterQueue, deleting and recreating.
Users might want to experiment with one strategy and later switch if they find that it doesn't suite their needs.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [x] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-03-20T19:59:19Z · @alculquicondor labels: added `kind/feature`
- 2024-03-21T13:12:18Z · @alculquicondor referenced in issue [#1877](https://github.com/kubernetes-sigs/kueue/issues/1877)

### 2024-03-26T14:01:55Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1873#issuecomment-2020512100)

/assign @mimowo

- 2024-03-26T14:01:57Z · @k8s-ci-robot assigned @mimowo
- 2024-04-02T07:45:53Z · @mimowo referenced in PR [#1934](https://github.com/kubernetes-sigs/kueue/pull/1934)
- 2024-04-04T08:45:28Z · @mimowo referenced in PR [#1936](https://github.com/kubernetes-sigs/kueue/pull/1936)
- 2024-04-04T17:11:51Z · @k8s-ci-robot closed this (completed)
