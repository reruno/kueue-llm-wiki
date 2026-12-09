---
kind: issue
number: 562
title: "validate the queue-name annotation"
url: "https://github.com/kubernetes-sigs/kueue/issues/562"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2023-02-14T16:12:18Z
updated: 2023-02-15T18:12:35Z
closed: 2023-02-15T18:12:35Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [570]
reactions: 0
comments: 0
---

# Issue #562: validate the queue-name annotation

## Description

**What would you like to be cleaned**:

Add validation to the queue-name annotation, similarly as to the parent-workload annotation.
Discussion comment: https://github.com/kubernetes-sigs/kueue/pull/561#discussion_r1105916498

**Why is this needed**:

To make sure that only valid CRD names are used as values to the annotation

## Timeline

- 2023-02-14T16:12:18Z · @mimowo labels: added `kind/cleanup`
- 2023-02-14T16:12:33Z · @mimowo referenced in PR [#561](https://github.com/kubernetes-sigs/kueue/pull/561)
- 2023-02-15T08:07:13Z · @mimowo referenced in PR [#570](https://github.com/kubernetes-sigs/kueue/pull/570)
- 2023-02-15T18:12:36Z · @k8s-ci-robot closed this (completed)
