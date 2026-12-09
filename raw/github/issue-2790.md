---
kind: issue
number: 2790
title: "[kueuectl] the kueuectl examples don't work as copy-paste"
url: "https://github.com/kubernetes-sigs/kueue/issues/2790"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-08-07T10:42:32Z
updated: 2024-08-08T07:31:28Z
closed: 2024-08-08T07:31:28Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi", "mimowo", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2792]
reactions: 1
comments: 4
---

# Issue #2790: [kueuectl] the kueuectl examples don't work as copy-paste

## Description

**What happened**:

I create a CQ with the command according to help:
```
kubectl-kueue create clusterqueue my-cluster-queue --nominal-quota=alpha:cpu=9;memory=36Gi
```
but it ignores `memory=36Gi` without any warning / error.

This leads to subtle problems as users of `kueuectl` would often not inspect the yaml.

**What you expected to happen**:

I would expect the examples to work as copy-paste.

**How to reproduce it (as minimally and precisely as possible)**:

Run example from `kueuectl create cq --help`

**Anything else we need to know?**:

I think we could consider updating the examples to escape ";",  or consider other delimiter choices which don't require escaping.

## Timeline

- 2024-08-07T10:42:32Z · @mimowo labels: added `kind/bug`

### 2024-08-07T10:42:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2790#issuecomment-2273170237)

/cc @trasc @mbobrovskyi

### 2024-08-07T10:47:57Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2790#issuecomment-2273179038)

@mimowo Try to use quotes:

```bash
kubectl-kueue create clusterqueue my-cluster-queue --nominal-quota="alpha:cpu=9;memory=36Gi"
```

### 2024-08-07T10:49:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2790#issuecomment-2273182238)

> @mimowo Try to use quotes:

This works, it would be great to adjust the help examples accordingly

### 2024-08-07T10:51:35Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2790#issuecomment-2273184946)

/assign

- 2024-08-07T10:51:37Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-08-07T10:59:41Z · @mimowo changed the title from "[kueuectl] the kueuectl examples don't work as they require escaping of \";\""
- 2024-08-07T11:43:23Z · @mbobrovskyi referenced in PR [#2792](https://github.com/kubernetes-sigs/kueue/pull/2792)
- 2024-08-08T07:31:28Z · @k8s-ci-robot closed this (completed)
