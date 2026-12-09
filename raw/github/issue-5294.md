---
kind: issue
number: 5294
title: "Create a util function for evicting a Workload"
url: "https://github.com/kubernetes-sigs/kueue/issues/5294"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-05-20T12:18:34Z
updated: 2025-08-12T12:11:32Z
closed: 2025-08-12T12:11:31Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["mimowo", "PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 2
---

# Issue #5294: Create a util function for evicting a Workload

## Description

**What would you like to be cleaned**:
Across the codebase similar code is called a few times so I think it would be useful to have a separate function that evicts the workload, to not repeat it multiple times

Example:
- https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/core/workload_controller.go#L437-L447
- https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/core/workload_controller.go#L528-L538

**Why is this needed**:

## Timeline

- 2025-05-20T12:18:35Z · @PBundyra labels: added `kind/cleanup`
- 2025-05-23T09:43:14Z · @a-buck referenced in PR [#5318](https://github.com/kubernetes-sigs/kueue/pull/5318)
- 2025-05-23T10:23:07Z · @PBundyra referenced in PR [#5317](https://github.com/kubernetes-sigs/kueue/pull/5317)

### 2025-08-12T12:11:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5294#issuecomment-3179059441)

/close
we already have it: https://github.com/kubernetes-sigs/kueue/blame/main/pkg/workload/workload.go#L1083C6-L1102

- 2025-08-12T12:11:31Z · @k8s-ci-robot closed this (completed)
- 2025-08-12T12:11:32Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5294#issuecomment-3179059790)
