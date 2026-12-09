---
kind: issue
number: 4719
title: "Support PodGroups for  MultiKueue, including e2e testing & docs"
url: "https://github.com/kubernetes-sigs/kueue/issues/4719"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-03-20T14:27:35Z
updated: 2025-04-16T18:27:19Z
closed: 2025-04-16T18:27:19Z
labels: ["kind/bug", "kind/cleanup", "kind/documentation"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow"]
mentioned: ["mszadkow", "mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4854, 4981]
reactions: 0
comments: 8
---

# Issue #4719: Support PodGroups for  MultiKueue, including e2e testing & docs

## Description

/kind documentation
/kind bug

**What would you like to be added**:

Support for Pod groups.

Include a dedicated e2e test for PodGroups.

Also, update documentation for PodGroups in https://kueue.sigs.k8s.io/docs/tasks/run/multikueue/plain_pods/

**Why is this needed**:

To make sure PodGroups work with MK and there is no regression in future.

## Timeline

- 2025-03-20T14:27:35Z · @mimowo labels: added `kind/cleanup`
- 2025-03-20T14:27:38Z · @k8s-ci-robot labels: added `kind/documentation`

### 2025-03-20T14:44:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4719#issuecomment-2740714698)

/kind feature
as it seems not being supported actually
cc @mszadkow @mwysokin

- 2025-03-20T14:44:44Z · @k8s-ci-robot labels: added `kind/feature`
- 2025-03-20T14:45:20Z · @mimowo changed the title from "Add MultiKueue e2e testing & docs for PodGroups"

### 2025-03-20T14:52:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4719#issuecomment-2740738554)

/assign @mszadkow 
tentatively

- 2025-03-20T14:52:21Z · @k8s-ci-robot assigned @mszadkow

### 2025-03-20T15:08:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4719#issuecomment-2740793810)

/kind bug
/remove-kind feature
Actualy, it probably does not require any API changes, we just need to make sure we create mirror copies of all Pods.

- 2025-03-20T15:08:47Z · @k8s-ci-robot labels: added `kind/bug`; removed `kind/feature`

### 2025-03-28T11:40:28Z · @mszadkow commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4719#issuecomment-2761122844)

I think I got it...
Pod-group fails in `multikueue/workload.go` with `No multikueue adapter found` and that's because the `.OwnerReference.Controller` is not set.
The difference there is `OwnerReference` for pod groups is set with `SetOwnerReference` while for single pod it's `SetControllerReference`.

It works fine for single-cluster env, because there is no Multikueue wl reconciler which sets `kueue.CheckStateRejected` for the pod-group workload.

Question: Why was it OwnerReference instead of OwnerController for pod group in the first place?

### 2025-03-28T11:44:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4719#issuecomment-2761130961)

> Question: Why was it OwnerReference instead of OwnerController for pod group in the first place?

ControllerReference implies there is only one owners IIRC. You can have multiple OwnerReferences.

However, I think this is a technical detail, the main issue it does not work is that in the SyncJob we need to create mirror pods for the entire group, and our code assumes always creating only one "mirror" job / pod.

### 2025-03-28T11:55:11Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4719#issuecomment-2761151522)

We do not pass this point - https://kueue.sigs.k8s.io/docs/concepts/multikueue/#job-flow
`When the job’s Workload gets a QuotaReservation in the manager cluster, a copy of that Workload will be created in all the configured worker clusters.`
Our workload gets rejected before the copy is created in workers.
Sure possibly there is another issue, but this one is not a detail

- 2025-04-02T10:36:11Z · @mszadkow referenced in PR [#4854](https://github.com/kubernetes-sigs/kueue/pull/4854)
- 2025-04-08T06:24:41Z · @k8s-ci-robot closed this (completed)

### 2025-04-08T06:31:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4719#issuecomment-2785371105)

/reopen
Let's also add some note indicating pod groups are supported in the docs, as of 0.11.4. We may need to time the release of website and the 0.11.4.

- 2025-04-08T06:31:26Z · @k8s-ci-robot reopened this
- 2025-04-08T06:31:27Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4719#issuecomment-2785371294)
- 2025-04-15T13:02:13Z · @mszadkow referenced in PR [#4981](https://github.com/kubernetes-sigs/kueue/pull/4981)
- 2025-04-16T18:27:19Z · @k8s-ci-robot closed this (completed)
