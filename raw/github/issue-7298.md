---
kind: issue
number: 7298
title: "Support CEL expressions in the DRA support"
url: "https://github.com/kubernetes-sigs/kueue/issues/7298"
state: closed
state_reason: completed
author: harche
author_association: MEMBER
created: 2025-10-16T13:41:17Z
updated: 2026-05-12T07:35:35Z
closed: 2026-05-12T07:35:35Z
labels: ["kind/feature"]
milestone: null
assignees: ["harche", "sohankunkerkar"]
participants: ["harche", "kannon92", "sohankunkerkar"]
mentioned: ["alaypatel07", "aojea", "maysamacedo", "pannagarao", "sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9742]
reactions: 1
comments: 8
---

# Issue #7298: Support CEL expressions in the DRA support

## Description

**What would you like to be added**:
Upstream k8s allows [downstream components to evaluate CEL expressions](https://kubernetes.slack.com/archives/C0409NGC1TK/p1760556948412779?thread_ts=1760556528.438029&cid=C0409NGC1TK), so this should enable `kueue` to allow support for CEL expressions in the `ResourceClaimTemplates` 

**Why is this needed**:
CEL expression allow efficient filtering 

**Completion requirements**:
Kueue should be able to process `ResourceClaimTemplate` with the CEL expression 

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-10-16T13:41:18Z · @harche labels: added `kind/feature`

### 2025-10-16T13:41:30Z · @harche commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7298#issuecomment-3410951792)

cc @alaypatel07

### 2025-10-16T21:01:47Z · @harche commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7298#issuecomment-3412831142)

/assign

- 2025-10-16T21:01:49Z · @k8s-ci-robot assigned @harche

### 2025-11-19T17:10:00Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7298#issuecomment-3553805329)

cc @sohankunkerkar @PannagaRao @MaysaMacedo

### 2025-11-19T17:29:34Z · @harche commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7298#issuecomment-3553885952)

/assign @sohankunkerkar

- 2025-11-19T17:29:37Z · @k8s-ci-robot assigned @sohankunkerkar

### 2026-02-06T16:40:32Z · @harche commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7298#issuecomment-3861420254)

cel expressions are used in partitionable devices https://github.com/kubernetes/enhancements/blob/bfb40c4e95274d42b8528421c8e56a5fea2fb79e/keps/sig-scheduling/4815-dra-partitionable-devices/README.md#dynamic-allocation-of-multi-instance-gpus-mig-on-nvidia-hardware. 

cc @sohankunkerkar

### 2026-02-10T16:42:10Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7298#issuecomment-3879234456)

CEL expressions are also useful for DRANET (cc @aojea).

https://dranet.dev/docs/user/nvidia-dranet/

### 2026-03-06T02:40:16Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7298#issuecomment-4009167944)

I drafted an example showing how you could use cel expressions with the example dra driver.

https://github.com/kubernetes-sigs/dra-example-driver/pull/155

- 2026-03-08T20:08:12Z · @kannon92 referenced in PR [#9742](https://github.com/kubernetes-sigs/kueue/pull/9742)

### 2026-03-08T20:08:50Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7298#issuecomment-4019901557)

I opened up this PR to resolve this issue. Please let me know what you think: https://github.com/kubernetes-sigs/kueue/pull/9742

- 2026-03-12T21:00:51Z · @kannon92 referenced in PR [#9841](https://github.com/kubernetes-sigs/kueue/pull/9841)
- 2026-04-03T03:15:27Z · @copilot-pull-request-reviewer referenced in PR [#10283](https://github.com/kubernetes-sigs/kueue/pull/10283)
- 2026-05-12T07:35:35Z · @k8s-ci-robot closed this (completed)
