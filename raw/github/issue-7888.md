---
kind: issue
number: 7888
title: "Refactor AfsEntryPenalties: Move to afs subpackage and remove redundant mutex"
url: "https://github.com/kubernetes-sigs/kueue/issues/7888"
state: closed
state_reason: completed
author: "IrvingMg"
author_association: MEMBER
created: 2025-11-25T15:23:24Z
updated: 2025-11-27T11:02:25Z
closed: 2025-11-27T11:02:25Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [7934]
reactions: 0
comments: 1
---

# Issue #7888: Refactor AfsEntryPenalties: Move to afs subpackage and remove redundant mutex

## Description

**What would you like to be cleaned**:

  1. Move `AfsEntryPenalties` to `pkg/cache/queue/afs/` subpackage to avoid circular dependencies
  2. Remove `sync.RWMutex` from `AfsEntryPenalties`

**Why is this needed**:

Follow-up from #7780. 

See https://github.com/kubernetes-sigs/kueue/pull/7780#discussion_r2545652327 and https://github.com/kubernetes-sigs/kueue/pull/7780#discussion_r2559515036

## Timeline

- 2025-11-25T15:23:26Z · @IrvingMg labels: added `kind/cleanup`

### 2025-11-25T15:23:33Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7888#issuecomment-3576221926)

/assign

- 2025-11-25T15:23:35Z · @k8s-ci-robot assigned @IrvingMg
- 2025-11-25T15:24:10Z · @IrvingMg referenced in PR [#7780](https://github.com/kubernetes-sigs/kueue/pull/7780)
- 2025-11-27T08:03:30Z · @IrvingMg referenced in PR [#7934](https://github.com/kubernetes-sigs/kueue/pull/7934)
- 2025-11-27T11:02:25Z · @k8s-ci-robot closed this (completed)
