---
kind: issue
number: 2398
title: "Flaky integration tests for jobset controller"
url: "https://github.com/kubernetes-sigs/kueue/issues/2398"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2024-06-11T12:28:36Z
updated: 2024-06-13T12:12:11Z
closed: 2024-06-13T12:12:11Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mszadkow"]
participants: ["mszadkow", "PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2406]
reactions: 0
comments: 2
---

# Issue #2398: Flaky integration tests for jobset controller

## Description

**What happened**:
The integration test failed

**What you expected to happen**:
Not to fail

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2363/pull-kueue-test-integration-main/1800218473264058368

**Anything else we need to know?**:

**Environment**:

## Timeline

- 2024-06-11T12:28:36Z · @PBundyra labels: added `kind/bug`

### 2024-06-11T12:29:14Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2398#issuecomment-2160638903)

/kind flake

- 2024-06-11T12:29:17Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-06-12T06:28:55Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2398#issuecomment-2162204441)

/assign

- 2024-06-12T06:28:56Z · @k8s-ci-robot assigned @mszadkow
- 2024-06-12T17:08:14Z · @mszadkow referenced in PR [#2406](https://github.com/kubernetes-sigs/kueue/pull/2406)
- 2024-06-13T12:12:11Z · @k8s-ci-robot closed this (completed)
