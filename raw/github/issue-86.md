---
kind: issue
number: 86
title: "Brainstorm enhancing UX"
url: "https://github.com/kubernetes-sigs/kueue/issues/86"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-03-02T18:29:33Z
updated: 2022-04-10T15:40:57Z
closed: 2022-04-10T15:40:57Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["ahg-g", "alculquicondor", "ArangoGutierrez"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 4
---

# Issue #86: Brainstorm enhancing UX

## Description

We are adding more information to statuses of the various APIs we have (https://github.com/kubernetes-sigs/kueue/issues/7 and https://github.com/kubernetes-sigs/kueue/issues/5); but I am wondering what other UX-related enhancements we should pursue for the two personas: batch admin and batch user.

UX gets users excited about the system and I think should be a focal point as Kueue evolves.

## Timeline

- 2022-03-02T18:29:33Z · @ahg-g labels: added `kind/feature`

### 2022-03-02T19:07:19Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/86#issuecomment-1057281040)

- [ ] Prometheus integration for resource consumption of QueuedWorkloads / Queues

### 2022-03-28T13:00:44Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/86#issuecomment-1080619466)

A kubectl plugin will be quite useful here for both admins and users.

- 2022-03-28T19:01:52Z · @alculquicondor referenced in PR [#156](https://github.com/kubernetes-sigs/kueue/pull/156)

### 2022-03-28T21:23:41Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/86#issuecomment-1081165946)

I think we should update the QueuedWorkloadAdmitted condition to True in a best-effort basis.

This means that we don't need to do it in the scheduling cycle. But we can do it in the controller (we will get an event for the addition of the .spec.admission field).

### 2022-04-10T15:40:57Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/86#issuecomment-1094299338)

Created https://github.com/kubernetes-sigs/kueue/issues/201 and https://github.com/kubernetes-sigs/kueue/issues/199 to track updating the workload condition and adding metrics. Closing this one.

- 2022-04-10T15:40:57Z · @ahg-g closed this (completed)
