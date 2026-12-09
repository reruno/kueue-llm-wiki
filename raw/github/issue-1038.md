---
kind: issue
number: 1038
title: "Update workload when job changes before admission"
url: "https://github.com/kubernetes-sigs/kueue/issues/1038"
state: closed
state_reason: completed
author: "GhangZh"
author_association: CONTRIBUTOR
created: 2023-08-03T12:55:28Z
updated: 2023-10-31T16:38:47Z
closed: 2023-10-31T16:38:47Z
labels: ["kind/feature"]
milestone: null
assignees: ["yaroslava-serdiuk"]
participants: ["alculquicondor", "GhangZh", "trasc", "yaroslava-serdiuk"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1223]
reactions: 0
comments: 6
---

# Issue #1038: Update workload when job changes before admission

## Description

The current workload design is that if the configuration of workload and job is found to be inconsistent, the current workload will be deleted and re-created.

If there are some special scenarios where I need to change the job configuration, it will cause my job to be re-queued, which is not very reasonable from a product perspective, the expectation is that the workload will not be re-created but will change as the job changes.

## Timeline

- 2023-08-03T12:55:28Z · @GhangZh labels: added `kind/feature`

### 2023-08-03T14:54:58Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1038#issuecomment-1664142148)

Do you mean you would like to change the job while it's queued (suspended) or at any point?

### 2023-08-04T02:40:06Z · @GhangZh commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1038#issuecomment-1664893083)

> 
Yes, I'll modify it when the job is queued or suspended

### 2023-08-04T12:06:31Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1038#issuecomment-1665504026)

That sounds feasible.

@trasc, could you investigate if it's possible?

### 2023-08-04T12:18:34Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1038#issuecomment-1665519086)

Yes, it should be doable.
/assign

- 2023-08-04T12:18:36Z · @k8s-ci-robot assigned @trasc

### 2023-10-03T13:52:35Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1038#issuecomment-1745026339)

/assign

- 2023-10-03T13:52:37Z · @k8s-ci-robot assigned @yaroslava-serdiuk

### 2023-10-03T14:28:05Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1038#issuecomment-1745095521)

/unassign @trasc

- 2023-10-03T14:28:06Z · @k8s-ci-robot unassigned @trasc
- 2023-10-03T14:28:48Z · @alculquicondor changed the title from "Whether the workload needs to follow the job changes"
- 2023-10-18T19:11:20Z · @yaroslava-serdiuk referenced in PR [#1223](https://github.com/kubernetes-sigs/kueue/pull/1223)
- 2023-10-23T15:09:56Z · @alculquicondor referenced in issue [#1243](https://github.com/kubernetes-sigs/kueue/issues/1243)
- 2023-10-31T16:38:47Z · @k8s-ci-robot closed this (completed)
