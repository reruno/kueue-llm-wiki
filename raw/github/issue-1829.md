---
kind: issue
number: 1829
title: "Flaky integration test \"RayCluster Job controller interacting with scheduler Should schedule jobs as they fit in their ClusterQueue\""
url: "https://github.com/kubernetes-sigs/kueue/issues/1829"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-03-13T09:29:01Z
updated: 2024-03-15T17:32:26Z
closed: 2024-03-15T17:32:26Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mimowo", "tenzen-y"]
mentioned: ["andrewsykim", "vicentefb"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1853]
reactions: 0
comments: 2
---

# Issue #1829: Flaky integration test "RayCluster Job controller interacting with scheduler Should schedule jobs as they fit in their ClusterQueue"

## Description

/kind flake

**What happened**:

The test failed: https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1827/pull-kueue-test-integration-main/1767837105611870208.

**What you expected to happen**:

The test should pass consistently.

**How to reproduce it (as minimally and precisely as possible)**:

Not sure, probably repeat the test.

**Anything else we need to know?**:

It failed on PR not related to this test. Passed after retry.

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-03-13T09:29:01Z · @mimowo labels: added `kind/bug`
- 2024-03-13T09:29:04Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-03-13T10:55:10Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1829#issuecomment-1994105759)

cc @andrewsykim @vicentefb

### 2024-03-14T16:30:48Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1829#issuecomment-1997858599)

This happened: https://github.com/kubernetes-sigs/kueue/pull/1838

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1838/pull-kueue-test-integration-main/1768311737443946496

- 2024-03-14T16:31:22Z · @tenzen-y referenced in PR [#1838](https://github.com/kubernetes-sigs/kueue/pull/1838)
- 2024-03-14T17:36:26Z · @tenzen-y referenced in issue [#1844](https://github.com/kubernetes-sigs/kueue/issues/1844)
- 2024-03-15T17:12:33Z · @vicentefb referenced in PR [#1853](https://github.com/kubernetes-sigs/kueue/pull/1853)
- 2024-03-15T17:32:26Z · @k8s-ci-robot closed this (completed)
