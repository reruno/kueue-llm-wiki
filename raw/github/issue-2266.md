---
kind: issue
number: 2266
title: "List resource prefixes to ignore in Kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/2266"
state: closed
state_reason: completed
author: pajakd
author_association: MEMBER
created: 2024-05-23T13:39:51Z
updated: 2024-05-24T17:11:12Z
closed: 2024-05-24T17:11:12Z
labels: ["kind/feature"]
milestone: null
assignees: ["pajakd"]
participants: ["pajakd"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2267]
reactions: 0
comments: 1
---

# Issue #2266: List resource prefixes to ignore in Kueue

## Description

**What would you like to be added**:
An ability to ignore certain resource names.

**Why is this needed**:
Currently in Kueue, all the resources that are requested by pods should be provided by Cluster Queue. In case of some custom resources that are not present in Cluster Queue but are present in pods this leads to an error.

**Completion requirements**:
An ability to provide (via API) a list of resource prefixes. Ignore resources with such prefixes when processing pod requirements. 

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-05-23T13:39:51Z · @pajakd labels: added `kind/feature`

### 2024-05-23T13:39:59Z · @pajakd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2266#issuecomment-2127137101)

/assign

- 2024-05-23T13:40:00Z · @k8s-ci-robot assigned @pajakd
- 2024-05-23T13:51:22Z · @pajakd referenced in PR [#2267](https://github.com/kubernetes-sigs/kueue/pull/2267)
- 2024-05-24T17:11:13Z · @k8s-ci-robot closed this (completed)
- 2024-05-30T02:25:54Z · @tenzen-y referenced in PR [#2328](https://github.com/kubernetes-sigs/kueue/pull/2328)
