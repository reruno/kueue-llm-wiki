---
kind: issue
number: 6346
title: "In Kubeviz, only shows the cohort of spec.cohort in clusterqueue."
url: "https://github.com/kubernetes-sigs/kueue/issues/6346"
state: closed
state_reason: completed
author: samzong
author_association: MEMBER
created: 2025-08-01T07:24:49Z
updated: 2026-03-06T17:16:21Z
closed: 2026-03-06T17:16:21Z
labels: ["kind/bug", "help wanted", "area/dashboard"]
milestone: null
assignees: ["samzong"]
participants: ["kannon92", "samzong", "tenzen-y"]
mentioned: ["akram", "kannon92", "samzong"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9719]
reactions: 0
comments: 9
---

# Issue #6346: In Kubeviz, only shows the cohort of spec.cohort in clusterqueue.

## Description

**What happened**: 
In the kubeviz, the Cohorts tab only shows the cohort of spec.cohort referenced in the ClusterQueue?

**What you expected to happen**: 
Show all cohorts whether used or not

**How to reproduce it (as minimally and precisely as possible)**:

1. create a cohort
2. don't reference in any clusterqueue.
3. You will not see it on the page.

**Anything else we need to know?**:

https://github.com/kubernetes-sigs/kueue/blob/2f6b1607d486e5ce95774df83bd2f1edf1b3caa0/cmd/kueueviz/backend/handlers/cohorts.go#L44C1-L97C2

**Environment**:
- Kubernetes version (use `kubectl version`):  v1.33.1
- Kueue version (use `git describe --tags --dirty --always`): v0.13
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-08-01T07:24:49Z · @samzong labels: added `kind/bug`

### 2025-08-01T12:22:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6346#issuecomment-3144404319)

/area dashboard

cc @akram @kannon92

- 2025-08-01T12:23:00Z · @k8s-ci-robot labels: added `area/dashboard`

### 2025-08-02T00:06:59Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6346#issuecomment-3146036243)

I wonder if this is because Cohorts used to be on the cluster queue and now they are a CRD. I think while Cohorts were alpha we didn’t support the Cohort CRD.

Maybe we should fetch cohorts and list those instead of CQ if the intention is to list all cohorts?

### 2025-08-02T00:07:08Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6346#issuecomment-3146036368)

/help

- 2025-08-02T00:07:10Z · @k8s-ci-robot (bot): @kannon92: This request has been marked as needing help from a contributor. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there a… · [link](https://github.com/kubernetes-sigs/kueue/issues/6346#issuecomment-3146036414)
- 2025-08-02T00:07:11Z · @k8s-ci-robot labels: added `help wanted`

### 2025-08-02T14:56:27Z · @samzong commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6346#issuecomment-3146551319)

For now, cohort in the beta, I think it's can be considered to display all by default.

### 2025-08-02T15:22:06Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6346#issuecomment-3146565307)

I agree. Would you like to propose a patch?

### 2025-08-02T15:24:09Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6346#issuecomment-3146566393)

https://github.com/kubernetes-sigs/kueue/issues/5667

This may be a duplicate actually.

### 2025-08-02T15:26:42Z · @samzong commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6346#issuecomment-3146567656)

@kannon92 Ok, I'm very willing to do this.

In fact, I have already optimized this issue locally. Next, I will submit a PR

### 2025-08-02T15:26:54Z · @samzong commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6346#issuecomment-3146567759)

/assign @samzong

- 2025-08-02T15:26:57Z · @k8s-ci-robot assigned @samzong
- 2025-08-02T16:12:32Z · @samzong referenced in PR [#6379](https://github.com/kubernetes-sigs/kueue/pull/6379)
- 2026-03-06T16:28:39Z · @samzong referenced in PR [#9719](https://github.com/kubernetes-sigs/kueue/pull/9719)
- 2026-03-06T17:16:21Z · @k8s-ci-robot closed this (completed)
- 2026-03-09T01:54:45Z · @samzong referenced in PR [#9744](https://github.com/kubernetes-sigs/kueue/pull/9744)
