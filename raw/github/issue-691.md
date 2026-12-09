---
kind: issue
number: 691
title: "Make integration config more flexible."
url: "https://github.com/kubernetes-sigs/kueue/issues/691"
state: closed
state_reason: completed
author: trasc
author_association: MEMBER
created: 2023-04-12T06:14:16Z
updated: 2023-04-27T20:04:17Z
closed: 2023-04-27T20:04:17Z
labels: ["kind/feature"]
milestone: null
assignees: ["trasc"]
participants: ["trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [695]
reactions: 0
comments: 1
---

# Issue #691: Make integration config more flexible.

## Description

**What would you like to be added**:

Currently, restringing the available jobs integration is done in a herdcoded linear flow.

https://github.com/kubernetes-sigs/kueue/blob/dc1bed47e1abf36303f58cf42e9a1fe94ad998ac/main.go#L183-L223

Before this starts growing too much, maybe we can replace with a loop.

We can have some RegisterIntegration method that is called from the init() function of each integration's package.

Then the main goes over all the registered integrations, checks if they are enabled before calling the constructor. Otherwise it creates the noop webhook.

**Why is this needed**:

Simplifies the addition of new integration and keep the code cleaner. 

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-04-12T06:14:16Z · @trasc labels: added `kind/feature`
- 2023-04-12T06:16:35Z · @trasc referenced in PR [#667](https://github.com/kubernetes-sigs/kueue/pull/667)

### 2023-04-12T14:56:57Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/691#issuecomment-1505424871)

/assign

- 2023-04-12T14:56:59Z · @k8s-ci-robot assigned @trasc
- 2023-04-13T12:30:56Z · @trasc referenced in PR [#695](https://github.com/kubernetes-sigs/kueue/pull/695)
- 2023-04-27T20:04:17Z · @k8s-ci-robot closed this (completed)
