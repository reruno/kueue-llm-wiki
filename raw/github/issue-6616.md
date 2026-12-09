---
kind: issue
number: 6616
title: "[TAS] Add Pod's rank ordering support for implicit TAS"
url: "https://github.com/kubernetes-sigs/kueue/issues/6616"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-08-19T10:43:58Z
updated: 2025-08-22T16:25:09Z
closed: 2025-08-22T16:25:09Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [6615]
reactions: 0
comments: 0
---

# Issue #6616: [TAS] Add Pod's rank ordering support for implicit TAS

## Description

**What would you like to be added**:
To have support for Pod's rank ordering when TAS is used implicitly - no label pointing it's TAS job, but all flavors in the referenced CQ are TAS flavors 

**Why is this needed**:

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-08-19T10:43:58Z · @PBundyra labels: added `kind/feature`
- 2025-08-19T10:44:14Z · @PBundyra referenced in PR [#6615](https://github.com/kubernetes-sigs/kueue/pull/6615)
- 2025-08-22T16:25:09Z · @k8s-ci-robot closed this (completed)
