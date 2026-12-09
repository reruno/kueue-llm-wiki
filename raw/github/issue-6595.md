---
kind: issue
number: 6595
title: "Remove unused wlKey parameter from evictWorkload in tas node_failure_controller."
url: "https://github.com/kubernetes-sigs/kueue/issues/6595"
state: closed
state_reason: completed
author: "Horiodino"
author_association: CONTRIBUTOR
created: 2025-08-16T13:07:43Z
updated: 2025-08-18T08:05:17Z
closed: 2025-08-18T08:05:17Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["Horiodino"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [6596]
reactions: 0
comments: 0
---

# Issue #6595: Remove unused wlKey parameter from evictWorkload in tas node_failure_controller.

## Description

**What would you like to be cleaned**:
Remove the unused parameter `wlKey types.NamespacedName` from the `evictWorkload()` in `pkg/controller/tas/node_failure_controller.go`.

**Why is this needed**:
The `wlKey` parameter is currently not used inside the `evictWorkload` function (see https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/tas/node_failure_controller.go#L223). Removing unused parameters improves code readability and avoids confusion.

## Timeline

- 2025-08-16T13:07:44Z · @Horiodino labels: added `kind/cleanup`
- 2025-08-16T13:08:37Z · @Horiodino referenced in PR [#6596](https://github.com/kubernetes-sigs/kueue/pull/6596)
- 2025-08-18T08:05:17Z · @k8s-ci-robot closed this (completed)
