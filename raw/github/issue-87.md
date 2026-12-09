---
kind: issue
number: 87
title: "Introduce a single heap for per ClusterQueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/87"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-03-02T18:56:29Z
updated: 2022-03-10T19:35:20Z
closed: 2022-03-10T17:39:38Z
labels: ["kind/feature"]
milestone: null
assignees: ["alculquicondor"]
participants: ["alculquicondor", "ArangoGutierrez"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [97]
reactions: 0
comments: 4
---

# Issue #87: Introduce a single heap for per ClusterQueue

## Description

To prevent users from hijacking a Capacity by creating multiple Queues, we should have a single heap for a Capacity (spin off from https://github.com/kubernetes-sigs/kueue/pull/80#issuecomment-1057015439)

/kind feature

## Timeline

- 2022-03-02T18:56:30Z · @k8s-ci-robot labels: added `kind/feature`

### 2022-03-02T18:56:34Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/87#issuecomment-1057271947)

/assign

- 2022-03-02T18:56:35Z · @k8s-ci-robot assigned @alculquicondor
- 2022-03-02T18:57:45Z · @alculquicondor referenced in issue [#85](https://github.com/kubernetes-sigs/kueue/issues/85)
- 2022-03-03T14:07:44Z · @alculquicondor referenced in issue [#91](https://github.com/kubernetes-sigs/kueue/issues/91)
- 2022-03-03T14:08:59Z · @alculquicondor referenced in issue [#63](https://github.com/kubernetes-sigs/kueue/issues/63)
- 2022-03-07T22:04:15Z · @alculquicondor referenced in PR [#97](https://github.com/kubernetes-sigs/kueue/pull/97)

### 2022-03-08T01:34:24Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/87#issuecomment-1061315501)

/retitle  Introduce a single heap for per ClusterQueue

- 2022-03-08T01:34:25Z · @k8s-ci-robot changed the title from "Introduce a single heap per Capacity/ClusterQueue"
- 2022-03-10T17:39:38Z · @k8s-ci-robot closed this (completed)

### 2022-03-10T19:25:47Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/87#issuecomment-1064412204)

Maybe I am confused but after this issue is closed, what is left for kueue.queue to hold? 

is just a pointer to ClusterQueue , now that the head moved from Queue to Cluster Queue I don't see a point on having a Queue controller

- 2022-03-10T19:30:55Z · @ArangoGutierrez referenced in issue [#113](https://github.com/kubernetes-sigs/kueue/issues/113)

### 2022-03-10T19:35:20Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/87#issuecomment-1064421282)

https://github.com/kubernetes-sigs/kueue/pull/80#issuecomment-1055570571
