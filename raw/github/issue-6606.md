---
kind: issue
number: 6606
title: "Doc: Create Removed FGs page"
url: "https://github.com/kubernetes-sigs/kueue/issues/6606"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-08-18T11:57:57Z
updated: 2025-08-20T08:33:10Z
closed: 2025-08-20T08:33:10Z
labels: ["kind/documentation"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["kannon92", "mbobrovskyi", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [6614]
reactions: 1
comments: 4
---

# Issue #6606: Doc: Create Removed FGs page

## Description

**What would you like to be added**:
I would like to add a dedicated page to maintain removed FGs the same as https://kubernetes.io/docs/reference/command-line-tools-reference/feature-gates-removed/.

**Why is this needed**:
The removed FGs information would be helpful for users who use a bit of older Kueue version.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-08-18T11:57:58Z · @tenzen-y labels: added `kind/feature`

### 2025-08-18T11:58:08Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6606#issuecomment-3196350182)

/remove-kind feature
/kind documentation

- 2025-08-18T11:58:10Z · @k8s-ci-robot labels: added `kind/documentation`; removed `kind/feature`

### 2025-08-18T12:00:03Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6606#issuecomment-3196355873)

We do have one.

https://kueue.sigs.k8s.io/docs/installation/

### 2025-08-18T12:03:08Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6606#issuecomment-3196364802)

> https://kueue.sigs.k8s.io/docs/installation/

That's deprecated list. We do not have removed list.

- 2025-08-19T09:51:09Z · @mbobrovskyi referenced in PR [#6614](https://github.com/kubernetes-sigs/kueue/pull/6614)

### 2025-08-19T09:51:30Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6606#issuecomment-3200046662)

/assign

- 2025-08-19T09:51:32Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-08-20T08:33:10Z · @k8s-ci-robot closed this (completed)
