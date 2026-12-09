---
kind: issue
number: 6028
title: "Extract iteration over findFlavorForPodSetResource to a new helper function"
url: "https://github.com/kubernetes-sigs/kueue/issues/6028"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-07-18T17:06:05Z
updated: 2025-09-01T16:59:15Z
closed: 2025-09-01T16:59:15Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["olekzabl"]
participants: ["mimowo", "olekzabl"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [6696]
reactions: 0
comments: 1
---

# Issue #6028: Extract iteration over findFlavorForPodSetResource to a new helper function

## Description

**What would you like to be cleaned**:

The findFlavorForPodSetResource is long and the new iteration over PodSets increases indentention and requires helper var flavorUnmatchMessage

**Why is this needed**:

The function is getting hard to read with many nested loops.

See review comment: https://github.com/kubernetes-sigs/kueue/pull/5878#discussion_r2216104567

## Timeline

- 2025-07-18T17:06:07Z · @mimowo labels: added `kind/cleanup`
- 2025-07-18T17:12:17Z · @mimowo referenced in PR [#5878](https://github.com/kubernetes-sigs/kueue/pull/5878)

### 2025-08-28T11:54:13Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6028#issuecomment-3233193691)

/assign

- 2025-08-28T11:54:15Z · @k8s-ci-robot assigned @olekzabl
- 2025-08-29T10:20:04Z · @olekzabl referenced in PR [#6696](https://github.com/kubernetes-sigs/kueue/pull/6696)
- 2025-09-01T16:59:15Z · @k8s-ci-robot closed this (completed)
- 2025-11-12T23:57:40Z · @olekzabl referenced in kubernetes/org issue [#5977](https://github.com/kubernetes/org/issues/5977)
