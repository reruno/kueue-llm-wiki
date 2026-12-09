---
kind: issue
number: 8691
title: "Concurrent Admission (Alpha)"
url: "https://github.com/kubernetes-sigs/kueue/issues/8691"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2026-01-20T11:16:04Z
updated: 2026-05-20T09:46:30Z
closed: 2026-05-20T09:46:30Z
labels: ["kind/feature", "lifecycle/stale"]
milestone: null
assignees: ["PBundyra"]
participants: ["ichekrygin", "PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 4
---

# Issue #8691: Concurrent Admission (Alpha)

## Description

**What would you like to be added**:
I'd like to have ability to schedule a Workload on multiple ResourceFlavors at the same time. Additionally, I'd like to have capability to express what should happen if a Workload has been admitted a particular ResourceFlavor, and migrate to a more preferable ResourceFlavor if necessary

**Why is this needed**:

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-01-20T11:16:05Z · @PBundyra labels: added `kind/feature`

### 2026-01-20T14:52:12Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8691#issuecomment-3773274250)

/assign

- 2026-01-20T14:52:14Z · @k8s-ci-robot assigned @PBundyra
- 2026-01-21T15:14:04Z · @PBundyra changed the title from "Workload Options (Alpha)"
- 2026-01-27T15:56:48Z · @mimowo referenced in issue [#8829](https://github.com/kubernetes-sigs/kueue/issues/8829)
- 2026-01-28T15:45:14Z · @PBundyra referenced in PR [#8861](https://github.com/kubernetes-sigs/kueue/pull/8861)

### 2026-01-28T16:42:10Z · @ichekrygin commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8691#issuecomment-3812424719)

> I'd like to have ability to schedule a Workload on multiple ResourceFlavors at the same time.

Could you please clarify "at the same time".
Does it mean workload requested quota resources can spawn multiple Resource Flavors (RFs)?
I.E.: WL(100cpu) -> RF1(40cpu) + RF2(60cpu)

Or, does it mean that workload is reserving identical quota in both RFs?
I.E. WL(100cpu) -> RF1(100cpu) and RF2(100cpu)

--- 
Update: found the answer in KEP.

- 2026-04-01T09:31:22Z · @mimowo referenced in issue [#10261](https://github.com/kubernetes-sigs/kueue/issues/10261)
- 2026-04-28T17:44:36Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8691#issuecomment-4337776275)
- 2026-04-28T17:44:38Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-05-20T09:46:30Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8691#issuecomment-4496938498)

Closing based on https://github.com/kubernetes-sigs/kueue/pull/10610 and follow-ups

- 2026-05-20T09:46:30Z · @PBundyra closed this (completed)
