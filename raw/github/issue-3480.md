---
kind: issue
number: 3480
title: "TAS: Add e2e test Job which will have larger strcuture (multiple blocks and racks)"
url: "https://github.com/kubernetes-sigs/kueue/issues/3480"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-11-07T12:19:37Z
updated: 2024-11-15T09:58:54Z
closed: 2024-11-15T09:58:54Z
labels: ["kind/feature"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow"]
mentioned: ["mbobrovskyi", "mszadkow", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3538]
reactions: 1
comments: 3
---

# Issue #3480: TAS: Add e2e test Job which will have larger strcuture (multiple blocks and racks)

## Description

**What would you like to be added**:

Currently we only have a sanity e2e tests for TAS using a single node. 
Also, we should use JobSet & Job, as JobSet let's us have multiple pods.

For the started I think we can have 4 nodes: 2 blocks divided into 2 racks each, two nodes per rack.

I think we can have another job on test-infra for that, analogous as we do for multikueue.

**Why is this needed**:

With the current sanity tests we cannot test more complex scenarios. 
This is particularly important as users start report issues: https://github.com/kubernetes-sigs/kueue/issues/3211#issuecomment-2458900114

This is a follow up discussed under: https://github.com/kubernetes-sigs/kueue/pull/3284
and captured in the [spreadsheet](https://docs.google.com/spreadsheets/d/1MXCjKZtAfqBTb61bJo46u7jIUqRIlu1NrYj1L8Xz-UU/edit?resourcekey=0-gr1ML2A1Axi8s6Lxr-Zhlw&gid=0#gid=0)

## Timeline

- 2024-11-07T12:19:37Z · @mimowo labels: added `kind/feature`

### 2024-11-07T12:19:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3480#issuecomment-2462096919)

/assign @mszadkow 
tentatively
/cc @mbobrovskyi @tenzen-y

- 2024-11-07T12:20:01Z · @k8s-ci-robot assigned @mszadkow
- 2024-11-08T08:55:48Z · @mszadkow referenced in PR [#3489](https://github.com/kubernetes-sigs/kueue/pull/3489)

### 2024-11-08T09:05:01Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3480#issuecomment-2464179991)

I assume all of the nodes are part of 1 cluster.
There other options to consider, but I don't think it's the matter of this issue.

### 2024-11-08T09:11:15Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3480#issuecomment-2464192569)

Yes, one cluster

- 2024-11-14T10:38:40Z · @mszadkow referenced in kubernetes/test-infra PR [#33800](https://github.com/kubernetes/test-infra/pull/33800)
- 2024-11-14T20:46:37Z · @mszadkow referenced in PR [#3538](https://github.com/kubernetes-sigs/kueue/pull/3538)
- 2024-11-15T09:58:54Z · @k8s-ci-robot closed this (completed)
- 2024-11-15T10:05:40Z · @mszadkow referenced in PR [#3542](https://github.com/kubernetes-sigs/kueue/pull/3542)
