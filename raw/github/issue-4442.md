---
kind: issue
number: 4442
title: "Use ClusterQueueReference to improve static code analysis"
url: "https://github.com/kubernetes-sigs/kueue/issues/4442"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-02-28T15:05:14Z
updated: 2025-03-10T07:27:49Z
closed: 2025-03-10T07:27:48Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["mimowo", "vladikkuzn"]
mentioned: ["pbundyra", "tenzen-y", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4512]
reactions: 1
comments: 2
---

# Issue #4442: Use ClusterQueueReference to improve static code analysis

## Description

**What would you like to be added**:

I would like to review all places in code which use string to represent ClusterQueue and replace with ClusterQueueReference. Some candidate places:

https://github.com/kubernetes-sigs/kueue/blob/6e25ebfcf2491236e385f644e4f7280c3d315ead/pkg/cache/snapshot.go#L39C2-L39C26

https://github.com/kubernetes-sigs/kueue/blob/6e25ebfcf2491236e385f644e4f7280c3d315ead/pkg/hierarchy/manager.go#L23

but likely many more. It is ok to miss some, but we would like to set the direction.

**Why is this needed**:

To make it easier to analyze the code and see what the "string" is.

## Timeline

- 2025-02-28T15:05:14Z · @mimowo labels: added `kind/cleanup`

### 2025-02-28T15:05:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4442#issuecomment-2690874249)

Follow up to https://github.com/kubernetes-sigs/kueue/pull/4417

cc @vladikkuzn @PBundyra @tenzen-y

### 2025-03-03T10:24:05Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4442#issuecomment-2693905554)

/assign

- 2025-03-03T10:24:07Z · @k8s-ci-robot assigned @vladikkuzn
- 2025-03-06T10:06:31Z · @vladikkuzn referenced in PR [#4512](https://github.com/kubernetes-sigs/kueue/pull/4512)
- 2025-03-10T07:27:49Z · @k8s-ci-robot closed this (completed)
- 2025-03-10T07:31:34Z · @mimowo referenced in issue [#4530](https://github.com/kubernetes-sigs/kueue/issues/4530)
