---
kind: issue
number: 5926
title: "Fix asserts in TestValidateWorkloadUpdate when TopologyAwareScheduling enabled"
url: "https://github.com/kubernetes-sigs/kueue/issues/5926"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-07-10T07:05:32Z
updated: 2025-09-01T12:59:15Z
closed: 2025-09-01T12:59:15Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["kshalot"]
participants: ["kshalot", "mimowo"]
mentioned: ["ichekrygin"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6685]
reactions: 0
comments: 2
---

# Issue #5926: Fix asserts in TestValidateWorkloadUpdate when TopologyAwareScheduling enabled

## Description

**What would you like to be cleaned**:

Currently the tests declare using enableTopologyAwareScheduling, but don't really use it.

In particular the assert in this test looks wrong: https://github.com/kubernetes-sigs/kueue/commit/3117559223d7d9760bf4f96fb892489c437ddc39#diff-addd962cdfab563e9626f0a94c226fa52725b1a7fd62cefe747971c23bf4dba3R461-R500

**Why is this needed**:

To ensure this block of code is tested: https://github.com/kubernetes-sigs/kueue/blob/401f896579cfdd845b92061ad5ca3661dd1c6754/pkg/webhooks/workload_webhook.go#L293-L303

## Timeline

- 2025-07-10T07:05:34Z · @mimowo labels: added `kind/cleanup`

### 2025-07-10T07:06:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5926#issuecomment-3055970603)

Thank you @ichekrygin who actually discovered the issue

### 2025-08-27T16:20:04Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5926#issuecomment-3228885773)

/assign

- 2025-08-27T16:20:06Z · @k8s-ci-robot assigned @kshalot
- 2025-08-28T08:21:49Z · @kshalot referenced in PR [#6685](https://github.com/kubernetes-sigs/kueue/pull/6685)
- 2025-09-01T12:59:15Z · @k8s-ci-robot closed this (completed)
