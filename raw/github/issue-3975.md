---
kind: issue
number: 3975
title: "Document using AppWrappers to manage unsupported types with Kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/3975"
state: closed
state_reason: completed
author: "dgrove-oss"
author_association: MEMBER
created: 2025-01-15T14:24:24Z
updated: 2025-01-16T15:36:36Z
closed: 2025-01-16T15:36:35Z
labels: ["kind/feature"]
milestone: null
assignees: ["dgrove-oss"]
participants: ["dgrove-oss"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [3978]
reactions: 0
comments: 1
---

# Issue #3975: Document using AppWrappers to manage unsupported types with Kueue

## Description

**What would you like to be added**:

Add a page to the running-workloads section of the webpage to document how the AppWrapper integration
can be used to enable Kueue to manage kinds containing PodSpecTemplates that do not yet have full fledged Kueue integrations.

Use LeaderWorkerSets as a concrete example. 

**Why is this needed**:

This will be useful to Kueue users.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ x ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-01-15T14:24:24Z · @dgrove-oss labels: added `kind/feature`

### 2025-01-15T14:24:42Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3975#issuecomment-2593000840)

/assign dgrove-oss

- 2025-01-15T14:24:44Z · @k8s-ci-robot assigned @dgrove-oss
- 2025-01-15T20:21:29Z · @dgrove-oss referenced in PR [#3978](https://github.com/kubernetes-sigs/kueue/pull/3978)
- 2025-01-16T15:36:36Z · @k8s-ci-robot closed this (completed)
