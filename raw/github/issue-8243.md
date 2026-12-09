---
kind: issue
number: 8243
title: "Tracking DRA Support for Beta"
url: "https://github.com/kubernetes-sigs/kueue/issues/8243"
state: closed
state_reason: completed
author: sohankunkerkar
author_association: MEMBER
created: 2025-12-15T13:55:44Z
updated: 2026-05-28T20:00:29Z
closed: 2026-05-28T20:00:29Z
labels: ["kind/feature", "priority/important-soon"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["alaypatel07", "kannon92", "mimowo", "sohankunkerkar", "tenzen-y"]
mentioned: ["alaypatel07", "kannon92", "sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: [10996]
reactions: 0
comments: 25
---

# Issue #8243: Tracking DRA Support for Beta

## Description

#### Context

  DRA support in Kueue is currently Alpha, supporting ResourceClaimTemplates with `AllocationMode=ExactCount` and DeviceClass mapping.

  This issue is to discuss what's needed for Beta, aligned with upstream Kubernetes DRA development.

  KEP: [keps/2941-DRA](https://github.com/kubernetes-sigs/kueue/tree/main/keps/2941-DRA)

  ---

  ## Gaps in Current Implementation

  DRA Structured Parameters is GA in Kubernetes 1.34.

  ### Affects Quota (Needs Implementation)

  | Capability | Description |
  |------------|-------------|
  | AllocationMode=All | Request all devices on a node |
  | Direct ResourceClaims | Reference pre-created claims |
  | CEL Selectors | Filter devices by attributes (only with AllocationMode=All) |

  ### Does Not Affect Quota (Remove Rejection)

  | Capability | Description |
  |------------|-------------|
  | Device Constraints | Co-location requirements - pass through to scheduler |
  | Device Config | Driver configuration - pass through to scheduler |

  ---

  ## Upstream Features to Track

  | Feature | Kubernetes Status | Feature Gate |
  |---------|-------------------|--------------|
  | FirstAvailable | Beta | `DRAPrioritizedList` |
  | Extended Resources | Alpha | `DRAExtendedResource` |
  | Partitionable Devices | Alpha | `DRAPartitionableDevices` |
  | Consumable Capacity | Alpha | `DRAConsumableCapacity` |
  | Admin Access | Alpha | `DRAAdminAccess` |
  | Device Taints | Alpha | `DRADeviceTaints` |

  ---

  ## Discussion

  1. Which capabilities are required for Kueue DRA Beta?
  2. CEL Selectors: conservative counting or CEL evaluation?
  3. Should we include k8s Beta features (FirstAvailable)?
  4. Any Alpha features we should wait for?

## Timeline

### 2025-12-15T14:41:12Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8243#issuecomment-3656012214)

/kind discussion

- 2025-12-15T14:41:14Z · @k8s-ci-robot (bot): @sohankunkerkar: The label(s) `kind/discussion` cannot be applied, because the repository doesn't have them. · [link](https://github.com/kubernetes-sigs/kueue/issues/8243#issuecomment-3656012426)

### 2025-12-15T14:44:45Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8243#issuecomment-3656029772)

/kind feature

- 2025-12-15T14:44:48Z · @k8s-ci-robot labels: added `kind/feature`

### 2025-12-15T14:59:39Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8243#issuecomment-3656106780)

cc @alaypatel07

### 2025-12-19T09:36:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8243#issuecomment-3674298994)

/priority important-soon

- 2025-12-19T09:36:04Z · @k8s-ci-robot labels: added `priority/important-soon`

### 2025-12-19T19:16:35Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8243#issuecomment-3676225354)

I'd also like to see e2e tests for beta. I'm fine with using the fake dra driver but I think this feature should have e2e testing before beta.

### 2025-12-19T19:43:15Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8243#issuecomment-3676313626)

/assign

- 2025-12-19T19:43:17Z · @k8s-ci-robot assigned @sohankunkerkar

### 2025-12-19T22:14:33Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8243#issuecomment-3676842078)

Jotting down here for posterity. Things to consider for Beta:
- Support v1 API of DRA in core K8s
- Beta status for `Extended Resources` and `Partitionable Devices` in k8s
- Support integration with MultiKueue
- E2E tests using dra-example-driver

- 2025-12-25T00:02:36Z · @sohankunkerkar referenced in PR [#8421](https://github.com/kubernetes-sigs/kueue/pull/8421)

### 2025-12-28T18:10:36Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8243#issuecomment-3694931905)

I think Kueue DRA is using v1 APIs now.

https://github.com/kubernetes-sigs/kueue/commit/9ac669dc55a0cd89abb53477fafd6e465c87fcaf

### 2026-01-05T15:32:03Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8243#issuecomment-3710915394)

> I think Kueue DRA is using v1 APIs now.
> 
> [9ac669d](https://github.com/kubernetes-sigs/kueue/commit/9ac669dc55a0cd89abb53477fafd6e465c87fcaf)

Yes, based on that I have raised https://github.com/kubernetes-sigs/kueue/pull/8421

### 2026-01-05T23:38:53Z · @alaypatel07 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8243#issuecomment-3712478447)

IMO, before going to beta, we should explore what the support for Extended Resources backed by DRA will look like in Kueue. There are overlapping concepts with DRA support in Kueue and Extended Resources backed by DRA in k8s, like the need for creating a mapping from a extended resources string -> to a device class. This work will prove out the gaps if any in the current solution that will help boost confidence for beta.

### 2026-01-06T18:01:13Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8243#issuecomment-3715725465)

Thanks for raising this. I looked into Extended Resources backed by DRA details. IIUC, the current alpha logic should handle the runtime behavior. When users request GPUs via extended resource syntax (no explicit `ResourceClaimTemplate`), Kueue extracts it as part of normal pod resource aggregation. Explicit `ResourceClaimTemplates` and `Extended Resources` backed by DRA are alternative approaches, so no double-counting in normal usage.

The main concerns I see for Beta:

1. Config mismatch risk: If Kueue's `DeviceClassMapping` and `DeviceClass.spec.extendedResourceName` diverge, quota could be counted differently depending on whether users use explicit `ResourceClaimTemplates` vs extended resource syntax.
2. Redundant config: When using Extended Resources backed by DRA, the `DeviceClassMapping` becomes unnecessary since the mapping already lives in the `DeviceClass` itself.

Should we consider reading from `DeviceClass.spec.extendedResourceName` directly for Beta? Or at minimum, validate/warn on mismatch?

### 2026-01-09T14:26:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8243#issuecomment-3729126645)

One follow up from the e2e testing PR: https://github.com/kubernetes-sigs/kueue/pull/8421#discussion_r2676232741

### 2026-01-19T18:19:51Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8243#issuecomment-3769624378)

> One follow up from the e2e testing PR: [#8421 (comment)](https://github.com/kubernetes-sigs/kueue/pull/8421#discussion_r2676232741)

This is fixed by https://github.com/kubernetes-sigs/kueue/pull/8503

### 2026-01-19T18:20:58Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8243#issuecomment-3769627362)

I have up up a PR to add support for extended resource support: https://github.com/kubernetes-sigs/kueue/pull/8597

I would appreciate the feedback.

### 2026-01-19T21:00:50Z · @alaypatel07 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8243#issuecomment-3770106529)

@sohankunkerkar do you have a design doc explaining the implementation of extended resources by DRA in kueue? It would be good to have a PR updating the original KEP to reflect the implementation

### 2026-01-19T21:45:25Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8243#issuecomment-3770221584)

https://github.com/kubernetes-sigs/kueue/pull/8597/commits/a3df960d4e806095d071194fbf0fab822fd6ae6d pushes an update to the KEP.

### 2026-01-19T22:01:41Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8243#issuecomment-3770255847)

> [@sohankunkerkar](https://github.com/sohankunkerkar) do you have a design doc explaining the implementation of extended resources by DRA in kueue? It would be good to have a PR updating the original KEP to reflect the implementation

I can create a separate PR for the KEP if you think https://github.com/kubernetes-sigs/kueue/pull/8597
 is too hairy.

- 2026-02-02T09:06:46Z · @mimowo referenced in PR [#8913](https://github.com/kubernetes-sigs/kueue/pull/8913)
- 2026-03-13T13:41:29Z · @sohankunkerkar referenced in issue [#9868](https://github.com/kubernetes-sigs/kueue/issues/9868)

### 2026-03-20T11:56:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8243#issuecomment-4097517602)

@sohankunkerkar @kannon92 it would be great to prepare documentation for the DRA integration. I can imagine 2 pages:
- concepts describing high level
- tasks page for "hands on" tutorial for using the feature
wdyt?

### 2026-03-20T12:16:46Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8243#issuecomment-4097612176)

> [@sohankunkerkar](https://github.com/sohankunkerkar) [@kannon92](https://github.com/kannon92) it would be great to prepare documentation for the DRA integration. I can imagine 2 pages:
> 
> * concepts describing high level
> * tasks page for "hands on" tutorial for using the feature
>   wdyt?

Yup, that makes sense!  This is next item on my radar.

- 2026-03-25T13:51:29Z · @sohankunkerkar referenced in issue [#10108](https://github.com/kubernetes-sigs/kueue/issues/10108)
- 2026-04-02T17:21:02Z · @sohankunkerkar referenced in issue [#10261](https://github.com/kubernetes-sigs/kueue/issues/10261)
- 2026-05-06T05:11:01Z · @PannagaRao referenced in PR [#10973](https://github.com/kubernetes-sigs/kueue/pull/10973)
- 2026-05-06T19:20:06Z · @sohankunkerkar referenced in PR [#10996](https://github.com/kubernetes-sigs/kueue/pull/10996)

### 2026-05-15T16:40:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8243#issuecomment-4461572183)

I think we need to also solve this issue before Beta: https://github.com/kubernetes-sigs/kueue/issues/11248

### 2026-05-18T03:17:29Z · @sohankunkerkar commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8243#issuecomment-4473920521)

#### DRA Beta Graduation Checklist                                                                                                                                           
                                                                                                                                                                             
  ### Prerequisites (must land before beta)                                                                                                                                  
                                                                                                                                                                             
  - [x] Feature gate rename (#11255) — avoid collision with upstream K8s gates
  - [x] Graduate KueueDRAIntegration to beta (#10996)                                                                                          
  - [x] Partitionable devices KEP (#10283) + implementation (#10320)
  - [x] Extended resources Alpha-2 graduation (#10973)                                                                                                                     
  - [x] DRA reconcile channel blocking fix (#10785)
  - [x] Gate-off quota bypass fix (#10964)                                                                                                                          
                                                                                                                                                                             
                                                                                                                                                                             
  ### Already done
                                                                                                                                                                             
  - [x] CEL selectors (#9742)                                                                                                                                                
  - [x] Documentation — concepts + tasks pages
  - [x] E2E tests (#8421)                                                                                                                                                    
  - [x] MultiKueue + DRA integration (#8775)
  - [x] Extended resource support (#8597)

- 2026-05-20T16:17:52Z · @k8s-ci-robot closed this (completed)

### 2026-05-20T16:21:04Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8243#issuecomment-4500417482)

/reopen

- 2026-05-20T16:21:09Z · @k8s-ci-robot reopened this
- 2026-05-20T16:21:10Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8243#issuecomment-4500418256)

### 2026-05-28T20:00:29Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8243#issuecomment-4567727646)

/close
as we accomplished everything as part  of the beta requirements.

- 2026-05-28T20:00:29Z · @sohankunkerkar closed this (completed)
- 2026-09-14T14:49:58Z · @BUTTERFINGERS7498 referenced in issue [#15550](https://github.com/kubernetes-sigs/kueue/issues/15550)
