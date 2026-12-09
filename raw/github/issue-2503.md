---
kind: issue
number: 2503
title: "Needs based queue selection"
url: "https://github.com/kubernetes-sigs/kueue/issues/2503"
state: closed
state_reason: not_planned
author: "KPostOffice"
author_association: CONTRIBUTOR
created: 2024-06-28T20:09:51Z
updated: 2024-11-25T22:22:16Z
closed: 2024-11-25T22:22:15Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["KPostOffice"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 4
---

# Issue #2503: Needs based queue selection

## Description

**What would you like to be added**:

If I have multiple queues available to me, I would like to have the ability to choose a queue based off of labels indicating capabilities provided by that queue.

**Why is this needed**:

I have nodes which all provide a number of `nvidia.com/gpu`. Not captured in this is the GPU model provided by this node. I can create ClusterQueues which only have resource flavors that point at specific models. I would like the ability to label these ClusterQueues with the models and any other specifics about the ClusterQueues. Then, within a workload I would like to be able to specify these labels i.e.:

```
...
  selectors:
  - listType: allOf
    labels: [CUDAXX]
  - listType: oneOf
    labels: [A100, H100] 
```
or

```
...
  selectors:
  - listType: NoneOf
    labels: [GPU] 
```

**Completion requirements**:
API change for ClusterQueues/LocalQueues allowing for labeling based off of provided capabilities and changes to scheduling algorithm to allow for labels based scheduling.

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-06-28T20:09:51Z · @KPostOffice labels: added `kind/feature`
- 2024-09-26T20:35:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2503#issuecomment-2377887243)
- 2024-09-26T20:35:24Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-10-26T21:22:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/2503#issuecomment-2439740423)
- 2024-10-26T21:22:50Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2024-11-25T22:22:11Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/2503#issuecomment-2499156764)
- 2024-11-25T22:22:15Z · @k8s-ci-robot closed this (not_planned)
- 2024-11-25T22:22:16Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/2503#issuecomment-2499156866)
