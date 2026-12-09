---
kind: issue
number: 7434
title: "Add integration test for using MultiKueue and ProvReq controllers"
url: "https://github.com/kubernetes-sigs/kueue/issues/7434"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-30T07:50:39Z
updated: 2025-11-05T08:08:58Z
closed: 2025-11-05T08:08:58Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mimowo"]
mentioned: ["mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7505]
reactions: 0
comments: 2
---

# Issue #7434: Add integration test for using MultiKueue and ProvReq controllers

## Description

**What would you like to be cleaned**:

I would like to have an integration test which uses both MultiKueue and ProvReq.

Ideally if we could reproduce the registration conflict for indexers as discovered in this bug https://github.com/kubernetes-sigs/kueue/pull/7432 (by reverting the fix but adding the test).

**Why is this needed**:

To reproduce reliably the bug which was discovered late after release when we started testing on GKE.

## Timeline

- 2025-10-30T07:50:41Z · @mimowo labels: added `kind/cleanup`
- 2025-10-30T07:51:26Z · @mimowo referenced in PR [#7432](https://github.com/kubernetes-sigs/kueue/pull/7432)

### 2025-10-30T08:09:27Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7434#issuecomment-3466564188)

/assign

- 2025-10-30T08:09:29Z · @k8s-ci-robot assigned @IrvingMg

### 2025-10-30T08:11:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7434#issuecomment-3466572678)

cc @mwysokin

- 2025-11-03T11:57:10Z · @IrvingMg referenced in PR [#7505](https://github.com/kubernetes-sigs/kueue/pull/7505)
- 2025-11-05T08:08:59Z · @k8s-ci-robot closed this (completed)
