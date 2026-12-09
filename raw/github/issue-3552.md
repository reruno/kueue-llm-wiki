---
kind: issue
number: 3552
title: "Allow mutating queue name in Deployment Webhook."
url: "https://github.com/kubernetes-sigs/kueue/issues/3552"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-11-15T17:32:49Z
updated: 2024-11-25T09:50:57Z
closed: 2024-11-25T09:50:57Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["mbobrovskyi"]
mentioned: ["mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3528]
reactions: 0
comments: 1
---

# Issue #3552: Allow mutating queue name in Deployment Webhook.

## Description

**What would you like to be added**:
Allow mutating queue name in Deployment Webhook.

**Why is this needed**:
Currently we can't change queue name even if all pods suspended.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-11-15T17:32:49Z · @mbobrovskyi labels: added `kind/feature`

### 2024-11-15T17:33:12Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3552#issuecomment-2479534616)

cc: @mimowo

- 2024-11-15T17:33:52Z · @mbobrovskyi referenced in PR [#3528](https://github.com/kubernetes-sigs/kueue/pull/3528)
- 2024-11-25T09:50:57Z · @k8s-ci-robot closed this (completed)
- 2026-10-29T10:48:01Z · @mbobrovskyi referenced in issue [#17963](https://github.com/kubernetes-sigs/kueue/issues/17963)
