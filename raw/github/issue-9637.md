---
kind: issue
number: 9637
title: "LendingLimit feature-state version tag incorrect in cluster_queue.md"
url: "https://github.com/kubernetes-sigs/kueue/issues/9637"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2026-03-02T18:56:16Z
updated: 2026-03-03T17:13:22Z
closed: 2026-03-03T17:13:22Z
labels: []
milestone: null
assignees: []
participants: ["kannon92"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [9643]
reactions: 0
comments: 1
---

# Issue #9637: LendingLimit feature-state version tag incorrect in cluster_queue.md

## Description

#### Description

The LendingLimit feature was promoted to GA in v0.17, but the documentation in `site/content/en/docs/concepts/cluster_queue.md` (line 361) has an incorrect version tag.

**Current:**
```
{{< feature-state state="stable" for_version="v0.18" >}}
```

**Expected:**
```
{{< feature-state state="stable" for_version="v0.17" >}}
```

/area documentation
/area feature-gates

## Timeline

- 2026-03-02T18:56:19Z · @k8s-ci-robot (bot): @kannon92: The label(s) `area/documentation, area/feature-gates` cannot be applied, because the repository doesn't have them. · [link](https://github.com/kubernetes-sigs/kueue/issues/9637#issuecomment-3986249291)
- 2026-03-02T20:17:01Z · @kannon92 referenced in PR [#9643](https://github.com/kubernetes-sigs/kueue/pull/9643)
- 2026-03-03T17:13:22Z · @k8s-ci-robot closed this (completed)
