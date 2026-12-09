---
kind: issue
number: 1750
title: "Set observedGeneration in Conditions"
url: "https://github.com/kubernetes-sigs/kueue/issues/1750"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-02-16T21:08:32Z
updated: 2024-04-16T06:48:07Z
closed: 2024-04-16T06:48:07Z
labels: ["kind/feature"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["alculquicondor", "tenzen-y", "trasc", "vladikkuzn"]
mentioned: ["trasc", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1939]
reactions: 2
comments: 5
---

# Issue #1750: Set observedGeneration in Conditions

## Description

**What would you like to be added**:

Set the .observedGeneration in conditions based on .metadata.generation, in all Kueue objects.

**Why is this needed**:

From the k8s docs:

```
observedGeneration represents the .metadata.generation that the condition was set based upon.
For instance, if .metadata.generation is currently 12, but the .status.conditions[x].observedGeneration is 9,
the condition is out of date with respect to the current state of the instance.
```

It could be useful for understanding whether Kueue might still have to do other operations on the object

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-02-16T21:08:32Z · @alculquicondor labels: added `kind/feature`

### 2024-02-16T21:08:56Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1750#issuecomment-1949338515)

/assign @trasc

- 2024-02-16T21:08:57Z · @k8s-ci-robot assigned @trasc
- 2024-04-02T17:32:51Z · @vladikkuzn referenced in PR [#1939](https://github.com/kubernetes-sigs/kueue/pull/1939)

### 2024-04-04T15:50:35Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1750#issuecomment-2037576110)

/assign @vladikkuzn

- 2024-04-04T15:50:37Z · @k8s-ci-robot (bot): @trasc: GitHub didn't allow me to assign the following users: vladikkuzn. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have commented on t… · [link](https://github.com/kubernetes-sigs/kueue/issues/1750#issuecomment-2037576260)

### 2024-04-04T16:04:16Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1750#issuecomment-2037616611)

/unassign @trasc

- 2024-04-04T16:04:18Z · @k8s-ci-robot unassigned @trasc

### 2024-04-08T09:23:59Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1750#issuecomment-2042274453)

/assign @vladikkuzn

- 2024-04-08T09:24:02Z · @k8s-ci-robot assigned @vladikkuzn
- 2024-04-16T06:48:07Z · @k8s-ci-robot closed this (completed)
- 2024-04-26T01:09:08Z · @vladikkuzn referenced in kubernetes/org issue [#4911](https://github.com/kubernetes/org/issues/4911)
