---
kind: issue
number: 7870
title: "MultiKueue: restrict access to the kueue-system namespace for ClusterProfiles"
url: "https://github.com/kubernetes-sigs/kueue/issues/7870"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-25T07:29:11Z
updated: 2025-11-27T10:34:22Z
closed: 2025-11-27T10:34:22Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow"]
mentioned: ["hdp617", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7931]
reactions: 0
comments: 1
---

# Issue #7870: MultiKueue: restrict access to the kueue-system namespace for ClusterProfiles

## Description

**What would you like to be cleaned**:

Restrict access to only the kueue-system namespace for ClusterProfiles, following https://github.com/kubernetes-sigs/kueue/pull/7188

**Why is this needed**:

To follow the principle of least privilege. Only access to kueue-system is required for the feature currently.

## Timeline

- 2025-11-25T07:29:12Z · @mimowo labels: added `kind/cleanup`

### 2025-11-25T07:30:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7870#issuecomment-3574111751)

/assign @mszadkow 
who is already working on the PR: https://github.com/kubernetes-sigs/kueue/pull/7843
cc @hdp617

- 2025-11-25T07:30:10Z · @k8s-ci-robot assigned @mszadkow
- 2025-11-25T07:52:00Z · @mszadkow referenced in PR [#7843](https://github.com/kubernetes-sigs/kueue/pull/7843)
- 2025-11-27T07:36:51Z · @mimowo referenced in PR [#7931](https://github.com/kubernetes-sigs/kueue/pull/7931)
- 2025-11-27T09:47:16Z · @mimowo referenced in issue [#7942](https://github.com/kubernetes-sigs/kueue/issues/7942)
- 2025-11-27T10:34:22Z · @k8s-ci-robot closed this (completed)
