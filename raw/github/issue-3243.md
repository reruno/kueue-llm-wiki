---
kind: issue
number: 3243
title: "[kjobctl] Publish a dedicated image to run kjobctl slurm init container"
url: "https://github.com/kubernetes-sigs/kueue/issues/3243"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-10-16T07:04:16Z
updated: 2024-12-03T13:56:31Z
closed: 2024-12-03T13:56:29Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 3
---

# Issue #3243: [kjobctl] Publish a dedicated image to run kjobctl slurm init container

## Description

**What would you like to be added**:

To simplify the development of the slurm support in kjobctl. Also, not to use outdated images.
The new image could be generic for kjobctl , or specific for the slurm support (maybe `kjobctl-slurm`), to be discussed.

This is related also to https://github.com/kubernetes-sigs/kueue/issues/2778.

**Why is this needed**:

The discussion [here](https://github.com/kubernetes-sigs/kueue/pull/3072#discussion_r1800756917). 
The available images in registry.k8s.io (see https://explore.ggcr.dev/?repo=registry.k8s.io) are very limited in tooling, or old. We could not find a new image which would have: `bash` and `nslookup` (with `bind-tools`).

## Timeline

- 2024-10-16T07:04:16Z · @mimowo labels: added `kind/feature`
- 2024-10-16T07:04:44Z · @mimowo referenced in PR [#3072](https://github.com/kubernetes-sigs/kueue/pull/3072)

### 2024-10-21T03:18:15Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3243#issuecomment-2425475755)

/assign

- 2024-10-21T03:18:16Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-10-21T05:33:48Z · @mbobrovskyi referenced in PR [#3269](https://github.com/kubernetes-sigs/kueue/pull/3269)

### 2024-12-03T13:56:24Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3243#issuecomment-2514630280)

/close

Due to moved to separate repo https://github.com/kubernetes-sigs/kjob/issues/6.

- 2024-12-03T13:56:29Z · @k8s-ci-robot closed this (completed)
- 2024-12-03T13:56:30Z · @k8s-ci-robot (bot): @mbobrovskyi: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3243#issuecomment-2514630491)
