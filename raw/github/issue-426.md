---
kind: issue
number: 426
title: "Document how Kueue works with cluster-autoscaler"
url: "https://github.com/kubernetes-sigs/kueue/issues/426"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-11-16T19:40:44Z
updated: 2025-08-03T17:55:16Z
closed: 2025-08-03T17:55:15Z
labels: ["help wanted", "kind/cleanup", "kind/documentation"]
milestone: null
assignees: []
participants: ["alculquicondor", "kannon92", "kerthcet"]
mentioned: ["mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 5
---

# Issue #426: Document how Kueue works with cluster-autoscaler

## Description

**What would you like to be cleaned**:

We claim that Kueue can be used alongside CA, but we don't explain how. Perhaps a version of theory of operation in bit.ly/kueue-apis could help.

/kind documentation

**Why is this needed**:

We got a [question in slack](https://kubernetes.slack.com/archives/C032ZE66A2X/p1668590719134009) about this, where the user story was:

> I guess my suggestion/story would be, I would like a jobs node pool in my cluster to be auto scalable with min: 0 nodes and max: (my budget limit, or a sane guardrail). And as my node pool hits its max nodes, have the jobs queue up for placement.

Which is exactly what kueue is meant to do.

## Timeline

- 2022-11-16T19:40:44Z · @alculquicondor labels: added `kind/cleanup`
- 2022-11-16T19:40:46Z · @k8s-ci-robot labels: added `kind/documentation`, `help wanted`

### 2022-11-16T19:40:53Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/426#issuecomment-1317573862)

/help

- 2022-11-16T19:40:54Z · @k8s-ci-robot (bot): @alculquicondor: This request has been marked as needing help from a contributor. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are t… · [link](https://github.com/kubernetes-sigs/kueue/issues/426#issuecomment-1317573887)

### 2022-11-24T02:50:31Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/426#issuecomment-1325880329)

Not only cluster-autoscaler, I think we can also mention the relationship with other components, especially kube-scheduler, we have users had this confusion, see https://kubernetes.slack.com/archives/C032ZE66A2X/p1669212423358399?thread_ts=1669137423.710669&cid=C032ZE66A2X

### 2025-08-03T17:55:10Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/426#issuecomment-3148601390)

@mimowo @tenzen-y I think we can close this issue. We have documentation on ProvisionRequests so I think this is sufficient.

/close

- 2025-08-03T17:55:15Z · @k8s-ci-robot closed this (completed)
- 2025-08-03T17:55:16Z · @k8s-ci-robot (bot): @kannon92: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/426#issuecomment-3148601446)
