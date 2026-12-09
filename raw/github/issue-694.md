---
kind: issue
number: 694
title: "Use admitted condition to check if workload was admitted."
url: "https://github.com/kubernetes-sigs/kueue/issues/694"
state: closed
state_reason: completed
author: mcariatm
author_association: CONTRIBUTOR
created: 2023-04-13T09:02:29Z
updated: 2023-04-26T19:18:16Z
closed: 2023-04-26T19:18:16Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mcariatm"]
participants: ["alculquicondor", "mcariatm"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [717]
reactions: 0
comments: 2
---

# Issue #694: Use admitted condition to check if workload was admitted.

## Description

**What would you like to be cleaned**:
Use only one way to check admission. I propose checking condition.

**Why is this needed**:
Now are used 2 different ways to check if workload is admitted:
`wl.Status.Admission == nil`
and
`apimeta.IsStatusConditionTrue(wl.Status.Conditions, kueue.WorkloadAdmitted)`

## Timeline

- 2023-04-13T09:02:29Z · @mcariatm labels: added `kind/cleanup`

### 2023-04-13T13:46:35Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/694#issuecomment-1506992953)

+1 both in production and test code

### 2023-04-13T13:47:59Z · @mcariatm commented · [link](https://github.com/kubernetes-sigs/kueue/issues/694#issuecomment-1506995032)

/assign

- 2023-04-13T13:48:01Z · @k8s-ci-robot assigned @mcariatm
- 2023-04-24T14:23:30Z · @mcariatm referenced in PR [#717](https://github.com/kubernetes-sigs/kueue/pull/717)
- 2023-04-26T19:18:16Z · @k8s-ci-robot closed this (completed)
