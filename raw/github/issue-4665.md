---
kind: issue
number: 4665
title: "TAS KubeRay: Strengthen the assert on the number of scheduled Pods"
url: "https://github.com/kubernetes-sigs/kueue/issues/4665"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-03-18T08:06:16Z
updated: 2025-03-21T09:10:41Z
closed: 2025-03-21T09:10:41Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow"]
mentioned: ["mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4705]
reactions: 0
comments: 2
---

# Issue #4665: TAS KubeRay: Strengthen the assert on the number of scheduled Pods

## Description

**What would you like to be cleaned**:

Strengthen the assert on the number of scheduled Pods after moving to KubeRay 1.3.1.

https://github.com/kubernetes-sigs/kueue/pull/4620/files#diff-7396e17677ba9505b4f650f9b7aada9d3833aa188e6e4a0869dc81164190fbd9R202

See also discussion in https://github.com/kubernetes-sigs/kueue/issues/4508#issuecomment-2724257298
to see why we relaxed the check.

**Why is this needed**:

To make sure all KubeRay pods are getting scheduled.

## Timeline

- 2025-03-18T08:06:16Z · @mimowo labels: added `kind/cleanup`

### 2025-03-18T08:06:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4665#issuecomment-2732034308)

cc @mszadkow

### 2025-03-20T09:55:17Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4665#issuecomment-2739791201)

/assign

- 2025-03-20T09:55:19Z · @k8s-ci-robot assigned @mszadkow
- 2025-03-20T10:27:30Z · @mszadkow referenced in PR [#4705](https://github.com/kubernetes-sigs/kueue/pull/4705)
- 2025-03-21T09:10:41Z · @k8s-ci-robot closed this (completed)
