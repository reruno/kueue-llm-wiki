---
kind: issue
number: 2021
title: "[MultiKueue] Report ClusterQueue as inactive (misconfigured) if not applied to all flavors"
url: "https://github.com/kubernetes-sigs/kueue/issues/2021"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-04-19T14:33:46Z
updated: 2024-04-25T18:11:35Z
closed: 2024-04-25T18:11:34Z
labels: ["kind/feature"]
milestone: null
assignees: ["IrvingMg"]
participants: ["alculquicondor", "IrvingMg", "mimowo", "trasc"]
mentioned: ["alculquicondor", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2047]
reactions: 0
comments: 3
---

# Issue #2021: [MultiKueue] Report ClusterQueue as inactive (misconfigured) if not applied to all flavors

## Description

**What would you like to be added**:

Fail validation for ClusterQueue in case the MultiKueue admission check is configured only for a subset of flavors. 
This can be now done with a similar mechanism to this: https://github.com/kubernetes-sigs/kueue/issues/1913. 

**Why is this needed**:

The managedBy field is immutable, so we cannot change it per flavor. 
To fail fast and avoid debugging of customer issues when using MultiKueue for a subset of flavors.

**Proposed approach**

A mechanism similar to this one: https://github.com/kubernetes-sigs/kueue/pull/1635

## Timeline

- 2024-04-19T14:33:46Z · @mimowo labels: added `kind/feature`

### 2024-04-19T14:34:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2021#issuecomment-2066715035)

/assign @trasc 
/cc @alculquicondor

- 2024-04-19T14:34:04Z · @k8s-ci-robot assigned @trasc

### 2024-04-22T08:25:10Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2021#issuecomment-2068792529)

/assign

- 2024-04-22T08:25:12Z · @k8s-ci-robot assigned @IrvingMg
- 2024-04-22T08:45:54Z · @mimowo changed the title from "[MultiKueue] Report ClusterQueue as inactive (miconfigured) if not applied to all flavors"

### 2024-04-22T14:45:08Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2021#issuecomment-2069724741)

as a clarification: an admission check applies to all flavors if the list in `onFlavors` is empty.

- 2024-04-23T22:07:45Z · @IrvingMg referenced in PR [#2047](https://github.com/kubernetes-sigs/kueue/pull/2047)
- 2024-04-25T14:56:04Z · @trasc unassigned @trasc
- 2024-04-25T18:11:35Z · @k8s-ci-robot closed this (completed)
- 2024-09-19T12:45:38Z · @mimowo referenced in issue [#3094](https://github.com/kubernetes-sigs/kueue/issues/3094)
