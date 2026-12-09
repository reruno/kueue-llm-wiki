---
kind: issue
number: 7584
title: "v1beta2: Delete .enable field from WaitForPodsReady API in config"
url: "https://github.com/kubernetes-sigs/kueue/issues/7584"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-07T16:13:55Z
updated: 2025-11-14T14:15:40Z
closed: 2025-11-14T14:15:40Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [7628]
reactions: 0
comments: 1
---

# Issue #7584: v1beta2: Delete .enable field from WaitForPodsReady API in config

## Description

**What would you like to be cleaned**:

Remove the "enable" api field from the WaitForPodsReady API in config.

Part of https://github.com/kubernetes-sigs/kueue/issues/7113

**Why is this needed**:

To align the approach with the decision for FairSharing API: https://github.com/kubernetes-sigs/kueue/issues/5032

## Timeline

- 2025-11-07T16:13:56Z · @mimowo labels: added `kind/cleanup`
- 2025-11-07T16:14:28Z · @mimowo referenced in issue [#7113](https://github.com/kubernetes-sigs/kueue/issues/7113)

### 2025-11-07T16:16:29Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7584#issuecomment-3503465689)

/assign

- 2025-11-07T16:16:31Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-11-13T08:44:47Z · @mbobrovskyi referenced in PR [#7628](https://github.com/kubernetes-sigs/kueue/pull/7628)
- 2025-11-14T14:15:40Z · @k8s-ci-robot closed this (completed)
