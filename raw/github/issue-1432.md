---
kind: issue
number: 1432
title: "AdmissionChecks should be configurable per flavor"
url: "https://github.com/kubernetes-sigs/kueue/issues/1432"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-12-08T16:54:04Z
updated: 2024-04-16T14:57:34Z
closed: 2024-04-16T14:57:34Z
labels: ["kind/feature"]
milestone: null
assignees: ["PBundyra"]
participants: ["alculquicondor", "maci0", "PBundyra"]
mentioned: ["mwielgus", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1960]
reactions: 0
comments: 4
---

# Issue #1432: AdmissionChecks should be configurable per flavor

## Description

**What would you like to be added**:

Allow AdmissionChecks to be required for a Workload if it gets assigned a specific flavor.

**Why is this needed**:

The user might want to only issue a ProvisioningRequest if targeting a specific flavor, or might want different engines.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-12-08T16:54:04Z · @alculquicondor labels: added `kind/feature`

### 2023-12-08T16:54:14Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1432#issuecomment-1847520254)

cc @mwielgus

### 2023-12-28T03:06:35Z · @maci0 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1432#issuecomment-1870780791)

+1

- 2024-03-26T20:30:45Z · @tenzen-y referenced in issue [#1913](https://github.com/kubernetes-sigs/kueue/issues/1913)
- 2024-03-27T03:25:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1432#issuecomment-2021854867)
- 2024-03-27T03:25:18Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-03-27T14:13:19Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1432#issuecomment-2022877634)

/assign @PBundyra 

/remove-lifecycle stale

- 2024-03-27T14:13:21Z · @k8s-ci-robot assigned @PBundyra
- 2024-03-27T14:13:21Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-04-02T09:03:54Z · @PBundyra referenced in PR [#1935](https://github.com/kubernetes-sigs/kueue/pull/1935)
- 2024-04-05T13:15:59Z · @PBundyra referenced in issue [#768](https://github.com/kubernetes-sigs/kueue/issues/768)
- 2024-04-09T10:05:06Z · @PBundyra referenced in PR [#1960](https://github.com/kubernetes-sigs/kueue/pull/1960)
- 2024-04-16T14:57:35Z · @k8s-ci-robot closed this (completed)
- 2024-04-17T08:24:07Z · @PBundyra referenced in PR [#1993](https://github.com/kubernetes-sigs/kueue/pull/1993)
- 2024-04-17T11:22:34Z · @PBundyra referenced in PR [#1996](https://github.com/kubernetes-sigs/kueue/pull/1996)
- 2024-05-29T19:24:34Z · @alculquicondor referenced in issue [#2324](https://github.com/kubernetes-sigs/kueue/issues/2324)
