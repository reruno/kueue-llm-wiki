---
kind: issue
number: 3969
title: "Extend GenericJob.GetPodSets() to allow error to be returned"
url: "https://github.com/kubernetes-sigs/kueue/issues/3969"
state: closed
state_reason: completed
author: "dgrove-oss"
author_association: MEMBER
created: 2025-01-13T17:45:27Z
updated: 2025-01-21T09:14:37Z
closed: 2025-01-21T09:14:37Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["Horiodino"]
participants: ["dgrove-oss", "Horiodino"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [4002]
reactions: 0
comments: 1
---

# Issue #3969: Extend GenericJob.GetPodSets() to allow error to be returned

## Description

**What would you like to be cleaned**:

Add an error to the return value of GetPodSets

**Why is this needed**:

As discussed in #3953 (https://github.com/kubernetes-sigs/kueue/pull/3953#discussion_r1913150063), extending the API would allow better error reporting in the AppWrapper integration.

## Timeline

- 2025-01-13T17:45:27Z · @dgrove-oss labels: added `kind/cleanup`
- 2025-01-13T17:48:49Z · @dgrove-oss referenced in PR [#3953](https://github.com/kubernetes-sigs/kueue/pull/3953)

### 2025-01-17T16:06:22Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3969#issuecomment-2598687394)

/assign

- 2025-01-17T16:06:24Z · @k8s-ci-robot assigned @Horiodino
- 2025-01-18T16:32:13Z · @Horiodino referenced in PR [#4002](https://github.com/kubernetes-sigs/kueue/pull/4002)
- 2025-01-21T09:14:38Z · @k8s-ci-robot closed this (completed)
