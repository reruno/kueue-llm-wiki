---
kind: issue
number: 1150
title: "[RayJob] Update the workload status when suspended"
url: "https://github.com/kubernetes-sigs/kueue/issues/1150"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2023-09-22T03:51:47Z
updated: 2023-10-09T10:27:57Z
closed: 2023-10-09T10:27:57Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["kerthcet"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1156]
reactions: 0
comments: 2
---

# Issue #1150: [RayJob] Update the workload status when suspended

## Description

**What would you like to be added**:

When job(rayjob specifically) is suspended transferred from running, the workload status return from `kubectl get workload -o wide` still marked as `Admitted`, see

```
NAME                      QUEUE     ADMITTED BY       AGE
rayjob-rayjob-low-fb3cd   queue-1   cluster-queue-1   29m
```

Should we update the status synchronously?

**Why is this needed**:

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-09-22T03:51:47Z · @kerthcet labels: added `kind/feature`
- 2023-09-22T07:07:54Z · @kerthcet changed the title from "Update the workload status when suspended"

### 2023-09-22T07:22:10Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1150#issuecomment-1730930400)

I guess this is a bug because batch job is worked as expected.
/remove-kind feature
/kind bug

- 2023-09-22T07:22:12Z · @k8s-ci-robot labels: added `kind/bug`; removed `kind/feature`

### 2023-09-22T09:03:39Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1150#issuecomment-1731072576)

This is somehow related to https://github.com/kubernetes-sigs/kueue/issues/1146

- 2023-09-23T02:00:58Z · @kerthcet referenced in PR [#1156](https://github.com/kubernetes-sigs/kueue/pull/1156)
- 2023-10-09T10:27:57Z · @k8s-ci-robot closed this (completed)
