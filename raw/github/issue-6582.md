---
kind: issue
number: 6582
title: "Plans to GA ConfigurableResourceTransformation"
url: "https://github.com/kubernetes-sigs/kueue/issues/6582"
state: closed
state_reason: completed
author: sohankunkerkar
author_association: MEMBER
created: 2025-08-14T16:56:50Z
updated: 2025-09-12T18:50:09Z
closed: 2025-09-12T18:50:09Z
labels: []
milestone: null
assignees: []
participants: ["kannon92", "mimowo", "sohankunkerkar", "tenzen-y"]
mentioned: ["kannon92"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6599]
reactions: 0
comments: 4
---

# Issue #6582: Plans to GA ConfigurableResourceTransformation

## Description

#### Background

The resource transformation feature (`ConfigurableResourceTransformation`) is currently in beta but enabled by default.

#### Problem

The OpenShift Kueue Operator wants to expose this feature to users, but our operator APIs are GA (`v1`). We cannot include `v1beta1` APIs in our GA operator due to stability concerns.

#### Questions

1. **Is there a timeline for graduating the resource transformation API from `v1beta1` to `v1`?**
2. **Are any breaking changes planned before GA?**
3. **What are the blockers (if any) preventing graduation?**

#### Use Case

Once the resource transformation API graduates to `v1`, we can include it as-is in the downstream operator. Until then, we'd need to copy the types locally, which creates maintenance overhead.

Any insights on the graduation timeline would be greatly appreciated!

## Timeline

### 2025-08-14T16:57:03Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6582#issuecomment-3189186372)

cc @kannon92

- 2025-08-14T16:58:30Z · @sohankunkerkar referenced in openshift/kueue-operator PR [#528](https://github.com/openshift/kueue-operator/pull/528)

### 2025-08-14T17:03:19Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6582#issuecomment-3189204835)

I think this is really a duplicate of #3476.

But I am not entirely sure on your ask.

ConfigurableResourceTransformation can GA as a feature but we have not yet planned the promotion of all the APIs to V1.

So we can graduate this feature to GA but I think the config API would still be v1beta1 for the forseeable future until #3476 is planned and committed.

I also don't know if we have considered promoting the config API to V1. That I think is a separate discussion from the kueue APIs.

### 2025-08-14T17:56:54Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6582#issuecomment-3189388425)

As @kannon92 described, at this moment, we can not graduate an entire Configuration API. But, we can graduate the FG to GA.

FG graduation is acceptable for v0.14.

- 2025-08-18T09:59:30Z · @mbobrovskyi referenced in PR [#6599](https://github.com/kubernetes-sigs/kueue/pull/6599)

### 2025-09-02T10:58:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6582#issuecomment-3244833421)

I don't see this as a blocker, but opened a documentation issue: https://github.com/kubernetes-sigs/kueue/issues/6704 I think would be useful to have

- 2025-09-12T18:50:09Z · @k8s-ci-robot closed this (completed)
