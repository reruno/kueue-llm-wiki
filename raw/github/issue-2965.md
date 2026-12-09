---
kind: issue
number: 2965
title: "False Positive Unused golangci-lint"
url: "https://github.com/kubernetes-sigs/kueue/issues/2965"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2024-09-03T08:36:53Z
updated: 2024-09-16T09:05:16Z
closed: 2024-09-16T09:05:16Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["gabesaba", "mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2967]
reactions: 0
comments: 3
---

# Issue #2965: False Positive Unused golangci-lint

## Description

**What would you like to be cleaned**:
The linter yielded several false-positive unused for the file `pkg/hierarchy/cohort.go` in #2939. As a short-term workaround, I added a rule in `.golangci.yaml`

## Timeline

- 2024-09-03T08:36:53Z · @gabesaba labels: added `kind/cleanup`
- 2024-09-03T08:38:17Z · @gabesaba referenced in PR [#2939](https://github.com/kubernetes-sigs/kueue/pull/2939)

### 2024-09-03T10:15:16Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2965#issuecomment-2326141616)

/assign

- 2024-09-03T10:15:18Z · @k8s-ci-robot assigned @mbobrovskyi

### 2024-09-03T10:15:20Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2965#issuecomment-2326141738)

How did you catch it? From my side it works fine.

- 2024-09-03T10:21:08Z · @mbobrovskyi referenced in PR [#2967](https://github.com/kubernetes-sigs/kueue/pull/2967)

### 2024-09-03T10:24:51Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2965#issuecomment-2326159682)

Looks like I found.

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2939/pull-kueue-verify-main/1829519586400145408

- 2024-09-16T09:05:16Z · @k8s-ci-robot closed this (completed)
