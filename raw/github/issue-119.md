---
kind: issue
number: 119
title: "Handle Pod overhead added during pod admission"
url: "https://github.com/kubernetes-sigs/kueue/issues/119"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-03-15T13:20:20Z
updated: 2022-04-27T18:10:12Z
closed: 2022-04-27T18:10:12Z
labels: ["kind/feature", "kind/productionization"]
milestone: null
assignees: ["kerthcet"]
participants: ["ahg-g", "alculquicondor", "kerthcet"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [191]
reactions: 0
comments: 1
---

# Issue #119: Handle Pod overhead added during pod admission

## Description

**What would you like to be added**:

[Pod overhead](https://kubernetes.io/docs/concepts/scheduling-eviction/pod-overhead/) is currently counted for workloads https://github.com/kubernetes-sigs/kueue/blob/79bde692164610b6fbf67fe1aeb2231e222ab799/pkg/workload/workload.go#L91-L101

However, the Pod overhead is usually added during Pod creation based on the Runtime class. We should handle this.

**Why is this needed**:

The calculations might not be accurate, depending on the Runtime class.

## Timeline

- 2022-03-15T13:20:20Z · @alculquicondor labels: added `kind/feature`

### 2022-03-17T10:26:33Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/119#issuecomment-1070762077)

/assign

- 2022-03-17T10:26:34Z · @k8s-ci-robot assigned @kerthcet
- 2022-04-08T15:59:45Z · @kerthcet referenced in PR [#191](https://github.com/kubernetes-sigs/kueue/pull/191)
- 2022-04-13T02:15:11Z · @ahg-g labels: added `kind/productionization`
- 2022-04-15T14:38:25Z · @ahg-g referenced in issue [#222](https://github.com/kubernetes-sigs/kueue/issues/222)
- 2022-04-27T18:10:12Z · @k8s-ci-robot closed this (completed)
