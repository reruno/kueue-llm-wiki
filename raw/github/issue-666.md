---
kind: issue
number: 666
title: "Support for RayJob"
url: "https://github.com/kubernetes-sigs/kueue/issues/666"
state: closed
state_reason: completed
author: mwielgus
author_association: MEMBER
created: 2023-03-31T13:27:28Z
updated: 2023-05-24T19:12:52Z
closed: 2023-05-24T19:12:52Z
labels: ["kind/feature"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "mwielgus", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [667]
reactions: 1
comments: 3
---

# Issue #666: Support for RayJob

## Description

**What would you like to be added**:

Kueue support for RayJob - https://ray-project.github.io/kuberay/guidance/rayjob/

**Why is this needed**:

Ray is one of the most popular AI/ML frameworks out there and with RayJob it fits nicely into Kueue model.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-03-31T13:27:29Z · @mwielgus labels: added `kind/feature`
- 2023-03-31T14:21:00Z · @mwielgus referenced in issue [#636](https://github.com/kubernetes-sigs/kueue/issues/636)
- 2023-03-31T14:39:12Z · @trasc referenced in PR [#667](https://github.com/kubernetes-sigs/kueue/pull/667)

### 2023-04-05T11:09:21Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/666#issuecomment-1497310498)

/assign

- 2023-04-05T11:09:23Z · @k8s-ci-robot assigned @trasc

### 2023-05-10T15:05:14Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/666#issuecomment-1542374853)

ref https://github.com/ray-project/kuberay/pull/926
It looks like it's almost ready to merge

### 2023-05-10T15:07:17Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/666#issuecomment-1542378382)

> ref [ray-project/kuberay#926](https://github.com/ray-project/kuberay/pull/926) It looks like it's almost ready to merge

I'll rebase and rework #667 as soon as it is.

- 2023-05-18T15:21:39Z · @trasc referenced in PR [#780](https://github.com/kubernetes-sigs/kueue/pull/780)
- 2023-05-24T19:12:52Z · @k8s-ci-robot closed this (completed)
