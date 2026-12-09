---
kind: issue
number: 2822
title: "[Flaky test] E2e test for visibility fails occasionally"
url: "https://github.com/kubernetes-sigs/kueue/issues/2822"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-08-12T11:37:28Z
updated: 2024-08-13T11:31:05Z
closed: 2024-08-13T11:31:05Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2828]
reactions: 1
comments: 2
---

# Issue #2822: [Flaky test] E2e test for visibility fails occasionally

## Description

/kind flake

**What happened**:

This test failed on unrelated branch: "Kueue visibility server when There are pending workloads due to capacity maxed by the admitted job Should allow fetching information about pending workloads in LocalQueue"

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2815/pull-kueue-test-e2e-main-1-28/1822956531436490752

**What you expected to happen**:

No random failures

**How to reproduce it (as minimally and precisely as possible)**:

Repeat the build on CI

**Anything else we need to know?**:

```
{Timed out after 5.001s.
Expected
    <int>: 0
to equal
    <int>: 1 failed [FAILED] Timed out after 5.001s.
Expected
    <int>: 0
to equal
    <int>: 1
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/visibility_test.go:295 @ 08/12/24 11:29:52.171
}
```

## Timeline

- 2024-08-12T11:37:29Z · @mimowo labels: added `kind/bug`
- 2024-08-12T11:37:31Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-08-12T11:38:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2822#issuecomment-2283738516)

/cc @mbobrovskyi @trasc

### 2024-08-12T11:51:26Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2822#issuecomment-2283761955)

/assign

- 2024-08-12T11:51:27Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-08-13T11:14:13Z · @mbobrovskyi referenced in PR [#2828](https://github.com/kubernetes-sigs/kueue/pull/2828)
- 2024-08-13T11:31:05Z · @k8s-ci-robot closed this (completed)
