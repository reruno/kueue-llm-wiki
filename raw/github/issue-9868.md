---
kind: issue
number: 9868
title: "Support DRA Extended Resources (KEP-5004) in Kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/9868"
state: closed
state_reason: completed
author: sohankunkerkar
author_association: MEMBER
created: 2026-03-13T13:41:28Z
updated: 2026-04-01T11:16:16Z
closed: 2026-04-01T11:16:16Z
labels: ["kind/feature"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["sohankunkerkar", "tenzen-y"]
mentioned: ["sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8597, 10077]
reactions: 0
comments: 4
---

# Issue #9868: Support DRA Extended Resources (KEP-5004) in Kueue

## Description

**What would you like to be added**:
When a DeviceClass has `spec.extendedResourceName` set ([KEP-5004](https://github.com/kubernetes/enhancements/issues/5004), Alpha in K8s 1.34), the kube-scheduler automatically converts extended resource requests (e.g., `nvidia.com/gpu: 1`) into ResourceClaims. Kueue needs to handle this to avoid double counting. The workload's pod spec has the extended resource request, and the scheduler also creates a ResourceClaim. Without proper handling, Kueue charges quota for both.

  **Why is this needed**:
Extended resources are the bridge between the legacy device plugin model (`resources.requests: nvidia.com/gpu: 1`) and DRA. As vendors migrate their drivers from device plugins to DRA, existing workloads using extended resource syntax should continue working with Kueue quota management. Without this, workloads using extended resources with DRA-backed DeviceClasses would either be double-counted or not counted at all.

 **This enhancement requires the following artifacts**:

  - [x] Design doc — https://github.com/kubernetes-sigs/kueue/pull/8734
  - [x] Implementation — https://github.com/kubernetes-sigs/kueue/pull/8597
  - [ ] Docs update

  Part of #8243

## Timeline

### 2026-03-13T13:41:44Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9868#issuecomment-4055145566)

/assign

- 2026-03-13T13:41:48Z · @k8s-ci-robot assigned @sohankunkerkar

### 2026-03-13T13:41:52Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9868#issuecomment-4055146295)

/kind feature

- 2026-03-13T13:41:55Z · @k8s-ci-robot labels: added `kind/feature`
- 2026-03-13T13:43:12Z · @sohankunkerkar referenced in PR [#8734](https://github.com/kubernetes-sigs/kueue/pull/8734)
- 2026-03-17T15:56:42Z · @sohankunkerkar referenced in PR [#8597](https://github.com/kubernetes-sigs/kueue/pull/8597)
- 2026-03-20T12:10:17Z · @k8s-ci-robot closed this (completed)

### 2026-03-21T23:59:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9868#issuecomment-4104951082)

/reopen
for documentations @sohankunkerkar

- 2026-03-21T23:59:24Z · @k8s-ci-robot reopened this
- 2026-03-21T23:59:25Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9868#issuecomment-4104951373)
- 2026-03-23T20:10:33Z · @sohankunkerkar referenced in PR [#10077](https://github.com/kubernetes-sigs/kueue/pull/10077)
- 2026-04-01T11:16:16Z · @k8s-ci-robot closed this (completed)
