---
kind: issue
number: 812
title: "Samples folder is hard to find and not a common place to look for examples."
url: "https://github.com/kubernetes-sigs/kueue/issues/812"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2023-05-25T18:21:07Z
updated: 2023-05-26T15:08:54Z
closed: 2023-05-26T15:08:54Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["alculquicondor", "kannon92"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [814]
reactions: 0
comments: 2
---

# Issue #812: Samples folder is hard to find and not a common place to look for examples.

## Description

**What would you like to be cleaned**:

We should move config/samples/* to a top level directory.  I'm unclear if we have code/docs that reference this so I want this as a separate issue from where it was brought up.  

**Why is this needed**:

https://github.com/kubernetes-sigs/kueue/pull/778#discussion_r1195871208

As this project matures I think we should start putting example integrations in an examples directory so people can glance quickly and see how to use other workloads.

## Timeline

- 2023-05-25T18:21:07Z · @kannon92 labels: added `kind/cleanup`
- 2023-05-25T18:21:38Z · @kannon92 referenced in PR [#778](https://github.com/kubernetes-sigs/kueue/pull/778)

### 2023-05-25T18:54:29Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/812#issuecomment-1563366320)

+1

### 2023-05-25T18:55:15Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/812#issuecomment-1563367160)

We can update the links where needed, but I don't think the docs link to them. They have their own inline examples.

- 2023-05-26T00:19:05Z · @kannon92 referenced in PR [#814](https://github.com/kubernetes-sigs/kueue/pull/814)
- 2023-05-26T15:08:54Z · @k8s-ci-robot closed this (completed)
