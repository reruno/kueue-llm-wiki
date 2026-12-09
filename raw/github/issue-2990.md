---
kind: issue
number: 2990
title: "Visibility Test Flake"
url: "https://github.com/kubernetes-sigs/kueue/issues/2990"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2024-09-05T10:04:13Z
updated: 2024-09-05T16:33:59Z
closed: 2024-09-05T16:33:59Z
labels: ["kind/flake", "kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["gabesaba", "mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi", "pbundyra", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2999]
reactions: 0
comments: 2
---

# Issue #2990: Visibility Test Flake

## Description

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2989/pull-kueue-test-e2e-main-1-31/1831630396710719488

```
Summarizing 1 Failure:
  [FAIL] Kueue visibility server when There are pending workloads due to capacity maxed by the admitted job [It] Should allow fetching information about pending workloads in ClusterQueue
  /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/visibility_test.go:186
```

## Timeline

- 2024-09-05T10:04:13Z · @gabesaba labels: added `kind/cleanup`
- 2024-09-05T10:04:44Z · @gabesaba referenced in PR [#2989](https://github.com/kubernetes-sigs/kueue/pull/2989)

### 2024-09-05T10:06:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2990#issuecomment-2331126642)

/kind flake
/cc @PBundyra 
(as the feature owner)
/cc @mbobrovskyi @trasc 
in case you have capacity to look at it

- 2024-09-05T10:06:23Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-09-05T13:40:56Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2990#issuecomment-2331716351)

/assign

- 2024-09-05T13:40:58Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-09-05T15:21:15Z · @mbobrovskyi referenced in PR [#2999](https://github.com/kubernetes-sigs/kueue/pull/2999)
- 2024-09-05T16:33:59Z · @k8s-ci-robot closed this (completed)
