---
kind: issue
number: 639
title: "Graduate ComponentConfig API version to beta"
url: "https://github.com/kubernetes-sigs/kueue/issues/639"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2023-03-16T05:24:10Z
updated: 2023-03-17T17:59:18Z
closed: 2023-03-17T17:59:18Z
labels: ["kind/feature"]
milestone: null
assignees: ["tenzen-y"]
participants: ["alculquicondor", "kerthcet", "tenzen-y"]
mentioned: ["alculquicondor", "kerthcet"]
issue_type: null
parent: null
sub_issues: []
closed_by: [641]
reactions: 0
comments: 5
---

# Issue #639: Graduate ComponentConfig API version to beta

## Description

**What would you like to be added**:
I would like to graduate the `config.kueue.x-k8s.io` to `v1beta1`.

**Why is this needed**:
Currently, we use v1beta1 API for `kueue.x-k8s.io` (e.g., clusterQueue), and the API is production ready.
So it is better to graduate also `config.kueue.x-k8s.io` to beta API so that we declare the whole of Kueue is production ready. 

Maybe, there is no need to make any breaking changes to the `config.kueue.x-k8s.io`, unlike when we migrated `kueue.x-k8s.io` from v1alpha2 to v1beta1.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-03-16T05:24:10Z · @tenzen-y labels: added `kind/feature`

### 2023-03-16T05:24:47Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/639#issuecomment-1471338126)

cc: @kerthcet @alculquicondor

### 2023-03-16T06:25:02Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/639#issuecomment-1471389996)

I think the config version has no strong correlation with the api version, but graduate to beta to mark it not in experiment seems necessary before we release v0.3?

### 2023-03-16T06:36:20Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/639#issuecomment-1471399205)

> I think the config version has no strong correlation with the api version,

I guess it's ok just to change the API version to v1beta1.

> graduate to beta to mark it not in experiment seems necessary

Yes, it is worth it.

> before we release v0.3?

I think it is better before we release v0.3.

### 2023-03-16T13:08:30Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/639#issuecomment-1471924644)

We haven't had any changes, so it should be good to graduate.

### 2023-03-16T13:28:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/639#issuecomment-1471956161)

Let me tackle this issue.

/assign

- 2023-03-16T13:28:52Z · @k8s-ci-robot assigned @tenzen-y
- 2023-03-16T18:32:28Z · @tenzen-y referenced in PR [#641](https://github.com/kubernetes-sigs/kueue/pull/641)
- 2023-03-17T17:59:19Z · @k8s-ci-robot closed this (completed)
