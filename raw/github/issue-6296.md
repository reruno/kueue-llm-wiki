---
kind: issue
number: 6296
title: "Commonize the code for workload eviction"
url: "https://github.com/kubernetes-sigs/kueue/issues/6296"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-07-30T15:46:44Z
updated: 2025-08-05T06:15:40Z
closed: 2025-08-05T06:15:40Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mimowo"]
participants: ["mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [6297]
reactions: 1
comments: 1
---

# Issue #6296: Commonize the code for workload eviction

## Description

**What would you like to be cleaned**:

Commonize workload eviction by using the common workload.EvictWorkload function (or just workload.Evict).

**Why is this needed**:

Currently many different places handles workload eviction in slightly different ways, we should commonize to make bugs less likely.

## Timeline

- 2025-07-30T15:46:45Z · @mimowo labels: added `kind/cleanup`

### 2025-07-30T15:47:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6296#issuecomment-3136898615)

/assign 
tentatively

- 2025-07-30T15:47:03Z · @k8s-ci-robot assigned @mimowo
- 2025-07-30T16:35:47Z · @mimowo referenced in PR [#6297](https://github.com/kubernetes-sigs/kueue/pull/6297)
- 2025-07-31T15:33:08Z · @mimowo referenced in PR [#6332](https://github.com/kubernetes-sigs/kueue/pull/6332)
- 2025-08-01T13:40:54Z · @mimowo referenced in PR [#6355](https://github.com/kubernetes-sigs/kueue/pull/6355)
- 2025-08-04T11:40:07Z · @mimowo referenced in PR [#6420](https://github.com/kubernetes-sigs/kueue/pull/6420)
- 2025-08-05T06:15:40Z · @k8s-ci-robot closed this (completed)
- 2025-08-05T07:32:31Z · @mimowo referenced in PR [#6459](https://github.com/kubernetes-sigs/kueue/pull/6459)
