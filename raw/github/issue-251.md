---
kind: issue
number: 251
title: "Getting heads of queues can be more efficient by checking clusterQueue status"
url: "https://github.com/kubernetes-sigs/kueue/issues/251"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2022-05-06T06:30:02Z
updated: 2022-05-13T16:03:50Z
closed: 2022-05-13T16:03:49Z
labels: ["kind/feature"]
milestone: null
assignees: ["kerthcet"]
participants: ["kerthcet"]
mentioned: ["ahg-g"]
issue_type: null
parent: null
sub_issues: []
closed_by: [254]
reactions: 0
comments: 1
---

# Issue #251: Getting heads of queues can be more efficient by checking clusterQueue status

## Description

**What would you like to be added**:
As @ahg-g mentioned here: https://github.com/kubernetes-sigs/kueue/pull/230#discussion_r862511992, we'd like to add status check in `Heads()` to reduce the waste of calculating.

**Why is this needed**:
More efficient.

**Completion requirements**:
After https://github.com/kubernetes-sigs/kueue/pull/230 merged.

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-05-06T06:30:02Z · @kerthcet labels: added `kind/feature`
- 2022-05-06T06:30:27Z · @kerthcet referenced in PR [#230](https://github.com/kubernetes-sigs/kueue/pull/230)

### 2022-05-06T06:31:13Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/251#issuecomment-1119300665)

/assign

- 2022-05-06T06:31:14Z · @k8s-ci-robot assigned @kerthcet
- 2022-05-09T10:19:41Z · @kerthcet referenced in PR [#254](https://github.com/kubernetes-sigs/kueue/pull/254)
- 2022-05-13T16:03:50Z · @k8s-ci-robot closed this (completed)
