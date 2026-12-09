---
kind: issue
number: 7156
title: "TAS integration with Kubeflow Trainer v2"
url: "https://github.com/kubernetes-sigs/kueue/issues/7156"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-03T12:25:10Z
updated: 2025-10-24T08:51:37Z
closed: 2025-10-24T08:51:37Z
labels: ["kind/feature"]
milestone: null
assignees: ["kaisoz"]
participants: ["kaisoz", "mimowo"]
mentioned: ["andreyvelich", "izturn", "kaisoz", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7249]
reactions: 0
comments: 3
---

# Issue #7156: TAS integration with Kubeflow Trainer v2

## Description

**What would you like to be added**:

Support TAS running for Kubeflow Trainer v2. Currently it does not work as reported here: https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3327164428

This is currently waiting on https://github.com/kubeflow/trainer/issues/2784 with the pending PR https://github.com/kubeflow/trainer/pull/2785

Once the PR lands in Trainer we need to adjust Kueue.

**Why is this needed**:

We have users interested in the integration. Both Kubeflow Trainer v2 and TAS as major recent investments so it would be great to make them compatible.

## Timeline

- 2025-10-03T12:25:11Z · @mimowo labels: added `kind/feature`

### 2025-10-03T12:25:49Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7156#issuecomment-3365490941)

cc @izturn @kaisoz @andreyvelich @tenzen-y @mwysokin

- 2025-10-08T07:16:29Z · @mimowo referenced in kubeflow/trainer PR [#2785](https://github.com/kubeflow/trainer/pull/2785)

### 2025-10-09T10:32:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7156#issuecomment-3385231286)

I see this is merged https://github.com/kubeflow/trainer/pull/2785. So, basically, the integration should work when we have Trainer 2.1.0 released. In order to make sure there are no blockers I would appreciate to have already some PoC PR using the main branch on the Kubeflow Trainer v2.

### 2025-10-09T11:23:18Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7156#issuecomment-3385405965)

/assign

I can take care of this one 😊

- 2025-10-09T11:23:21Z · @k8s-ci-robot assigned @kaisoz
- 2025-10-13T15:14:17Z · @kaisoz referenced in PR [#7249](https://github.com/kubernetes-sigs/kueue/pull/7249)
- 2025-10-24T08:51:37Z · @k8s-ci-robot closed this (completed)
