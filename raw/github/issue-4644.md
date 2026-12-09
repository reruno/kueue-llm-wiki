---
kind: issue
number: 4644
title: "Consider PathToRoot(ClusterQueue) iter.Seq[Cohort]"
url: "https://github.com/kubernetes-sigs/kueue/issues/4644"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2025-03-17T10:15:56Z
updated: 2025-04-14T09:16:56Z
closed: 2025-04-14T09:16:56Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["KPostOffice"]
participants: ["gabesaba", "KPostOffice"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [4801]
reactions: 1
comments: 1
---

# Issue #4644: Consider PathToRoot(ClusterQueue) iter.Seq[Cohort]

## Description

**What would you like to be cleaned**:
https://github.com/kubernetes-sigs/kueue/pull/4572#discussion_r1998270743

Find places this pattern is used, and come up with general code to handle all the cases, potentially by using Iterator. If it is cleaner, create PR. If not, explain why not and close this issue

Known usages:
- [pkg/scheduler/preemption/fairsharing/least_common_ancestor.go](https://github.com/kubernetes-sigs/kueue/blob/fc1aaa51dae1c5e8ed7280b0483e343e575cd5be/pkg/scheduler/preemption/fairsharing/least_common_ancestor.go#L37-L42)
- [scheduler/fair_sharing_iterator.go](https://github.com/kubernetes-sigs/kueue/blob/f82aae0ba5a16cd6e3346d5d8d6b87772eba14f7/pkg/scheduler/fair_sharing_iterator.go#L210-L217)
- [cache/cache.go](https://github.com/kubernetes-sigs/kueue/blob/1863ca7d6bbcc323bbd851d6d08115900dff20f8/pkg/cache/cache.go#L735-L738)

**Why is this needed**:

## Timeline

- 2025-03-17T10:15:56Z · @gabesaba labels: added `kind/cleanup`
- 2025-03-17T10:16:49Z · @gabesaba referenced in PR [#4572](https://github.com/kubernetes-sigs/kueue/pull/4572)
- 2025-03-17T10:23:54Z · @mimowo referenced in issue [#4645](https://github.com/kubernetes-sigs/kueue/issues/4645)
- 2025-03-17T12:09:09Z · @mimowo referenced in PR [#4561](https://github.com/kubernetes-sigs/kueue/pull/4561)

### 2025-03-25T18:51:12Z · @KPostOffice commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4644#issuecomment-2752229422)

/assign

- 2025-03-25T18:51:14Z · @k8s-ci-robot assigned @KPostOffice
- 2025-03-26T15:44:12Z · @KPostOffice referenced in PR [#4801](https://github.com/kubernetes-sigs/kueue/pull/4801)
- 2025-04-14T09:16:56Z · @k8s-ci-robot closed this (completed)
