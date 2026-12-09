---
kind: issue
number: 777
title: "Document how to integrate a custom Job with Kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/777"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-05-16T19:43:28Z
updated: 2023-08-14T12:35:22Z
closed: 2023-08-14T12:35:22Z
labels: []
milestone: null
assignees: []
participants: ["alculquicondor", "kerthcet", "tenzen-y"]
mentioned: ["binl233", "kerthcet", "mcariatm", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1016]
reactions: 2
comments: 2
---

# Issue #777: Document how to integrate a custom Job with Kueue

## Description

We have successfully integrated Kueue with MPIJob and we are in the process of integrating JobSet and RayJob.
It would be useful to document what needs to be done in user docs.

cc @trasc @mcariatm @kerthcet

## Timeline

### 2023-05-16T19:48:12Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/777#issuecomment-1550268313)

As a next step, creating a separate controller to integrate frameworks would be good.

- 2023-05-31T03:20:46Z · @tenzen-y referenced in PR [#771](https://github.com/kubernetes-sigs/kueue/pull/771)

### 2023-07-19T05:53:06Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/777#issuecomment-1641458870)

I think this is still valid, so /assign @BinL233

- 2023-07-25T07:31:20Z · @BinL233 referenced in PR [#1016](https://github.com/kubernetes-sigs/kueue/pull/1016)
- 2023-07-28T10:29:19Z · @BinL233 referenced in PR [#1022](https://github.com/kubernetes-sigs/kueue/pull/1022)
- 2023-08-14T12:35:22Z · @k8s-ci-robot closed this (completed)
