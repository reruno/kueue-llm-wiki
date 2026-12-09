---
kind: issue
number: 817
title: "Using deprecated patchesStrategicMerge in kustomize files"
url: "https://github.com/kubernetes-sigs/kueue/issues/817"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-05-29T14:00:15Z
updated: 2023-06-07T15:58:15Z
closed: 2023-06-07T15:58:15Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["stuton"]
participants: ["alculquicondor", "stuton"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [831]
reactions: 0
comments: 1
---

# Issue #817: Using deprecated patchesStrategicMerge in kustomize files

## Description

**What would you like to be cleaned**:

Use `patches` instead of `patchesStrategicMerge`.

**Why is this needed**:

We are getting this warning when using kustomize:

```
# Warning: 'patchesStrategicMerge' is deprecated. Please use 'patches' instead. Run 'kustomize edit fix' to update your Kustomization automatically.
```

## Timeline

- 2023-05-29T14:00:16Z · @alculquicondor labels: added `kind/cleanup`

### 2023-06-02T13:54:11Z · @stuton commented · [link](https://github.com/kubernetes-sigs/kueue/issues/817#issuecomment-1573779857)

/assign

- 2023-06-02T13:54:12Z · @k8s-ci-robot assigned @stuton
- 2023-06-06T10:13:12Z · @stuton referenced in PR [#830](https://github.com/kubernetes-sigs/kueue/pull/830)
- 2023-06-06T10:57:17Z · @stuton referenced in PR [#831](https://github.com/kubernetes-sigs/kueue/pull/831)
- 2023-06-07T15:58:16Z · @k8s-ci-robot closed this (completed)
