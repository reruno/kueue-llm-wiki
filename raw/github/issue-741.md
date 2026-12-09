---
kind: issue
number: 741
title: "Document: Manage number of pods in ClusterQueues"
url: "https://github.com/kubernetes-sigs/kueue/issues/741"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-05-03T14:10:57Z
updated: 2023-05-09T09:18:34Z
closed: 2023-05-09T09:18:33Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "tenzen-y", "trasc"]
mentioned: ["alculquicondor", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #741: Document: Manage number of pods in ClusterQueues

## Description

**What would you like to be cleaned**:

Document the semantics when managing number of pods in a ClusterQueue quota.

It should go in https://kueue.sigs.k8s.io/docs/concepts/cluster_queue/

Since this is a new feature for a version that wasn't released, we shouldn't merge the documentation into the main branch, otherwise it will immediately go live. You can open PRs against the `website-release-0.4` branch.

**Why is this needed**:

## Timeline

- 2023-05-03T14:10:57Z · @alculquicondor labels: added `kind/cleanup`

### 2023-05-03T14:11:06Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/741#issuecomment-1533100088)

/assign @trasc

- 2023-05-03T14:11:07Z · @k8s-ci-robot assigned @trasc
- 2023-05-04T12:18:05Z · @trasc referenced in PR [#743](https://github.com/kubernetes-sigs/kueue/pull/743)

### 2023-05-09T04:41:27Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/741#issuecomment-1539396479)

@alculquicondor I think we should manually close, #743 is closed.

### 2023-05-09T09:18:30Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/741#issuecomment-1539761335)

@trasc Thanks!
/close

- 2023-05-09T09:18:34Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/741#issuecomment-1539761436)
- 2023-05-09T09:18:34Z · @k8s-ci-robot closed this (completed)
