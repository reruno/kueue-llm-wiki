---
kind: issue
number: 199
title: "Add ClusterQueue and Queue Metrics"
url: "https://github.com/kubernetes-sigs/kueue/issues/199"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-04-09T23:10:53Z
updated: 2022-08-09T18:27:50Z
closed: 2022-08-09T17:36:37Z
labels: ["kind/feature", "priority/important-soon", "kind/ux", "kind/productionization"]
milestone: null
assignees: ["alculquicondor"]
participants: ["ahg-g", "alculquicondor", "kerthcet"]
mentioned: ["alculquicondor", "kerthcet"]
issue_type: null
parent: null
sub_issues: []
closed_by: [315]
reactions: 0
comments: 10
---

# Issue #199: Add ClusterQueue and Queue Metrics

## Description

**What would you like to be added**:

Metrics to track:
1. [x] Queue/ClusterQueue pending workloads (gauge) 
2. [x] Queue/ClusterQueue admitted workloads (gauge) 
3. [x] Admission cycle latency (histogram)
4. [x] Workload waiting time in the queue (histogram)

what else?

## Timeline

- 2022-04-09T23:10:53Z · @ahg-g labels: added `kind/feature`, `priority/important-soon`
- 2022-04-10T15:40:57Z · @ahg-g referenced in issue [#86](https://github.com/kubernetes-sigs/kueue/issues/86)
- 2022-04-13T01:49:21Z · @ahg-g changed the title from "ClusterQueue and Queue Metrics"
- 2022-04-13T02:01:14Z · @ahg-g labels: added `kind/ux`, `kind/productionization`
- 2022-04-15T14:38:25Z · @ahg-g referenced in issue [#222](https://github.com/kubernetes-sigs/kueue/issues/222)

### 2022-04-26T08:36:01Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/199#issuecomment-1109513540)

/assign

- 2022-04-26T08:36:03Z · @k8s-ci-robot assigned @kerthcet

### 2022-04-26T13:48:13Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/199#issuecomment-1109820849)

Oops, I forgot to put my name on this. I was already working on it. I hope you don't mind @kerthcet?

### 2022-04-26T14:03:36Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/199#issuecomment-1109838996)

Plz go ahead.

### 2022-04-26T14:13:14Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/199#issuecomment-1109849803)

/unassign
/assign @alculquicondor

- 2022-04-26T14:13:15Z · @k8s-ci-robot unassigned @kerthcet
- 2022-04-26T14:13:16Z · @k8s-ci-robot assigned @alculquicondor

### 2022-04-26T14:19:53Z · @kerthcet commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/199#issuecomment-1109857608)

I have nearly finished the `Queue/ClusterQueue pending workloads (gauge)`, some tests left. if you haven't work on this one, I can finish this one to prevent redundant works. If not, please forget what I said.

### 2022-04-26T14:42:46Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/199#issuecomment-1109884808)

/assign

- 2022-04-27T18:43:33Z · @alculquicondor referenced in PR [#233](https://github.com/kubernetes-sigs/kueue/pull/233)
- 2022-04-29T16:09:43Z · @alculquicondor referenced in PR [#237](https://github.com/kubernetes-sigs/kueue/pull/237)

### 2022-05-07T09:16:48Z · @ahg-g commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/199#issuecomment-1120172755)

Aldo, I guess the following represents progress on this issue, correct?

1. [x] Queue/ClusterQueue pending workloads (gauge) 
2. [x] Admission cycle latency (histogram)
3. [x] Queue/ClusterQueue admitted workloads (gauge) 
4. [ ] Workload waiting time in the queue (histogram)

### 2022-05-09T16:54:05Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/199#issuecomment-1121343348)

correct, thanks

- 2022-05-12T18:28:27Z · @alculquicondor referenced in issue [#259](https://github.com/kubernetes-sigs/kueue/issues/259)
- 2022-07-07T18:24:59Z · @alculquicondor referenced in PR [#291](https://github.com/kubernetes-sigs/kueue/pull/291)

### 2022-07-18T13:44:58Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/199#issuecomment-1187471065)

@alculquicondor are you planning to add workload waiting time?

### 2022-07-18T14:23:05Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/199#issuecomment-1187562798)

yes. But feel free to take that if you have time this week. Otherwise I'll do it next week.

- 2022-08-08T20:53:05Z · @alculquicondor referenced in PR [#315](https://github.com/kubernetes-sigs/kueue/pull/315)
- 2022-08-09T17:36:38Z · @k8s-ci-robot closed this (completed)
