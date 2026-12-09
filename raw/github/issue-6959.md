---
kind: issue
number: 6959
title: "Replace `WithStrict(strict bool)` with `WithLoose()`"
url: "https://github.com/kubernetes-sigs/kueue/issues/6959"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-09-23T12:20:36Z
updated: 2025-09-24T05:42:18Z
closed: 2025-09-24T05:42:18Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["tenzen-y"]
mentioned: ["mimowo", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6977]
reactions: 0
comments: 1
---

# Issue #6959: Replace `WithStrict(strict bool)` with `WithLoose()`

## Description

**What would you like to be cleaned**:

I would like to replace the following `WithStrict(bool)` with `WithLoose()`

https://github.com/kubernetes-sigs/kueue/blob/2faadda3e0827ef19195bb01d9966a4b7ddcea20/pkg/util/client/client.go#L57-L73

**Why is this needed**:

As I mentioned in https://github.com/kubernetes-sigs/kueue/pull/6842#discussion_r2372127893, the usage will be more simple which could just call `WithLoose()` w/o any argument.

## Timeline

- 2025-09-23T12:20:37Z · @tenzen-y labels: added `kind/cleanup`

### 2025-09-23T12:20:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6959#issuecomment-3323779889)

cc @mszadkow @mimowo

- 2025-09-24T03:45:13Z · @yankay referenced in PR [#6977](https://github.com/kubernetes-sigs/kueue/pull/6977)
- 2025-09-24T05:42:18Z · @k8s-ci-robot closed this (completed)
