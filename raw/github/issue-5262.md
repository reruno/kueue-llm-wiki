---
kind: issue
number: 5262
title: "Documentation for Admission Fair Sharing"
url: "https://github.com/kubernetes-sigs/kueue/issues/5262"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-05-15T17:30:51Z
updated: 2025-06-24T10:01:56Z
closed: 2025-06-24T09:57:34Z
labels: ["kind/documentation"]
milestone: null
assignees: ["PBundyra"]
participants: ["mimowo", "PBundyra"]
mentioned: ["mwielgus", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 6
---

# Issue #5262: Documentation for Admission Fair Sharing

## Description

**What would you like to be added**:

Add documentation for Admission Fair Sharing. Does not need to be long, but it would be great to have some starting point.

**Why is this needed**:

To let users know about this feature, and how to use it.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-05-15T17:30:52Z · @mimowo labels: added `kind/feature`

### 2025-05-15T17:31:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5262#issuecomment-2884573362)

/assign @PBundyra 
cc @mwielgus @tenzen-y 
as the main contributor

- 2025-05-15T17:31:12Z · @k8s-ci-robot assigned @PBundyra
- 2025-05-15T17:31:32Z · @mimowo referenced in issue [#4136](https://github.com/kubernetes-sigs/kueue/issues/4136)

### 2025-05-15T17:34:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5262#issuecomment-2884580697)

/kind documentation
/remove-kind feature

- 2025-05-15T17:34:13Z · @k8s-ci-robot labels: added `kind/documentation`; removed `kind/feature`

### 2025-06-24T09:57:25Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5262#issuecomment-2999625565)

Addressed with https://github.com/kubernetes-sigs/kueue/pull/5476

### 2025-06-24T09:57:29Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5262#issuecomment-2999626041)

/close

- 2025-06-24T09:57:34Z · @k8s-ci-robot closed this (completed)
- 2025-06-24T09:57:35Z · @k8s-ci-robot (bot): @PBundyra: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5262#issuecomment-2999626474)

### 2025-06-24T10:01:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5262#issuecomment-2999640611)

FYI the documentation is here: https://kueue.sigs.k8s.io/docs/concepts/admission_fair_sharing/
