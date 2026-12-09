---
kind: issue
number: 2148
title: "Kueue integration tests are marked failed consistently in the testgrid"
url: "https://github.com/kubernetes-sigs/kueue/issues/2148"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-05-07T10:04:43Z
updated: 2024-05-07T11:22:07Z
closed: 2024-05-07T11:21:44Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["gabesaba", "mimowo", "tenzen-y"]
mentioned: ["alculquicondor", "gabesaba", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #2148: Kueue integration tests are marked failed consistently in the testgrid

## Description

**What happened**:

The integration tests (both periodic and pull) are marked failed:

https://testgrid.k8s.io/sig-scheduling#periodic-kueue-test-integration-main

![image](https://github.com/kubernetes-sigs/kueue/assets/10359181/80df3ef2-94cb-45c7-9e32-32bba19d7ac9)

https://testgrid.k8s.io/sig-scheduling#pull-kueue-test-integration-main:

![image](https://github.com/kubernetes-sigs/kueue/assets/10359181/d2683c2e-0b8f-4620-94f8-8d6d55e89b58)

Even though all tests are reported as succeeded inside.

**What you expected to happen**:

The tests are reported as successful (green)

## Timeline

- 2024-05-07T10:04:43Z · @mimowo labels: added `kind/bug`

### 2024-05-07T10:04:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2148#issuecomment-2097929065)

/cc @tenzen-y @alculquicondor

### 2024-05-07T11:14:42Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2148#issuecomment-2098161504)

duplicate of https://github.com/kubernetes-sigs/kueue/issues/2097

- 2024-05-07T11:21:44Z · @mimowo closed this (completed)

### 2024-05-07T11:21:52Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2148#issuecomment-2098173601)

@gabesaba Great call.
@mimowo Let us keep track of this issue in #2097
/close
