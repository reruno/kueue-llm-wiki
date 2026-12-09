---
kind: issue
number: 7471
title: "☂️ Fix the most common flakes (wave 1.5)"
url: "https://github.com/kubernetes-sigs/kueue/issues/7471"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-31T08:02:32Z
updated: 2026-10-30T11:34:42Z
closed: 2025-11-14T18:26:14Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mimowo", "tenzen-y"]
mentioned: ["gabesaba", "irvingmg", "mbobrovskyi", "mszadkow", "mwysokin", "pajakd", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 3
comments: 7
---

# Issue #7471: ☂️ Fix the most common flakes (wave 1.5)

## Description

/kind flake

Ordered by my subjective perception:
- [x] https://github.com/kubernetes-sigs/kueue/issues/7390
- [x] https://github.com/kubernetes-sigs/kueue/issues/7457
- [x] https://github.com/kubernetes-sigs/kueue/issues/7462
- [x] https://github.com/kubernetes-sigs/kueue/issues/7470
- [x] https://github.com/kubernetes-sigs/kueue/issues/7004

These seem particularly common. Let me know if you think the list is missing some other common flake.

## Timeline

- 2025-10-31T08:02:33Z · @mimowo labels: added `kind/bug`
- 2025-10-31T08:02:34Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-10-31T08:02:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7471#issuecomment-3471720282)

cc @mwysokin @mbobrovskyi @IrvingMg @mszadkow

### 2025-10-31T08:04:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7471#issuecomment-3471727473)

cc @tenzen-y @gabesaba

### 2025-10-31T09:25:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7471#issuecomment-3472091110)

Hopefully, we might want to fix those before 0.15

### 2025-10-31T09:40:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7471#issuecomment-3472153444)

Yes, I want to prioritize fixing them before releasing too.

### 2025-11-03T15:23:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7471#issuecomment-3481096635)

cc @pajakd if you have some ideas for 4

- 2025-11-12T07:49:52Z · @mimowo referenced in issue [#7004](https://github.com/kubernetes-sigs/kueue/issues/7004)

### 2025-11-14T18:26:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7471#issuecomment-3534018397)

/close
As all known most common flakes from the list as fixed. The remaining less often flakes we can address tracking individually.

- 2025-11-14T18:26:14Z · @k8s-ci-robot closed this (completed)
- 2025-11-14T18:26:15Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7471#issuecomment-3534018780)
- 2026-10-30T11:34:42Z · @mimowo changed the title from "☂️ Fix the most common flakes"
