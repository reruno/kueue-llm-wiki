---
kind: issue
number: 4136
title: "Fair sharing mechanism without preemptions"
url: "https://github.com/kubernetes-sigs/kueue/issues/4136"
state: closed
state_reason: completed
author: mwielgus
author_association: MEMBER
created: 2025-02-03T14:24:38Z
updated: 2025-05-15T17:31:39Z
closed: 2025-05-15T17:31:37Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["mimowo", "mwielgus", "tenzen-y"]
mentioned: ["mwielgus"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4252, 4687]
reactions: 0
comments: 7
---

# Issue #4136: Fair sharing mechanism without preemptions

## Description

**What would you like to be added**:

An admission-time mechanism to fair share unused resources without preemptions.

**Why is this needed**:

The current fair sharing approach enforces fair sharing via preemptions. Workloads from CQ that is consuming more shared resources are preempted in favor of workloads that is consuming less. This however has couple of drawbacks:

* Doesn't work in a situation when preemptions are not recommended.
* Doesn't allow stable admission of large (like consuming more than 1/Nth) amount of shared resources. 

A new, complementary mechanism is needed to address these needs.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-02-03T14:24:38Z · @mwielgus labels: added `kind/feature`

### 2025-02-05T08:16:18Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4136#issuecomment-2636032812)

@mwielgus What is this expectation instead of preemption? Do we want to scale out cluster to have fair sharing instead of preemption? Or do we want to restrict Job admission based on the fair share policy even if the cluster has unused resources?

- 2025-02-12T23:35:50Z · @mwielgus referenced in PR [#4252](https://github.com/kubernetes-sigs/kueue/pull/4252)
- 2025-03-19T12:51:47Z · @PBundyra referenced in PR [#4687](https://github.com/kubernetes-sigs/kueue/pull/4687)
- 2025-04-16T11:55:08Z · @mimowo referenced in issue [#5002](https://github.com/kubernetes-sigs/kueue/issues/5002)
- 2025-04-24T11:12:33Z · @k8s-ci-robot closed this (completed)

### 2025-04-24T11:14:49Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4136#issuecomment-2827237684)

/reopen 
This was closed by the robot, based on the tag in KEP PR, we still need implementation and docs 🙂

- 2025-04-24T11:14:53Z · @k8s-ci-robot reopened this
- 2025-04-24T11:14:54Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4136#issuecomment-2827237873)
- 2025-05-07T17:47:28Z · @k8s-ci-robot closed this (completed)

### 2025-05-07T17:51:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4136#issuecomment-2859606844)

Reopening to keep track about the docs update.
/reopen

- 2025-05-07T17:51:24Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4136#issuecomment-2859607083)
- 2025-05-07T17:51:24Z · @k8s-ci-robot reopened this

### 2025-05-15T17:31:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4136#issuecomment-2884574235)

/close
I opened the follow up issue for documentation: https://github.com/kubernetes-sigs/kueue/issues/5262

- 2025-05-15T17:31:37Z · @k8s-ci-robot closed this (completed)
- 2025-05-15T17:31:38Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4136#issuecomment-2884574493)
