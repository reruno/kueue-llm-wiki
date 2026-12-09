---
kind: issue
number: 7362
title: "v1beta2: Remove .spec.AdmissionChecks field in ClusterQueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/7362"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-23T11:20:29Z
updated: 2025-11-06T09:44:55Z
closed: 2025-11-06T09:44:55Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["nerdeveloper"]
participants: ["mimowo", "nerdeveloper"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [7490]
reactions: 0
comments: 3
---

# Issue #7362: v1beta2: Remove .spec.AdmissionChecks field in ClusterQueue

## Description

**What would you like to be cleaned**:

and convert its content to .spec.AdmissionCheckStrategy

**Why is this needed**:

Part of https://docs.google.com/document/d/1VpSKMZP5cWXvr7NbVM2ay2HyQA6XeymwVGXxdqdhE6Q

https://github.com/kubernetes-sigs/kueue/issues/7113

## Timeline

- 2025-10-23T11:20:30Z · @mimowo labels: added `kind/cleanup`
- 2025-10-23T11:21:20Z · @mimowo referenced in issue [#7113](https://github.com/kubernetes-sigs/kueue/issues/7113)

### 2025-10-27T03:10:49Z · @nerdeveloper commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7362#issuecomment-3449332387)

please can i have  this docs to see what is needed, i have requested access

### 2025-10-27T03:15:17Z · @nerdeveloper commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7362#issuecomment-3449339344)

/assign

- 2025-10-27T03:15:18Z · @k8s-ci-robot assigned @nerdeveloper

### 2025-10-27T06:47:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7362#issuecomment-3449756780)

Access shared, what is needed here is the conversion from the old CQ's .spec.AdmissionChecks to spec.AdmissionCheckStrategy. The new field is more generic  - when "OnFlavors" is empty then it applies to all flavors as spec.AdmissionChecks would do.

- 2025-11-01T17:03:52Z · @nerdeveloper referenced in PR [#7490](https://github.com/kubernetes-sigs/kueue/pull/7490)
- 2025-11-06T09:44:55Z · @k8s-ci-robot closed this (completed)
