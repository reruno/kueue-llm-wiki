---
kind: issue
number: 144
title: "Ceiling not set equal zero, it should mean unlimited"
url: "https://github.com/kubernetes-sigs/kueue/issues/144"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-03-23T22:38:13Z
updated: 2022-03-25T18:05:59Z
closed: 2022-03-25T18:05:59Z
labels: ["kind/bug"]
milestone: null
assignees: ["alculquicondor"]
participants: ["ahg-g", "alculquicondor"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [152]
reactions: 0
comments: 1
---

# Issue #144: Ceiling not set equal zero, it should mean unlimited

## Description

In the API we mention that [no ceiling means unlimited](https://github.com/kubernetes-sigs/kueue/blob/27b05145f94ac528ff92790efc70d62d8c9feafc/api/v1alpha1/clusterqueue_types.go#L250), which is currently not true and the ceiling must be explicitly set.

We need to change the type to a pointer to distinguish between not set and 0.

## Timeline

- 2022-03-23T22:38:13Z · @ahg-g labels: added `kind/bug`
- 2022-03-23T22:40:38Z · @ahg-g referenced in PR [#142](https://github.com/kubernetes-sigs/kueue/pull/142)

### 2022-03-24T18:17:25Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/144#issuecomment-1077912568)

/assign

- 2022-03-24T18:17:26Z · @k8s-ci-robot assigned @alculquicondor
- 2022-03-24T20:16:54Z · @alculquicondor referenced in PR [#152](https://github.com/kubernetes-sigs/kueue/pull/152)
- 2022-03-25T18:05:59Z · @k8s-ci-robot closed this (completed)
