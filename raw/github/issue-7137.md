---
kind: issue
number: 7137
title: "FlavorFungability: surface to the user why certain flavors where skipped"
url: "https://github.com/kubernetes-sigs/kueue/issues/7137"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-02T11:59:38Z
updated: 2025-11-26T17:02:38Z
closed: 2025-11-26T17:02:38Z
labels: ["kind/feature"]
milestone: null
assignees: ["mykysha"]
participants: ["mimowo", "mykysha"]
mentioned: ["amy", "michalzylinski", "mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7646]
reactions: 0
comments: 2
---

# Issue #7137: FlavorFungability: surface to the user why certain flavors where skipped

## Description

**What would you like to be added**:

I would like to expose to the user information why other considered flavors where not selected. 

This could be either the message for the "Admitted" condition or the event (or both).

I would expect the message to be: 

`Workload is admitted to flavor "on-demand" as "Fit". "reservation" skipped as NoFit ..., "spot" skipped as "Preempt".`

Or something along the lines, but the idea is to surface the information "per-flavor". 

**Why is this needed**:

When a workload is admitted out messages (Admitted condition and Event) say "Admitted by ClusterQueue %v, wait time since reservation was 0s". However, users often want to understand why the flavor was selected and not others.

## Timeline

- 2025-10-02T11:59:39Z · @mimowo labels: added `kind/feature`

### 2025-10-02T11:59:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7137#issuecomment-3360846313)

cc @mwysokin @MichalZylinski @amy

### 2025-10-02T13:03:47Z · @mykysha commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7137#issuecomment-3361143917)

/assign

- 2025-10-02T13:03:49Z · @k8s-ci-robot assigned @mykysha
- 2025-11-13T13:56:45Z · @mykysha referenced in PR [#7646](https://github.com/kubernetes-sigs/kueue/pull/7646)
- 2025-11-26T17:02:38Z · @k8s-ci-robot closed this (completed)
- 2025-12-01T15:17:18Z · @mykysha referenced in PR [#8024](https://github.com/kubernetes-sigs/kueue/pull/8024)
