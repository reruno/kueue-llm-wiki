---
kind: issue
number: 9052
title: "e2e testing: load images into kind worker nodes in parallel"
url: "https://github.com/kubernetes-sigs/kueue/issues/9052"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-09T08:12:45Z
updated: 2026-02-20T10:29:41Z
closed: 2026-02-20T10:29:41Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["mimowo", "vladikkuzn"]
mentioned: ["mbobrovskyi", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9294]
reactions: 1
comments: 2
---

# Issue #9052: e2e testing: load images into kind worker nodes in parallel

## Description

**What would you like to be cleaned**:

Looking at the function to load images: https://github.com/kubernetes-sigs/kueue/blob/1d93e45b8edac98851e05b9186058f3a7f9fe3a5/hack/e2e-common.sh#L363-L386

I think we could load the images in parallel.
This will require calling `docker save "$2"` prior to the parallel loading.

**Why is this needed**:

To improve time to setup the cluster for testing. This especially will matter for TAS e2e tests which create 8 worker nodes.

## Timeline

- 2026-02-09T08:12:46Z · @mimowo labels: added `kind/cleanup`

### 2026-02-09T08:12:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9052#issuecomment-3870017091)

cc @vladikkuzn @mbobrovskyi

- 2026-02-09T15:00:27Z · @mimowo referenced in PR [#8805](https://github.com/kubernetes-sigs/kueue/pull/8805)

### 2026-02-11T11:28:35Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9052#issuecomment-3883835978)

/assign

- 2026-02-11T11:28:37Z · @k8s-ci-robot assigned @vladikkuzn
- 2026-02-16T14:31:31Z · @vladikkuzn referenced in PR [#9294](https://github.com/kubernetes-sigs/kueue/pull/9294)
- 2026-02-20T10:29:41Z · @k8s-ci-robot closed this (completed)
