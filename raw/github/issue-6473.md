---
kind: issue
number: 6473
title: "Replace t.Context() with utiltesting.ContextWithLog(t)"
url: "https://github.com/kubernetes-sigs/kueue/issues/6473"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-08-05T14:27:06Z
updated: 2025-08-25T14:13:11Z
closed: 2025-08-25T14:13:11Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["Horiodino"]
participants: ["Horiodino", "tenzen-y"]
mentioned: ["gabesaba", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6657]
reactions: 0
comments: 2
---

# Issue #6473: Replace t.Context() with utiltesting.ContextWithLog(t)

## Description

**What would you like to be cleaned**:

I would like to replace `t.Context()` usage with `utiltesting.ContextWithLog(t)` in UTs.

https://github.com/kubernetes-sigs/kueue/blob/083c7ff7e88cc41fef25756932cf7c239e88962c/pkg/util/testing/context.go#L38-L43

**Why is this needed**:

The usage of `utiltesting.ContextWithLog(t)` allows us logging when we specify `TEST_LOG_LEVEL=8` environment variable.

## Timeline

- 2025-08-05T14:27:07Z · @tenzen-y labels: added `kind/cleanup`

### 2025-08-05T14:27:16Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6473#issuecomment-3155463263)

cc @mimowo @gabesaba

- 2025-08-05T14:30:26Z · @tenzen-y changed the title from "Replace t.Context() with utiltesting."

### 2025-08-22T15:39:18Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6473#issuecomment-3214807568)

/assign

- 2025-08-22T15:39:20Z · @k8s-ci-robot assigned @Horiodino
- 2025-08-23T06:58:12Z · @Horiodino referenced in PR [#6657](https://github.com/kubernetes-sigs/kueue/pull/6657)
- 2025-08-25T14:13:11Z · @k8s-ci-robot closed this (completed)
