---
kind: issue
number: 487
title: "Kubectl plugin for listing objects"
url: "https://github.com/kubernetes-sigs/kueue/issues/487"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-12-21T18:41:24Z
updated: 2024-04-29T17:11:05Z
closed: 2024-04-29T17:11:03Z
labels: ["kind/feature", "lifecycle/stale"]
milestone: null
assignees: []
participants: ["alculquicondor", "tenzen-y", "vsoch", "yaroslava-serdiuk"]
mentioned: ["mwielgus", "vsoch", "yaroslava-serdiuk"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 17
---

# Issue #487: Kubectl plugin for listing objects

## Description

**What would you like to be added**:

A [kubectl plugin](https://kubernetes.io/docs/tasks/extend-kubectl/kubectl-plugins/) that allows to list Jobs and ClusterQueues with comprehensive information.

And a `kubectl describe` equivalent for Jobs that includes Workload information.

Other useful helpers:
- Manually admit a workload.

**Why is this needed**:

The basic view of `kubectl get` can't include details such as whether a workload is admitted or why it's pending, because the information is present in compound objects. Similarly, it can't tell the status of a ClusterQueue if it's misconfigured.

Furthermore, when listing Jobs, you wouldn't see the details of the accompanying Workload.

**Completion requirements**:

This enhancement requires the following artifacts:

- [X] Design doc
- [X] API change: the command line interface is an API.
- [X] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-12-21T18:41:24Z · @alculquicondor labels: added `kind/feature`
- 2023-03-21T19:25:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/487#issuecomment-1478462785)
- 2023-03-21T19:25:08Z · @k8s-ci-robot labels: added `lifecycle/stale`; removed `lifecycle/stale`

### 2023-03-21T19:25:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/487#issuecomment-1478463552)

/remove-lifecycle stale

- 2023-06-19T19:45:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/487#issuecomment-1597677219)
- 2023-06-19T19:45:57Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2023-06-19T20:34:23Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/487#issuecomment-1597729380)

/remove-lifecycle stale

- 2023-06-19T20:34:25Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2023-07-10T20:06:42Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/487#issuecomment-1629656944)

@vsoch this is the issue I was referring to.

- 2023-07-11T18:43:14Z · @alculquicondor referenced in PR [#967](https://github.com/kubernetes-sigs/kueue/pull/967)

### 2023-07-11T20:46:45Z · @vsoch commented · [link](https://github.com/kubernetes-sigs/kueue/issues/487#issuecomment-1631487154)

Here is a design document for what I am thinking: https://gist.github.com/vsoch/954d8c95bdb71bcca92b438bbc879eca. Let me know if you'd like that as a Google document instead. Some notes:

- It will be more advantageous to have this scoped to be a command line tool for kueue, and one that folds into being a plugin if desired. I actually think the first use case (where someone could essentially interact with kueue via the command line and not with kubectl) would be hugely great for the converged computing use case - folks are used to command line tools to interact with / manage jobs, and we could provide similar interactions to it.
- I've proposed a set of subcommands to start, and additional ones I think would be useful.

And it's assumed that the implementation would be in Go.

### 2023-07-12T12:16:27Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/487#issuecomment-1632424010)

oh, we actually have a place for this in the repo itself :)
https://github.com/kubernetes-sigs/kueue/tree/main/keps

Either a PR or a google doc works better as we can comment on specific sections of the design.

I like the idea of a tool that works both standalone and as a plugin. To be fair, a plugin is not much more than a CLI that happens to start with `kubectl-` :)

- 2023-07-12T12:47:09Z · @vsoch referenced in PR [#977](https://github.com/kubernetes-sigs/kueue/pull/977)

### 2023-07-12T12:47:29Z · @vsoch commented · [link](https://github.com/kubernetes-sigs/kueue/issues/487#issuecomment-1632468348)

All set! https://github.com/kubernetes-sigs/kueue/pull/977

- 2023-07-17T16:02:33Z · @alculquicondor referenced in issue [#992](https://github.com/kubernetes-sigs/kueue/issues/992)
- 2023-10-27T20:20:17Z · @alculquicondor referenced in issue [#1269](https://github.com/kubernetes-sigs/kueue/issues/1269)
- 2023-10-27T20:43:49Z · @alculquicondor referenced in PR [#1252](https://github.com/kubernetes-sigs/kueue/pull/1252)
- 2023-11-10T20:40:18Z · @yaroslava-serdiuk referenced in PR [#1320](https://github.com/kubernetes-sigs/kueue/pull/1320)
- 2023-11-13T20:40:44Z · @yaroslava-serdiuk referenced in PR [#1325](https://github.com/kubernetes-sigs/kueue/pull/1325)
- 2024-01-24T07:57:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/487#issuecomment-1907586050)
- 2024-01-24T07:57:09Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-01-24T07:59:07Z · @vsoch commented · [link](https://github.com/kubernetes-sigs/kueue/issues/487#issuecomment-1907588613)

Hey is there a status update here? I made my first plugin last weekend and it was fairly simple so I could jump in to help if the current assignee is low on bandwidth.

### 2024-01-24T08:03:22Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/487#issuecomment-1907594374)

> Hey is there a status update here? I made my first plugin last weekend and it was fairly simple so I could jump in to help if the current assignee is low on bandwidth.

@vsoch Thank you for offering help. @yaroslava-serdiuk is working on the KEP.

/remove-lifecycle stale

- 2024-01-24T08:03:24Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-04-23T08:38:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/487#issuecomment-2071740541)
- 2024-04-23T08:38:40Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-04-23T10:00:40Z · @vsoch commented · [link](https://github.com/kubernetes-sigs/kueue/issues/487#issuecomment-2071906404)

Checking in again - this is still a WIP?

### 2024-04-23T14:21:03Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/487#issuecomment-2072446563)

I'm currently not working on it, but AFAIK this should be picked up soon. 
@mwielgus do you have any update on it?

### 2024-04-23T18:59:19Z · @vsoch commented · [link](https://github.com/kubernetes-sigs/kueue/issues/487#issuecomment-2073205747)

I originally couldn't do it because we didn't have a proper CLA, but we do now, in case help is still wanted. Let me know!

- 2024-04-26T08:57:43Z · @mwielgus referenced in issue [#2076](https://github.com/kubernetes-sigs/kueue/issues/2076)

### 2024-04-29T17:11:00Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/487#issuecomment-2083243537)

/close

I see that @mwielgus created an updated issue.

- 2024-04-29T17:11:03Z · @k8s-ci-robot closed this (completed)
- 2024-04-29T17:11:04Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/487#issuecomment-2083243645)
