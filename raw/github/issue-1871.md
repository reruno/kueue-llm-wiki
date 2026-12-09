---
kind: issue
number: 1871
title: "Backfilling when provisioningrequest adds nodes to the cluster"
url: "https://github.com/kubernetes-sigs/kueue/issues/1871"
state: closed
state_reason: not_planned
author: "asm582"
author_association: CONTRIBUTOR
created: 2024-03-20T14:44:19Z
updated: 2024-08-24T22:18:39Z
closed: 2024-08-24T22:18:37Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["alculquicondor", "asm582"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #1871: Backfilling when provisioningrequest adds nodes to the cluster

## Description

**What would you like to be added**: A mechanism to submit queued jobs/workloads on the newly added available nodes in the cluster while the scale up completes for the previous job via provisioningrequest.  

**Why is this needed**: We block quota and later acquire resources in some what sequential fashion from cloud provider, not using newly added resources for queued jobs will lead to resource wastage and decrease in cluster throughput.

**Completion requirements**: New preemption policy may be needed to force terminate already existing running backfilled jobs on the newly acquired nodes.

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-03-20T14:44:19Z · @asm582 labels: added `kind/feature`
- 2024-06-18T15:26:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1871#issuecomment-2176382354)
- 2024-06-18T15:26:50Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-06-25T20:53:22Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1871#issuecomment-2189948546)

I think a better approach is if the cloud provider gives some form of atomicity when doing scale ups.

What you are proposing sounds very problematic. How do you express that a job is ok to run in nodes provisioned for some other job? When/how to do preemption?

Do you have a more specific proposal?

- 2024-07-25T21:32:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1871#issuecomment-2251432398)
- 2024-07-25T21:32:35Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2024-08-24T22:18:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/1871#issuecomment-2308556327)
- 2024-08-24T22:18:37Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/1871#issuecomment-2308556343)
- 2024-08-24T22:18:37Z · @k8s-ci-robot closed this (not_planned)
