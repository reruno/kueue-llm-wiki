---
kind: issue
number: 6825
title: "Make AFS scheduling logs Level 5 or 6"
url: "https://github.com/kubernetes-sigs/kueue/issues/6825"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-09-15T06:02:18Z
updated: 2025-09-15T11:02:12Z
closed: 2025-09-15T11:02:12Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mimowo", "tenzen-y"]
mentioned: ["mimowo", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6833]
reactions: 0
comments: 3
---

# Issue #6825: Make AFS scheduling logs Level 5 or 6

## Description

**What would you like to be cleaned**:

Make AFS scheduling logs level 5 or 6 as I mentioned in https://github.com/kubernetes-sigs/kueue/pull/6328#pullrequestreview-3223011080.

**Why is this needed**:

Those are very verbose logs, and we should handle those at the debug level.

## Timeline

- 2025-09-15T06:02:19Z · @tenzen-y labels: added `kind/cleanup`

### 2025-09-15T06:03:33Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6825#issuecomment-3290608943)

@mimowo @PBundyra If you want to keep these logs as level 3 while Alpha level support, we can consider adding this log level change (3 -> 5/6) to Beta graduation criteria.

- 2025-09-15T06:03:44Z · @tenzen-y referenced in PR [#6328](https://github.com/kubernetes-sigs/kueue/pull/6328)

### 2025-09-15T06:09:30Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6825#issuecomment-3290621240)

iirc the logs were set to V3 so that they can be used to debug flakes we had on CI. I think we already solved most of the AFS flakes, so either increasing now or when to Beta is fine for me.

### 2025-09-15T09:15:19Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6825#issuecomment-3291184650)

/assign

- 2025-09-15T09:15:21Z · @k8s-ci-robot assigned @IrvingMg
- 2025-09-15T09:41:35Z · @IrvingMg referenced in PR [#6833](https://github.com/kubernetes-sigs/kueue/pull/6833)
- 2025-09-15T11:02:12Z · @k8s-ci-robot closed this (completed)
