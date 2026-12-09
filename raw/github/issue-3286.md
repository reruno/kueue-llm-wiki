---
kind: issue
number: 3286
title: "Document how preemption fields interact with fair sharing strategies"
url: "https://github.com/kubernetes-sigs/kueue/issues/3286"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-10-22T16:01:59Z
updated: 2024-10-23T09:26:53Z
closed: 2024-10-23T09:26:53Z
labels: ["kind/documentation"]
milestone: null
assignees: []
participants: ["alculquicondor"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [3287]
reactions: 0
comments: 1
---

# Issue #3286: Document how preemption fields interact with fair sharing strategies

## Description

**What would you like to be added**:

Clarify the semantics of `reclaimWithinCohort` and `withinClusterQueue` when using fair sharing and how it affects choosing candidates for preemption.

/kind documentation

**Why is this needed**:

The documentation leaves many open questions

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-10-22T16:01:59Z · @alculquicondor labels: added `kind/feature`
- 2024-10-22T16:02:02Z · @k8s-ci-robot labels: added `kind/documentation`; removed `kind/feature`

### 2024-10-22T16:02:09Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3286#issuecomment-2429680360)

/remove-kind feature

- 2024-10-22T18:57:22Z · @avrittrohwer referenced in PR [#3287](https://github.com/kubernetes-sigs/kueue/pull/3287)
- 2024-10-23T09:26:53Z · @k8s-ci-robot closed this (completed)
- 2024-10-23T14:31:53Z · @avrittrohwer referenced in PR [#3294](https://github.com/kubernetes-sigs/kueue/pull/3294)
