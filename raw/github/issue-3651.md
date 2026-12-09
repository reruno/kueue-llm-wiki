---
kind: issue
number: 3651
title: "TAS: Validate that the pod's index in the topology ungater falls within the expected range"
url: "https://github.com/kubernetes-sigs/kueue/issues/3651"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2024-11-26T11:13:53Z
updated: 2024-12-03T15:23:02Z
closed: 2024-12-03T15:23:02Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "PBundyra"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3717]
reactions: 0
comments: 2
---

# Issue #3651: TAS: Validate that the pod's index in the topology ungater falls within the expected range

## Description

**What would you like to be added**:
Add new or refactor existing functions to validate if the the pod index in topology ungater is within [0, maxIndex] range. This is the follow-up to [this comment](https://github.com/kubernetes-sigs/kueue/pull/3649#discussion_r1858267176) 

**Why is this needed**:

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Code change

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-11-26T11:13:53Z · @PBundyra labels: added `kind/feature`
- 2024-11-26T11:14:12Z · @PBundyra referenced in PR [#3649](https://github.com/kubernetes-sigs/kueue/pull/3649)

### 2024-11-26T11:20:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3651#issuecomment-2500367463)

cc @mbobrovskyi 
maybe we could have a helper function like `ReadUIntFromLabelWithMax(pod, labelKey, maxValue)` so that other places can use it too.

### 2024-11-26T11:22:29Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3651#issuecomment-2500373890)

/assign

- 2024-11-26T11:22:32Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-11-27T09:50:57Z · @mbobrovskyi referenced in PR [#3666](https://github.com/kubernetes-sigs/kueue/pull/3666)
- 2024-12-03T10:40:31Z · @mbobrovskyi referenced in PR [#3717](https://github.com/kubernetes-sigs/kueue/pull/3717)
- 2024-12-03T15:23:02Z · @k8s-ci-robot closed this (completed)
