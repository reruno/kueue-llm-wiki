---
kind: issue
number: 3535
title: "[MultiKueue] Improve docs to link Multi-Cluster per CRD from Setup MultiKueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/3535"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-11-14T13:18:21Z
updated: 2024-11-22T08:21:31Z
closed: 2024-11-18T08:36:55Z
labels: ["kind/documentation"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow", "tenzen-y"]
mentioned: ["mbobrovskyi", "mszadkow", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3545]
reactions: 1
comments: 2
---

# Issue #3535: [MultiKueue] Improve docs to link Multi-Cluster per CRD from Setup MultiKueue

## Description

**What would you like to be added**:

Link https://kueue.sigs.k8s.io/docs/tasks/run/multikueue/ from https://kueue.sigs.k8s.io/docs/tasks/manage/setup_multikueue/#in-the-manager-cluster.

In this section I think we can drop the JobSet installation and Kubeflow istallation and just say something like:
"for installation of CRDs compatible with MultiKueue please refer to the dedicated pages here".

**Why is this needed**:

To improve chances that users who go through "Setup MultiKueue" and want to use MPIJob or Kubeflow visit the dedicated pages.

This was the source of confusion here: https://kubernetes.slack.com/archives/C032ZE66A2X/p1731582793720509

## Timeline

- 2024-11-14T13:18:21Z · @mimowo labels: added `kind/feature`

### 2024-11-14T13:18:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3535#issuecomment-2476337920)

/assign @mszadkow 
cc @mbobrovskyi @tenzen-y

- 2024-11-14T13:18:38Z · @k8s-ci-robot assigned @mszadkow
- 2024-11-15T12:42:43Z · @mszadkow referenced in PR [#3545](https://github.com/kubernetes-sigs/kueue/pull/3545)
- 2024-11-18T08:36:55Z · @k8s-ci-robot closed this (completed)

### 2024-11-22T08:21:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3535#issuecomment-2493149062)

/kind documentation
/remove-kind feature

- 2024-11-22T08:21:31Z · @k8s-ci-robot labels: added `kind/documentation`; removed `kind/feature`
