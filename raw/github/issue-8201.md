---
kind: issue
number: 8201
title: "Disable RayJob integration"
url: "https://github.com/kubernetes-sigs/kueue/issues/8201"
state: closed
state_reason: completed
author: "yaroslava-serdiuk"
author_association: MEMBER
created: 2025-12-12T10:30:13Z
updated: 2026-01-21T10:08:46Z
closed: 2026-01-21T10:08:46Z
labels: ["kind/cleanup", "priority/important-longterm"]
milestone: null
assignees: []
participants: ["hiboyang", "kannon92", "mimowo", "yaroslava-serdiuk"]
mentioned: ["andrewsykim", "laurafitzgerald", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #8201: Disable RayJob integration

## Description

The following KubeRay Custom Resources (CRs) are used to manage Ray applications:
- RayCluster
- RayJob
- RayService

The central object is the RayCluster. Both RayJob and RayService are designed to configure and initiate a RayCluster.

**Current Integration with Kueue**
The following points summarize how Ray resources currently integrate with Kueue:
- RayCluster objects are managed directly by Kueue.
- RayService objects are not directly managed by Kueue. Instead, Kueue manages the RayCluster that is created by the RayService.
- RayJob objects can be managed by Kueue, with management logic depending on how the RayJob is configured:
  - If the RayJob uses a pre-existing RayCluster, Kueue doesn’t manage RayJob; in this case, Kueue manages only the RayCluster.
  - **If the RayJob creates a new RayCluster object, it involves**:
     - **Kueue manages the RayJob if the RayCluster uses a disabled autoscaler.**
     - If the RayCluster has autoscaler enabled, Kueue manages the RayCluster instead of the RayJob. ([PR](https://github.com/kubernetes-sigs/kueue/pull/7769))

All above idicates that RayJob integration could be disabled, so the Kueue manages directly RayCluster object.

**Advantages of disabling RayJob integration:** 
- Simplifies the code. So the hacks as IsTopLevel() or Skip() for RayJob in autoscaling or pre-existing RayCluster scenarios won't be needed. 
- Tight relationship between Kueue and RayCluster features would make quick support for Ray features in all Ray job types. 

**Disadvantages**  
- If RayJob were to create pods outside of RayCluster, Kueue would not be able to manage them. However, this scenario is currently inconsistent with KubeRay's established design principles.

**Required changes:**

- [ ] Update webhook for RaySubmitterJob to add a queue label. But this is already a case when autoscaling is enabled. 
- [ ] We should have multiple releases with disabled RayJob by default but still being able to enable it. And if there would be no issues during couple of releases, the integration could be removed.

## Timeline

- 2025-12-12T10:30:15Z · @yaroslava-serdiuk labels: added `kind/cleanup`
- 2025-12-12T11:06:54Z · @yaroslava-serdiuk referenced in PR [#8191](https://github.com/kubernetes-sigs/kueue/pull/8191)

### 2025-12-12T11:08:10Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8201#issuecomment-3646033758)

/cc @mimowo @andrewsykim

### 2025-12-12T16:21:36Z · @hiboyang commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8201#issuecomment-3647249719)

Agree with the proposal here! This will simplify Kueue code base to handle RayJob/RayService, and good for long term maintainability. I can work on this if people decide to proceed.

### 2025-12-12T17:41:34Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8201#issuecomment-3647511754)

cc @laurafitzgerald

### 2025-12-12T17:42:46Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8201#issuecomment-3647515124)

IMO many people treat integrations as an important API.

I ask that disabling integrations undergo a deprecation process to give people a release or two to migrate.

### 2025-12-15T06:34:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8201#issuecomment-3653680594)

I like the direction.

However, we need some deprecation plan as mentioned in https://github.com/kubernetes-sigs/kueue/issues/8201#issuecomment-3647515124. 

Something like:
1. support for running rayjob via Kueue (no autoscaling) when RayJob integration is disabled (using similar mechanism as currently, but as a fallback when rayjob integration is disabled), integration & e2e tests for running RayJob when rayjob integration is disabled
2. disable rayjob integration by default and deprecate
3. drop support for enabling rayjob integration

So here:
- (1.) is a preparatory step to ensure it can be done safely without losing functionality for users
- (2.) is deprecation and changing of default
- (3.) actual drop

While (1.) and (2.) may happen in the same release say 0.16, (3.) needs to be delayed by two releases at least.

- 2025-12-18T21:10:53Z · @hiboyang referenced in PR [#8341](https://github.com/kubernetes-sigs/kueue/pull/8341)

### 2025-12-18T21:13:03Z · @hiboyang commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8201#issuecomment-3672242829)

To move this forward, I created a PR to make RayCluster and Submitter Job always top level for RayJob: https://github.com/kubernetes-sigs/kueue/pull/8341 . This is part of (1.) in the discussion.

### 2025-12-19T09:36:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8201#issuecomment-3674299993)

/priority important-longterm

- 2025-12-19T09:36:25Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2025-12-19T19:13:04Z · @hiboyang referenced in issue [#8016](https://github.com/kubernetes-sigs/kueue/issues/8016)
- 2026-01-21T10:06:31Z · @mimowo referenced in issue [#8712](https://github.com/kubernetes-sigs/kueue/issues/8712)

### 2026-01-21T10:08:46Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8201#issuecomment-3777241198)

[MultiKueue: Support Elastic RayJob #8712](https://github.com/kubernetes-sigs/kueue/issues/8712) issue means that we should not go on this direction

- 2026-01-21T10:08:46Z · @yaroslava-serdiuk closed this (completed)
