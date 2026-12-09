---
kind: issue
number: 3730
title: "[MultiKueue] Do not update Job status while the Job is suspended (for CRDs)"
url: "https://github.com/kubernetes-sigs/kueue/issues/3730"
state: closed
state_reason: completed
author: "IrvingMg"
author_association: MEMBER
created: 2024-12-04T09:31:45Z
updated: 2025-01-29T07:05:26Z
closed: 2025-01-29T07:05:26Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [4070]
reactions: 2
comments: 4
---

# Issue #3730: [MultiKueue] Do not update Job status while the Job is suspended (for CRDs)

## Description

**What would you like to be cleaned**:

As a followup task for #3685 we need to try to catch and fix a potential bug that prevents updates to PodTemplate on unsuspended jobs for other Job CRDs.

**Why is this needed**:

To prevent blocking pod template update issue in other Job CRDs.

## Timeline

- 2024-12-04T09:31:45Z · @IrvingMg labels: added `kind/cleanup`
- 2024-12-04T09:32:16Z · @IrvingMg referenced in PR [#3685](https://github.com/kubernetes-sigs/kueue/pull/3685)

### 2024-12-16T08:21:07Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3730#issuecomment-2544892137)

/assign

- 2024-12-16T08:21:10Z · @k8s-ci-robot assigned @IrvingMg
- 2024-12-19T11:20:58Z · @mbobrovskyi referenced in PR [#3892](https://github.com/kubernetes-sigs/kueue/pull/3892)

### 2025-01-03T19:26:27Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3730#issuecomment-2569711530)

Is this related to non-Multi cluster env as well?

### 2025-01-08T13:52:09Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3730#issuecomment-2577724068)

> Is this related to non-Multi cluster env as well?

I think this is just for Multikueue as the original issue was related to syncing jobs.

### 2025-01-08T13:55:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3730#issuecomment-2577730276)

/retitle [MultiKueue] Do not update Job status while the Job is suspended (for CRDs)

- 2025-01-08T13:55:07Z · @k8s-ci-robot changed the title from "Fix blocking pod template update issue in Job CRDs"
- 2025-01-27T17:20:52Z · @IrvingMg referenced in PR [#4070](https://github.com/kubernetes-sigs/kueue/pull/4070)
- 2025-01-29T07:05:26Z · @k8s-ci-robot closed this (completed)
