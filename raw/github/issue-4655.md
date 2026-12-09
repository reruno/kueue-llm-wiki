---
kind: issue
number: 4655
title: "Replace context.Background() with testing.TB.Context() in tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/4655"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-03-17T14:45:10Z
updated: 2025-03-24T07:08:34Z
closed: 2025-03-24T07:08:34Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["Horiodino"]
participants: ["Horiodino", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [4754]
reactions: 1
comments: 1
---

# Issue #4655: Replace context.Background() with testing.TB.Context() in tests

## Description

**What would you like to be cleaned**:
Since Go 1.24, it supports `testing.TB.Context()`. We can replace all `context.Background()` usage in tests.

**Why is this needed**:

For better testing and stable context usage.

## Timeline

- 2025-03-17T14:45:10Z · @tenzen-y labels: added `kind/cleanup`
- 2025-03-17T14:45:53Z · @tenzen-y changed the title from "Replace context.Background() with testing.Context() in tests"

### 2025-03-21T14:03:06Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4655#issuecomment-2743465581)

/assign

- 2025-03-21T14:03:08Z · @k8s-ci-robot assigned @Horiodino
- 2025-03-22T14:15:09Z · @Horiodino referenced in PR [#4754](https://github.com/kubernetes-sigs/kueue/pull/4754)
- 2025-03-24T07:08:35Z · @k8s-ci-robot closed this (completed)
