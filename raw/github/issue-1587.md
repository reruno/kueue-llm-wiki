---
kind: issue
number: 1587
title: "Add documentation page on preemption"
url: "https://github.com/kubernetes-sigs/kueue/issues/1587"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-01-16T11:38:21Z
updated: 2024-06-25T20:58:01Z
closed: 2024-06-25T20:57:59Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["alculquicondor", "mimowo", "tenzen-y"]
mentioned: ["alculquicondor", "mimowo", "mwielgus", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #1587: Add documentation page on preemption

## Description

**What would you like to be added**:

A page for documentation of preemption. Preferably with some examples and diagrams.

**Why is this needed**:

Currently, the only available documentation on preemption is API reference. This is hard to digest without supporting diagrams and examples.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Docs update

## Timeline

- 2024-01-16T11:38:22Z · @mimowo labels: added `kind/feature`

### 2024-01-16T11:40:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1587#issuecomment-1893575076)

cc @alculquicondor @mwielgus 
The remaining question is, do we want to as Concepts, Tasks, or idependent page, such as `Admission Checks`. 

I think we could go under "Tasks" as "Configure preemption".

- 2024-01-16T11:41:19Z · @mimowo referenced in issue [#1337](https://github.com/kubernetes-sigs/kueue/issues/1337)

### 2024-01-16T14:38:51Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1587#issuecomment-1893879749)

@mimowo We have documentation for the preemption here: https://kueue.sigs.k8s.io/docs/concepts/cluster_queue/#preemption

### 2024-01-16T14:47:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1587#issuecomment-1893896759)

@tenzen-y thank you! So, from the perspective of completing https://github.com/kubernetes-sigs/kueue/issues/1337 it should be enough to extend that page, right/

Still, I think it makes sense to keep the Issue open, because the page is pretty much just API. I imagine it would be nice to have the documentations with diagrams such as https://github.com/kubernetes-sigs/kueue/issues/1283#issuecomment-1834370396. WDYT?

### 2024-01-16T15:31:57Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1587#issuecomment-1893984119)

Yeah, a Task page would be great in the future, describing multiple scenarios.

### 2024-01-16T16:13:26Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1587#issuecomment-1894062103)

> @tenzen-y thank you! So, from the perspective of completing #1337 it should be enough to extend that page, right/

It's correct.

> Still, I think it makes sense to keep the Issue open, because the page is pretty much just API. I imagine it would be nice to have the documentations with diagrams such as [#1283 (comment)](https://github.com/kubernetes-sigs/kueue/issues/1283#issuecomment-1834370396). WDYT?

SGTM

- 2024-01-17T15:22:17Z · @mimowo referenced in PR [#1599](https://github.com/kubernetes-sigs/kueue/pull/1599)
- 2024-04-16T07:33:58Z · @mimowo referenced in issue [#1974](https://github.com/kubernetes-sigs/kueue/issues/1974)

### 2024-04-16T12:19:47Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1587#issuecomment-2058956592)

Another alternative would be a concept page under ClusterQueue?

### 2024-06-25T20:57:52Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1587#issuecomment-2189956114)

This is done in #2322

### 2024-06-25T20:57:56Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1587#issuecomment-2189956247)

/close

- 2024-06-25T20:57:59Z · @k8s-ci-robot closed this (completed)
- 2024-06-25T20:58:00Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1587#issuecomment-2189956393)
