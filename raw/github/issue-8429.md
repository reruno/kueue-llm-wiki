---
kind: issue
number: 8429
title: "Performance tests are not repeatable because ResourceFlavors are not cleaned up."
url: "https://github.com/kubernetes-sigs/kueue/issues/8429"
state: closed
state_reason: completed
author: taehwoi
author_association: CONTRIBUTOR
created: 2025-12-30T06:33:05Z
updated: 2025-12-30T08:38:36Z
closed: 2025-12-30T08:38:36Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["taehwoi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [8430]
reactions: 0
comments: 0
---

# Issue #8429: Performance tests are not repeatable because ResourceFlavors are not cleaned up.

## Description

**Which test is flaking?**:

```make run-performance-scheduler``` and their likes.
**First observed in** (PR or commit, if known):

**Link to failed CI job or steps to reproduce locally**:

**Failure message or logs**:
```
2025-12-30T15:30:06.973824+09:00        ERROR   Run generator   runner/main.go:351      generating      {"error": "resourceflavors.kueue.x-k8s.io \"rf\" already exists"}
```

**Anything else we need to know?**:
```CleanUp``` does not remove ResourceFlavor because ```CleanupLabel``` is added to nodeLabels, not metadata.Labels.

Will open a PR addressing this.

## Timeline

- 2025-12-30T06:33:06Z · @taehwoi labels: added `kind/bug`, `kind/flake`
- 2025-12-30T06:41:09Z · @taehwoi referenced in PR [#8430](https://github.com/kubernetes-sigs/kueue/pull/8430)
- 2025-12-30T08:38:36Z · @k8s-ci-robot closed this (completed)
