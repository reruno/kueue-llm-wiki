---
kind: issue
number: 234
title: "Trigger the movement of workload in ClusterQueue by ns event"
url: "https://github.com/kubernetes-sigs/kueue/issues/234"
state: closed
state_reason: completed
author: denkensk
author_association: MEMBER
created: 2022-04-29T04:11:34Z
updated: 2022-07-18T18:25:16Z
closed: 2022-07-18T18:25:16Z
labels: ["kind/bug", "kind/feature", "priority/critical-urgent"]
milestone: null
assignees: ["denkensk", "ahg-g"]
participants: ["ahg-g", "alculquicondor", "denkensk"]
mentioned: ["ahg-g", "denkensk"]
issue_type: null
parent: null
sub_issues: []
closed_by: [300]
reactions: 0
comments: 11
---

# Issue #234: Trigger the movement of workload in ClusterQueue by ns event

## Description

**What would you like to be added**:
Watch the event of ns and trigger the movement of workload in ClusterQueue with BestFIFO.

**Why is this needed**:
https://github.com/kubernetes-sigs/kueue/pull/227#discussion_r854973997_

## Timeline

- 2022-04-29T04:11:34Z · @denkensk labels: added `kind/feature`
- 2022-04-30T14:48:46Z · @denkensk referenced in PR [#227](https://github.com/kubernetes-sigs/kueue/pull/227)

### 2022-04-30T20:33:05Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/234#issuecomment-1114049833)

/kind bug

- 2022-04-30T20:33:07Z · @k8s-ci-robot labels: added `kind/bug`
- 2022-04-30T20:33:33Z · @k8s-ci-robot (bot): @ahg-g: The label(s) `priority/important-critical` cannot be applied, because the repository doesn't have them. · [link](https://github.com/kubernetes-sigs/kueue/issues/234#issuecomment-1114049902)
- 2022-04-30T20:35:53Z · @ahg-g referenced in issue [#222](https://github.com/kubernetes-sigs/kueue/issues/222)

### 2022-05-02T13:39:54Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/234#issuecomment-1114896121)

/priority critical-urgent

- 2022-05-02T13:39:55Z · @k8s-ci-robot labels: added `priority/critical-urgent`

### 2022-05-02T23:02:22Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/234#issuecomment-1115448661)

/assign

- 2022-05-02T23:02:23Z · @k8s-ci-robot assigned @ahg-g

### 2022-05-03T01:04:46Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/234#issuecomment-1115515282)

Actually @denkensk do you want to take this one?

### 2022-05-03T01:10:06Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/234#issuecomment-1115517519)

Yes, you can assign it to me.  @ahg-g

### 2022-05-03T02:32:59Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/234#issuecomment-1115556116)

/assign @denkensk

- 2022-05-03T02:33:00Z · @k8s-ci-robot assigned @denkensk

### 2022-05-03T02:33:10Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/234#issuecomment-1115556179)

/unassign

- 2022-05-03T02:33:11Z · @k8s-ci-robot unassigned @ahg-g

### 2022-06-15T10:56:02Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/234#issuecomment-1156322248)

@denkensk any progress on this one?

### 2022-06-15T12:28:08Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/234#issuecomment-1156409198)

> @denkensk any progress on this one?

@ahg-g  Sorry. I didn't have enough time last month. Will continue working on this this week.

### 2022-07-15T14:27:20Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/234#issuecomment-1185600711)

/assign

- 2022-07-15T14:27:21Z · @k8s-ci-robot assigned @ahg-g
- 2022-07-15T17:24:55Z · @ahg-g referenced in PR [#300](https://github.com/kubernetes-sigs/kueue/pull/300)
- 2022-07-18T18:25:16Z · @k8s-ci-robot closed this (completed)
