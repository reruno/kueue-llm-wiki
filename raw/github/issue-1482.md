---
kind: issue
number: 1482
title: "Flaky test e2e test for pending workloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/1482"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2023-12-18T15:35:50Z
updated: 2023-12-19T17:20:18Z
closed: 2023-12-19T17:20:18Z
labels: ["kind/flake"]
milestone: null
assignees: ["mimowo"]
participants: ["mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1495]
reactions: 0
comments: 6
---

# Issue #1482: Flaky test e2e test for pending workloads

## Description

This test is flaky: "Kueue visibility server when There are pending workloads due to capacity maxed by the admitted job Should allow fetching information about position of pending workloads in ClusterQueue"

Example failure: https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1397/pull-kueue-test-e2e-main-1-27/1736767429989634048

## Timeline

### 2023-12-18T15:41:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1482#issuecomment-1860848723)

/kind flaky

- 2023-12-18T15:42:01Z · @k8s-ci-robot (bot): @tenzen-y: The label(s) `kind/flaky` cannot be applied, because the repository doesn't have them. · [link](https://github.com/kubernetes-sigs/kueue/issues/1482#issuecomment-1860848872)

### 2023-12-18T15:42:45Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1482#issuecomment-1860850893)

/kind flake

- 2023-12-18T15:42:47Z · @k8s-ci-robot labels: added `kind/flake`

### 2023-12-19T09:58:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1482#issuecomment-1862453773)

/assign
I have a reproducible scenario by looping the test, going to investigate.

- 2023-12-19T09:58:03Z · @k8s-ci-robot assigned @mimowo

### 2023-12-19T10:20:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1482#issuecomment-1862490119)

The issue is that there are two competing jobs `test-job-1` and `job-lq-a-high-prio`, both with priority high. So, occasionally workload for `job-lq-a-high-prio` is admitted first. This can be seen in the logs in the namespace `e2e-bgmdh` for workloads `job-lq-a-high-prio-56f58` (got admitted), and `job-test-job-1-c3094` (remains pending).

 We can prevent this by adding a step to wait for `test-job-1` to be admitted. Will open the PR.

- 2023-12-19T10:50:08Z · @mimowo referenced in PR [#1495](https://github.com/kubernetes-sigs/kueue/pull/1495)

### 2023-12-19T17:14:52Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1482#issuecomment-1863180987)

> The issue is that there are two competing jobs `test-job-1` and `job-lq-a-high-prio`, both with priority high. So, occasionally workload for `job-lq-a-high-prio` is admitted first. This can be seen in the logs in the namespace `e2e-bgmdh` for workloads `job-lq-a-high-prio-56f58` (got admitted), and `job-test-job-1-c3094` (remains pending).
> 
> We can prevent this by adding a step to wait for `test-job-1` to be admitted. Will open the PR.

Thank you for the clarifications.

- 2023-12-19T17:20:18Z · @k8s-ci-robot closed this (completed)
