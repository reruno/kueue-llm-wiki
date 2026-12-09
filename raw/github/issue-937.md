---
kind: issue
number: 937
title: "Add unit coverage for flavorassigner and scheduler when there are reclaimed pods"
url: "https://github.com/kubernetes-sigs/kueue/issues/937"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-06-30T14:07:58Z
updated: 2023-07-05T15:56:59Z
closed: 2023-07-05T15:56:59Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [942]
reactions: 0
comments: 1
---

# Issue #937: Add unit coverage for flavorassigner and scheduler when there are reclaimed pods

## Description

**What would you like to be cleaned**:

`.status.admission.podsetAssigment[*].Count` depend on the reclaimed pods.

Also cover in an integration test that:

1. admits a workload
2. completes/reclaims some pods
3. gets evicted
4. gets readmitted

**Why is this needed**:

Better coverage and also to verify if #934 is making the right assumptions.

## Timeline

- 2023-06-30T14:07:58Z · @alculquicondor labels: added `kind/cleanup`

### 2023-06-30T14:08:12Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/937#issuecomment-1614707670)

/assign @trasc

- 2023-06-30T14:08:13Z · @k8s-ci-robot assigned @trasc
- 2023-06-30T14:09:59Z · @alculquicondor referenced in PR [#934](https://github.com/kubernetes-sigs/kueue/pull/934)
- 2023-07-03T09:46:35Z · @trasc referenced in PR [#942](https://github.com/kubernetes-sigs/kueue/pull/942)
- 2023-07-05T15:57:00Z · @k8s-ci-robot closed this (completed)
