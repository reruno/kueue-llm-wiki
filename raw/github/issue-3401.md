---
kind: issue
number: 3401
title: "TAS: exclude non-ready nodes from scheduling"
url: "https://github.com/kubernetes-sigs/kueue/issues/3401"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-10-31T13:05:48Z
updated: 2024-11-04T14:45:30Z
closed: 2024-11-04T14:45:30Z
labels: ["kind/feature"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow"]
mentioned: ["mbobrovskyi", "mszadkow", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3413]
reactions: 0
comments: 3
---

# Issue #3401: TAS: exclude non-ready nodes from scheduling

## Description

**What would you like to be added**:

Exclude non-ready nodes from scheduling.

This can be done here: https://github.com/kubernetes-sigs/kueue/blob/355fab3a2274fb257243d1bf1cf69e914354f071/pkg/cache/tas_flavor.go#L110 based on the status condition. Only Ready=True means include in scheduling calculations. Otherwise add a log line that it is excluded.

The reference https://kubernetes.io/docs/reference/node/node-status/#condition: 
`True if the node is healthy and ready to accept pods, False if the node is not healthy and is not accepting pods, and Unknown if the node controller has not heard from the node in the last node-monitor-grace-period (default is 40 seconds)`. 

**Why is this needed**:

Non-ready nodes are excluded by kube-scheduler so including them in TAS can be considered a bug - they will not be able to use in practice, and the pods will not schedule.

## Timeline

- 2024-10-31T13:05:48Z · @mimowo labels: added `kind/feature`

### 2024-10-31T13:06:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3401#issuecomment-2449799702)

cc @tenzen-y

### 2024-10-31T13:08:15Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3401#issuecomment-2449804103)

cc @mszadkow @mbobrovskyi

### 2024-11-01T10:39:07Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3401#issuecomment-2451669899)

/assign

- 2024-11-01T10:39:09Z · @k8s-ci-robot assigned @mszadkow
- 2024-11-01T12:10:38Z · @mszadkow referenced in PR [#3413](https://github.com/kubernetes-sigs/kueue/pull/3413)
- 2024-11-04T14:45:30Z · @k8s-ci-robot closed this (completed)
