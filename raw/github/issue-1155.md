---
kind: issue
number: 1155
title: "[Ray] Update Go Module version"
url: "https://github.com/kubernetes-sigs/kueue/issues/1155"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2023-09-22T23:16:55Z
updated: 2023-10-20T10:55:40Z
closed: 2023-10-20T10:55:40Z
labels: ["kind/feature"]
milestone: null
assignees: ["lowang-bh"]
participants: ["kerthcet", "lowang-bh", "tenzen-y"]
mentioned: ["lowang-bh", "tenzen-y", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1231]
reactions: 0
comments: 5
---

# Issue #1155: [Ray] Update Go Module version

## Description

**What would you like to be added**:
We should upgrade go module version for kuberay.

**Why is this needed**:
Our version is outdated. However, the dependabot could not update the version.

https://github.com/kubernetes-sigs/kueue/blob/f9273bef71e136c0eed659ae19fce178512a6f6a/go.mod#L16
https://github.com/ray-project/kuberay/releases/tag/v0.6.0

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-09-22T23:16:55Z · @tenzen-y labels: added `kind/feature`

### 2023-09-22T23:17:25Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1155#issuecomment-1732119548)

@trasc Could you take this one?

### 2023-09-23T13:40:11Z · @lowang-bh commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1155#issuecomment-1732320979)

Hi @tenzen-y  Could I take it?

/assign

- 2023-09-23T13:40:12Z · @k8s-ci-robot assigned @lowang-bh

### 2023-09-25T07:39:26Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1155#issuecomment-1733091169)

> Hi @tenzen-y Could I take it?
> 
> /assign

Sure.

### 2023-10-18T06:31:49Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1155#issuecomment-1767761083)

@lowang-bh are you still working on this?

- 2023-10-20T07:07:36Z · @lowang-bh referenced in PR [#1231](https://github.com/kubernetes-sigs/kueue/pull/1231)

### 2023-10-20T07:09:48Z · @lowang-bh commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1155#issuecomment-1772202102)

> @lowang-bh are you still working on this?

Done in PR #1231

- 2023-10-20T10:55:40Z · @k8s-ci-robot closed this (completed)
