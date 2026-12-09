---
kind: issue
number: 301
title: "Avoid queueing workloads that don't match CQ namespaceSelector"
url: "https://github.com/kubernetes-sigs/kueue/issues/301"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-07-18T17:32:54Z
updated: 2022-08-12T18:48:35Z
closed: 2022-08-12T18:48:35Z
labels: ["kind/bug", "priority/important-soon"]
milestone: null
assignees: ["ahg-g"]
participants: ["ahg-g", "alculquicondor", "kerthcet"]
mentioned: ["ahg-g", "kerthcet"]
issue_type: null
parent: null
sub_issues: []
closed_by: [322]
reactions: 0
comments: 6
---

# Issue #301: Avoid queueing workloads that don't match CQ namespaceSelector

## Description

**What happened**:

Currently all workloads pointing to a CQ are queued irrespective whether or not they match the CQ's namespaceSelector. The selector is checked at scheduling time, which is quite late and causes two issues:
1. wastes scheduling cycles
2. more importantly, in strict fifo, such workloads will block other legitimate workloads from getting scheduled

**What you expected to happen**:

those workloads shouldn't be queued at all, they should stay in an inadmissible list until either CQ selector is changed or their namespace labels are updated to match the CQ.

The workload controller should take care of updating the workload controller with the reason for inadmissibility just like the case where the CQ is not existent.

## Timeline

- 2022-07-18T17:32:54Z · @ahg-g labels: added `kind/bug`
- 2022-07-18T17:33:18Z · @ahg-g referenced in PR [#300](https://github.com/kubernetes-sigs/kueue/pull/300)
- 2022-07-27T14:53:48Z · @ahg-g referenced in issue [#222](https://github.com/kubernetes-sigs/kueue/issues/222)

### 2022-08-09T10:24:59Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/301#issuecomment-1209198866)

/assign

As part of release 0.2.0

- 2022-08-09T10:25:00Z · @k8s-ci-robot assigned @kerthcet

### 2022-08-09T12:29:58Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/301#issuecomment-1209319616)

Thanks @kerthcet , I actually have a PR in the works for this. Do you mind taking the last validation bit related to CQ instead?

### 2022-08-09T14:37:20Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/301#issuecomment-1209467034)

Plz go ahead.

- 2022-08-10T20:15:47Z · @ahg-g referenced in PR [#322](https://github.com/kubernetes-sigs/kueue/pull/322)

### 2022-08-11T20:56:01Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/301#issuecomment-1212484116)

/priority important-soon

- 2022-08-11T20:56:03Z · @k8s-ci-robot labels: added `priority/important-soon`

### 2022-08-12T08:53:43Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/301#issuecomment-1212883602)

/unassign

- 2022-08-12T08:53:43Z · @k8s-ci-robot unassigned @kerthcet

### 2022-08-12T14:30:36Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/301#issuecomment-1213177101)

/assign @ahg-g

- 2022-08-12T14:30:37Z · @k8s-ci-robot assigned @ahg-g
- 2022-08-12T18:48:35Z · @k8s-ci-robot closed this (completed)
