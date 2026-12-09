---
kind: issue
number: 1188
title: "AdmissionCheck: Add Active condition to AdmissionCheck object"
url: "https://github.com/kubernetes-sigs/kueue/issues/1188"
state: closed
state_reason: completed
author: trasc
author_association: MEMBER
created: 2023-10-09T14:09:02Z
updated: 2023-10-10T18:27:10Z
closed: 2023-10-10T18:27:10Z
labels: ["kind/feature"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1193]
reactions: 1
comments: 2
---

# Issue #1188: AdmissionCheck: Add Active condition to AdmissionCheck object

## Description

**What would you like to be added**:

Add a new `Active` condition for the admission check, This condition should be managed by  the AdmissionCheck controller (eg. `ProvisioningAdmissionCheckController`) and considered false by default.

This status condition should be taken into account when the `Active` state of the Cluster Queues using it is evaluated.

**Why is this needed**:

Without this , having a miss-configured AdmissionCheck  (eg, the parameter object is no properly referenced ) can be hard to debug, the workloads can get quota reservation but cannot be fully admitted.

**Completion requirements**:

A workload having at least one inactive AdmissionCheck configured should be marked as inactive.

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-10-09T14:09:02Z · @trasc labels: added `kind/feature`

### 2023-10-09T14:09:12Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1188#issuecomment-1753087747)

/assign

- 2023-10-09T14:09:14Z · @k8s-ci-robot assigned @trasc

### 2023-10-10T15:00:13Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1188#issuecomment-1755636925)

/retitle AdmissionCheck: Add Active condition to AdmissionCheck object

- 2023-10-10T15:00:15Z · @k8s-ci-robot changed the title from "AdmissionCheck, add `Active` semantics."
- 2023-10-10T15:28:01Z · @trasc referenced in PR [#1193](https://github.com/kubernetes-sigs/kueue/pull/1193)
- 2023-10-10T18:27:10Z · @k8s-ci-robot closed this (completed)
