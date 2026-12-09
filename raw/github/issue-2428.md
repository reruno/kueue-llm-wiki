---
kind: issue
number: 2428
title: "Flaky e2e test for JobSet"
url: "https://github.com/kubernetes-sigs/kueue/issues/2428"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2024-06-17T21:45:53Z
updated: 2024-06-21T17:43:03Z
closed: 2024-06-21T17:43:03Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2456]
reactions: 0
comments: 1
---

# Issue #2428: Flaky e2e test for JobSet

## Description

/kind flake

**What happened**:
Flaky test for JobSet "JobSet when Creating a JobSet Should run a jobSet if admitted"

**What you expected to happen**:
No failure

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2408/pull-kueue-test-e2e-main-1-28/1802723422271180800

## Timeline

- 2024-06-17T21:45:53Z · @PBundyra labels: added `kind/bug`
- 2024-06-17T21:45:56Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-06-20T07:19:02Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2428#issuecomment-2179986864)

/assign

- 2024-06-20T07:19:04Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-06-20T12:27:00Z · @mbobrovskyi referenced in PR [#2456](https://github.com/kubernetes-sigs/kueue/pull/2456)
- 2024-06-21T17:43:03Z · @k8s-ci-robot closed this (completed)
