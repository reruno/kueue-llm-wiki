---
kind: issue
number: 201
title: "Update Workload Admitted condition to true on a best-effort basis."
url: "https://github.com/kubernetes-sigs/kueue/issues/201"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-04-10T15:40:02Z
updated: 2022-04-13T18:22:46Z
closed: 2022-04-13T18:22:46Z
labels: ["kind/feature", "priority/important-soon", "kind/ux"]
milestone: null
assignees: ["kerthcet"]
participants: ["ahg-g", "kerthcet"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [209]
reactions: 0
comments: 2
---

# Issue #201: Update Workload Admitted condition to true on a best-effort basis.

## Description

**What would you like to be added**:

Update the workload admitted condition to true when the workload gets admitted. Currently users can look at the admission field in the spec to check if a workload was admitted, we can sync that with the workload's admitted condition on a best effort basis. Meaning we can do it in the workload controller (we will get an event for the addition of the .spec.admission field).

**Why is this needed**:

Improves UX.

## Timeline

- 2022-04-10T15:40:02Z · @ahg-g labels: added `kind/feature`, `priority/important-soon`
- 2022-04-10T15:40:57Z · @ahg-g referenced in issue [#86](https://github.com/kubernetes-sigs/kueue/issues/86)

### 2022-04-12T04:52:00Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/201#issuecomment-1096024555)

/assign

- 2022-04-12T04:52:01Z · @k8s-ci-robot assigned @kerthcet
- 2022-04-12T13:24:09Z · @kerthcet referenced in PR [#209](https://github.com/kubernetes-sigs/kueue/pull/209)

### 2022-04-13T01:59:55Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/201#issuecomment-1097472586)

/kind ux

- 2022-04-13T01:59:56Z · @k8s-ci-robot labels: added `kind/ux`
- 2022-04-13T18:22:46Z · @k8s-ci-robot closed this (completed)
