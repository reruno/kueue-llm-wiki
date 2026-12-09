---
kind: issue
number: 3495
title: "Vendored JobSet does not have Coordinator field in v0.8.0-"
url: "https://github.com/kubernetes-sigs/kueue/issues/3495"
state: closed
state_reason: completed
author: avrittrohwer
author_association: NONE
created: 2024-11-08T18:15:33Z
updated: 2024-11-12T08:11:52Z
closed: 2024-11-12T08:11:50Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["avrittrohwer", "mimowo"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #3495: Vendored JobSet does not have Coordinator field in v0.8.0-

## Description

**What happened**:

Seen in https://github.com/kubernetes-sigs/jobset/issues/701.  When using JobSet and Kueue in the same cluster, Kueue needs to be at v0.9.0+ for the JobSet Coordinator field to not be nilled by the Kueue JobSet mutating webhook.

**What you expected to happen**:

Kueue mutating webhook does not remove valid JobSet fields.

**How to reproduce it (as minimally and precisely as possible)**:

Install kueue v0.8.0 and JobSet v0.7.0 in a cluster.  Create a JobSet with a non-nil Coordinator field.  The Kueue mutating webhook will cause the JobSet to be created with a nil Coordinator field.

**Anything else we need to know?**:

Kueue v0.9.0 is the first version with a copy of jobset API with coordinator field: https://github.com/kubernetes-sigs/kueue/blob/release-0.9/vendor/sigs.k8s.io/jobset/api/jobset/v1alpha2/jobset_types.go

v0.8.0 does not have the field: https://github.com/kubernetes-sigs/kueue/blob/release-0.8/vendor/sigs.k8s.io/jobset/api/jobset/v1alpha2/jobset_types.go

**Environment**:
- Kubernetes version (use `kubectl version`): 1.31
- Kueue version (use `git describe --tags --dirty --always`): v0.8.0
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-11-08T18:15:33Z · @avrittrohwer labels: added `kind/bug`

### 2024-11-08T19:08:33Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3495#issuecomment-2465561605)

0.8.3 should have the fix. ptal https://github.com/kubernetes-sigs/kueue/releases/tag/v0.8.3

### 2024-11-08T19:38:43Z · @avrittrohwer commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3495#issuecomment-2465620274)

> 0.8.3 should have the fix. ptal https://github.com/kubernetes-sigs/kueue/releases/tag/v0.8.3

https://github.com/kubernetes-sigs/kueue/blob/v0.8.3/vendor/sigs.k8s.io/jobset/api/jobset/v1alpha2/jobset_types.go#L65 does not have Coordinator field

### 2024-11-08T19:44:21Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3495#issuecomment-2465628297)

right, but if the root cause is that kueue webhook drops unknown field then this is fixed in 0.8.2 by a change to prevent dropping unknown fields; https://github.com/mimowo/kueue/blob/main/CHANGELOG%2FCHANGELOG-0.8.md: 'Prevent job webhooks from dropping fields for newer API fields when Kueue libraries are behind the latest released CRDs. (#3358, @mbobrovskyi)'

### 2024-11-08T19:46:14Z · @avrittrohwer commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3495#issuecomment-2465632176)

Ah I see

### 2024-11-08T19:48:46Z · @avrittrohwer commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3495#issuecomment-2465635881)

Updated https://github.com/kubernetes-sigs/jobset/pull/702 with the fixed v0.8.3+ version

### 2024-11-08T20:26:32Z · @avrittrohwer commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3495#issuecomment-2465695734)

For any other fixed versions please update https://github.com/kubernetes-sigs/jobset/blob/main/site/content/en/docs/concepts/_index.md?plain=1#L204

### 2024-11-12T08:11:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3495#issuecomment-2469855337)

/close 
I think this issue is no longer actionable. The new JobSet field can be used in 0.8.3+ and 0.9.0+.

- 2024-11-12T08:11:50Z · @k8s-ci-robot closed this (completed)
- 2024-11-12T08:11:51Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3495#issuecomment-2469855485)
