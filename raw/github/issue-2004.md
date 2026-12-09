---
kind: issue
number: 2004
title: "Use k8s v1.30.0"
url: "https://github.com/kubernetes-sigs/kueue/issues/2004"
state: closed
state_reason: completed
author: trasc
author_association: MEMBER
created: 2024-04-18T05:21:52Z
updated: 2024-05-29T14:13:45Z
closed: 2024-05-29T14:13:44Z
labels: ["kind/feature"]
milestone: null
assignees: ["trasc"]
participants: ["kannon92", "tenzen-y", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2005]
reactions: 0
comments: 6
---

# Issue #2004: Use k8s v1.30.0

## Description

**What would you like to be added**:

Use k8s v1.30.0

**Why is this needed**:

- Stay up to date with k/k
- Make use of the `batch.Job`  `spec.managedBy` field in MultiKueue

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-04-18T05:21:52Z · @trasc labels: added `kind/feature`

### 2024-04-18T05:22:00Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2004#issuecomment-2063022709)

/assign

- 2024-04-18T05:22:02Z · @k8s-ci-robot assigned @trasc
- 2024-04-18T06:31:00Z · @trasc referenced in PR [#2005](https://github.com/kubernetes-sigs/kueue/pull/2005)

### 2024-04-18T06:32:36Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2004#issuecomment-2063099079)

We should hold this and #2005 until k8s 1.30.0 is supported by controller-runtime and envtest.

### 2024-04-18T13:15:52Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2004#issuecomment-2063844552)

And probably kind needs to be released with 1.30.

https://hub.docker.com/r/kindest/node/tags

- 2024-04-24T15:44:37Z · @tenzen-y referenced in issue [#2029](https://github.com/kubernetes-sigs/kueue/issues/2029)
- 2024-04-24T16:12:48Z · @tenzen-y referenced in PR [#2054](https://github.com/kubernetes-sigs/kueue/pull/2054)

### 2024-04-25T09:23:49Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2004#issuecomment-2076749078)

Controller runtime v0.18 is out, now we wait for `github.com/open-policy-agent/cert-controller`.

### 2024-04-29T11:32:47Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2004#issuecomment-2082481377)

> github.com/open-policy-agent/cert-controller

@trasc FYI: https://github.com/open-policy-agent/cert-controller/pull/202

### 2024-05-15T08:49:18Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2004#issuecomment-2111930829)

> open-policy-agent/cert-controller#202

Looks like k/k 1.30.1 is out so maybe we'll have some progress on this in the near future.

- 2024-05-29T14:13:45Z · @k8s-ci-robot closed this (completed)
