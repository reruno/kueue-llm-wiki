---
kind: issue
number: 7612
title: "Cleanup logging for Job MultiKueue adapter"
url: "https://github.com/kubernetes-sigs/kueue/issues/7612"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-12T11:20:58Z
updated: 2025-11-12T18:43:42Z
closed: 2025-11-12T18:43:42Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["mimowo"]
mentioned: ["ichekrygin", "yaroslava-serdiuk"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7624]
reactions: 1
comments: 1
---

# Issue #7612: Cleanup logging for Job MultiKueue adapter

## Description

**What would you like to be cleaned**:

Cleanup this line (use logger) https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/jobs/job/job_multikueue_adapter.go#L54 instead of printing to console

**Why is this needed**:

To use logging consistently

## Timeline

- 2025-11-12T11:20:59Z · @mimowo labels: added `kind/cleanup`

### 2025-11-12T11:21:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7612#issuecomment-3521437186)

cc @yaroslava-serdiuk @ichekrygin

- 2025-11-12T17:52:07Z · @mbobrovskyi referenced in PR [#7624](https://github.com/kubernetes-sigs/kueue/pull/7624)
- 2025-11-12T18:43:42Z · @k8s-ci-robot closed this (completed)
