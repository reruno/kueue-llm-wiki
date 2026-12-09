---
kind: issue
number: 2709
title: "Update Kubeflow image tag"
url: "https://github.com/kubernetes-sigs/kueue/issues/2709"
state: closed
state_reason: completed
author: mszadkow
author_association: MEMBER
created: 2024-07-29T07:34:44Z
updated: 2024-09-26T15:48:43Z
closed: 2024-09-26T15:48:40Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mszadkow"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 3
---

# Issue #2709: Update Kubeflow image tag

## Description

**What would you like to be cleaned**:

Kubeflow image tag in the current form is based on the manual lookup, because the tag doesn't match semantic version.
``` shell
export KUBEFLOW_IMAGE=kubeflow/training-operator:v1-855e096
```
This requires a manual intervention in multiple places if Kubeflow version has changed.

**Why is this needed**:

That could be updated and automated whenever Kubeflow release process starts include the semantic versioning image tags - https://github.com/kubeflow/training-operator/issues/2155

## Timeline

- 2024-07-29T07:34:44Z · @mszadkow labels: added `kind/cleanup`

### 2024-07-29T07:43:31Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2709#issuecomment-2255232515)

Requested here: https://github.com/kubernetes-sigs/kueue/pull/2626#discussion_r1690920760
The PR is not merged yet

- 2024-07-29T07:44:13Z · @mszadkow referenced in PR [#2626](https://github.com/kubernetes-sigs/kueue/pull/2626)

### 2024-09-26T15:48:35Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2709#issuecomment-2377341694)

/close 

Due to we already fixed it on https://github.com/kubernetes-sigs/kueue/pull/2880.

- 2024-09-26T15:48:40Z · @k8s-ci-robot closed this (completed)
- 2024-09-26T15:48:41Z · @k8s-ci-robot (bot): @mbobrovskyi: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2709#issuecomment-2377341882)
