---
kind: issue
number: 972
title: "Add metrics for ClusterQueue usage"
url: "https://github.com/kubernetes-sigs/kueue/issues/972"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-07-11T12:09:27Z
updated: 2023-07-19T14:36:07Z
closed: 2023-07-19T14:36:07Z
labels: ["kind/feature"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [982]
reactions: 0
comments: 1
---

# Issue #972: Add metrics for ClusterQueue usage

## Description

**What would you like to be added**:

Usage metrics for ClusterQueue quotas.

To uniquely identify the resources, we need the following labels: `cluster_queue`, `flavor`, `resource`.

Note that, depending on the number of ClusterQueues, ResourceFlavors and resources, these set of labels could have a big cardinality. For this reason, we need to make this metric opt-in. Additionally, we need to make sure to delete the metrics as ClusterQueues get deleted.

**Why is this needed**:

Administrators need these metrics to build dashboards and track usage.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-07-11T12:09:27Z · @alculquicondor labels: added `kind/feature`
- 2023-07-11T13:32:21Z · @alculquicondor referenced in issue [#974](https://github.com/kubernetes-sigs/kueue/issues/974)

### 2023-07-11T14:59:12Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/972#issuecomment-1630990858)

/assign

- 2023-07-11T14:59:14Z · @k8s-ci-robot assigned @trasc
- 2023-07-13T11:42:53Z · @trasc referenced in PR [#982](https://github.com/kubernetes-sigs/kueue/pull/982)
- 2023-07-14T10:54:49Z · @trasc referenced in PR [#984](https://github.com/kubernetes-sigs/kueue/pull/984)
- 2023-07-19T14:36:07Z · @k8s-ci-robot closed this (completed)
