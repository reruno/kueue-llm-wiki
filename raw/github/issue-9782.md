---
kind: issue
number: 9782
title: "TAS: improve performance of the addNode function"
url: "https://github.com/kubernetes-sigs/kueue/issues/9782"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-03-10T11:55:35Z
updated: 2026-03-11T08:09:36Z
closed: 2026-03-11T08:09:36Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9791]
reactions: 0
comments: 1
---

# Issue #9782: TAS: improve performance of the addNode function

## Description

**What would you like to be cleaned**:

The addNode function is pretty simple https://github.com/kubernetes-sigs/kueue/blob/5fd2aa1291aa02429b2770a3dd474bf4455325af/pkg/cache/scheduler/tas_flavor_snapshot.go#L156-L177

Yet, the function shows up on the pprof graphs, see:
- https://github.com/kubernetes-sigs/kueue/issues/9337
- https://github.com/kubernetes-sigs/kueue/pull/9712#issuecomment-4023895532

I think we could easily optimize the case when `kubernetes.io/hostname` is the lowest level. This would help to reduce the time spent 2x based on : 

<img width="358" height="398" alt="Image" src="https://github.com/user-attachments/assets/27550ca2-879e-4e18-ba10-925fe33370d9" />

**Why is this needed**:

To improve TAS performance for snapshot building.

## Timeline

- 2026-03-10T11:55:36Z · @mimowo labels: added `kind/cleanup`

### 2026-03-10T11:55:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9782#issuecomment-4030849052)

/assign @mbobrovskyi 
tentatively

- 2026-03-10T11:55:58Z · @k8s-ci-robot assigned @mbobrovskyi
- 2026-03-10T11:56:38Z · @mimowo referenced in issue [#9715](https://github.com/kubernetes-sigs/kueue/issues/9715)
- 2026-03-10T17:04:37Z · @mimowo referenced in PR [#9791](https://github.com/kubernetes-sigs/kueue/pull/9791)
- 2026-03-11T08:09:37Z · @k8s-ci-robot closed this (completed)
