---
kind: issue
number: 563
title: "Use global Kueue context for field indexing"
url: "https://github.com/kubernetes-sigs/kueue/issues/563"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2023-02-14T17:03:40Z
updated: 2023-02-15T14:58:26Z
closed: 2023-02-15T14:58:26Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [571]
reactions: 0
comments: 0
---

# Issue #563: Use global Kueue context for field indexing

## Description

**What would you like to be cleaned**:

Use global Kueue context for field indexing, instead of the context.Background()

**Why is this needed**:

To make sure the indexing is cancelled as soon as the Kueue context is cancelled.
This is a follow up issue for the discussion: https://github.com/kubernetes-sigs/kueue/pull/561#discussion_r1105890071

## Timeline

- 2023-02-14T17:03:40Z · @mimowo labels: added `kind/cleanup`
- 2023-02-14T17:04:14Z · @mimowo referenced in PR [#561](https://github.com/kubernetes-sigs/kueue/pull/561)
- 2023-02-15T08:22:02Z · @mimowo referenced in PR [#571](https://github.com/kubernetes-sigs/kueue/pull/571)
- 2023-02-15T14:58:27Z · @k8s-ci-robot closed this (completed)
