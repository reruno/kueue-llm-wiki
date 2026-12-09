---
kind: issue
number: 4470
title: "Upgrade controller-runtime to v0.20.x"
url: "https://github.com/kubernetes-sigs/kueue/issues/4470"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-03-03T21:10:29Z
updated: 2025-03-25T14:02:51Z
closed: 2025-03-25T14:02:51Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow", "tenzen-y"]
mentioned: ["mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4787]
reactions: 1
comments: 2
---

# Issue #4470: Upgrade controller-runtime to v0.20.x

## Description

**What would you like to be cleaned**:
Once blocker dependencies (https://github.com/ray-project/kuberay/pull/3004) are fixed and released, we want to upgrade the controller-runtime version to v0.20.x.

**Why is this needed**:
Stabilize projects and dependencies.

## Timeline

- 2025-03-03T21:10:29Z · @tenzen-y labels: added `kind/cleanup`

### 2025-03-04T07:44:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4470#issuecomment-2696505008)

cc @mszadkow 
who is already preparing the ground for it with the kuberay upgrades.

### 2025-03-04T19:34:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4470#issuecomment-2698709444)

> cc [@mszadkow](https://github.com/mszadkow) who is already preparing the ground for it with the kuberay upgrades.

Thanks for working on this. I assign this to @mszadkow 
/assign @mszadkow

- 2025-03-04T19:34:07Z · @k8s-ci-robot assigned @mszadkow
- 2025-03-25T12:32:15Z · @mbobrovskyi referenced in PR [#4784](https://github.com/kubernetes-sigs/kueue/pull/4784)
- 2025-03-25T13:39:52Z · @mbobrovskyi referenced in PR [#4787](https://github.com/kubernetes-sigs/kueue/pull/4787)
- 2025-03-25T14:02:51Z · @k8s-ci-robot closed this (completed)
