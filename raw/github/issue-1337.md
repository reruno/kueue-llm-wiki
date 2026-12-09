---
kind: issue
number: 1337
title: "Support preemption while borrowing"
url: "https://github.com/kubernetes-sigs/kueue/issues/1337"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2023-11-16T13:58:11Z
updated: 2024-01-18T14:57:21Z
closed: 2024-01-18T14:57:21Z
labels: ["kind/feature"]
milestone: null
assignees: ["mimowo"]
participants: ["alculquicondor", "mimowo", "yaroslava-serdiuk"]
mentioned: ["alculquicondor", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1599]
reactions: 0
comments: 4
---

# Issue #1337: Support preemption while borrowing

## Description

**What would you like to be added**:

Enable preemption while borrowing. 

**Why is this needed**:

Today, preemption is not possible if it requires the CQ to borrow from another one.

There are scenarios where a globally shared quota is put in a separate ClusterQueue. In other words, every ClusterQueue in the cohort is borrowing from the shared CQ. Then, it is necessary to have preemption while borrowing, to be able to implement quality of service.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-11-16T13:58:11Z · @mimowo labels: added `kind/feature`

### 2023-11-16T13:58:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1337#issuecomment-1814485774)

cc @alculquicondor 
/assign

- 2023-11-16T13:58:29Z · @k8s-ci-robot assigned @mimowo

### 2023-11-16T16:10:32Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1337#issuecomment-1814766613)

I think a possible API could look like this:

```yaml
preemption:
  borrowFromCohort:
    policy: Disable | LowerThanThreshold | LowerPriority
    priorityThreshold: 100
```

### 2023-11-28T14:40:40Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1337#issuecomment-1829981653)

@mimowo I would like to review this, if you don't mind

- 2023-12-04T09:49:05Z · @mimowo referenced in PR [#1397](https://github.com/kubernetes-sigs/kueue/pull/1397)
- 2023-12-05T13:03:40Z · @mimowo referenced in PR [#1405](https://github.com/kubernetes-sigs/kueue/pull/1405)
- 2023-12-07T12:41:49Z · @mimowo changed the title from "Support preemption when borrowing"
- 2023-12-20T09:52:54Z · @mimowo referenced in PR [#1498](https://github.com/kubernetes-sigs/kueue/pull/1498)
- 2024-01-16T11:38:22Z · @mimowo referenced in issue [#1587](https://github.com/kubernetes-sigs/kueue/issues/1587)

### 2024-01-16T11:41:19Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1337#issuecomment-1893576057)

Remaining is the docs, but it seems we don't have a good place now. Opend the Issue as prerequisite : https://github.com/kubernetes-sigs/kueue/issues/1587

EDIT: as pointed out we already have a basic docs page for preemption https://kueue.sigs.k8s.io/docs/concepts/cluster_queue/#preemption, which can be extended for the purpose of this Issue.

- 2024-01-17T15:22:17Z · @mimowo referenced in PR [#1599](https://github.com/kubernetes-sigs/kueue/pull/1599)
- 2024-01-18T14:57:22Z · @k8s-ci-robot closed this (completed)
- 2024-02-28T16:03:30Z · @alculquicondor referenced in PR [#1773](https://github.com/kubernetes-sigs/kueue/pull/1773)
