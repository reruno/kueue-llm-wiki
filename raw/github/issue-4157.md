---
kind: issue
number: 4157
title: "dry-run jobs"
url: "https://github.com/kubernetes-sigs/kueue/issues/4157"
state: closed
state_reason: not_planned
author: "brian316"
author_association: NONE
created: 2025-02-05T16:46:48Z
updated: 2025-07-05T18:58:47Z
closed: 2025-07-05T18:58:46Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["brian316"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 2
comments: 4
---

# Issue #4157: dry-run jobs

## Description

**What would you like to be added**:

A dry-run flag or some method to test which `ResourceFlavor` a job would be scheduled to if they have the available resources.

**Why is this needed**:

Programmatically enumerate which nodes a job will be scheduled on in a pool of resources in the `ClustereQueue`. Helps with decision making of a resource type in a pool of resources (for example different gpu types like A100 vs V100). This may also help in situations where no `ResourceFlavor` in the queue meets the job resource requirements.

In these situations I have to parse the kube api for `workloads` and have to infer because it does not have the data to determine this.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ x ] Design doc
- [ x ] API change
- [ x ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-02-05T16:46:48Z · @brian316 labels: added `kind/feature`
- 2025-05-06T17:20:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4157#issuecomment-2855362570)
- 2025-05-06T17:20:20Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-06-05T18:13:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4157#issuecomment-2945559784)
- 2025-06-05T18:13:07Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-07-05T18:58:42Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4157#issuecomment-3039735600)
- 2025-07-05T18:58:46Z · @k8s-ci-robot closed this (not_planned)
- 2025-07-05T18:58:47Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4157#issuecomment-3039736229)
