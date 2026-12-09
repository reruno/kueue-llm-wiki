---
kind: issue
number: 419
title: "Automate adoption of jobs that didn't start via Kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/419"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-10-18T20:22:36Z
updated: 2024-06-25T21:02:54Z
closed: 2024-06-25T21:02:52Z
labels: ["kind/feature", "lifecycle/stale"]
milestone: null
assignees: ["trasc"]
participants: ["ahg-g", "alculquicondor", "kerthcet", "nstogner", "tenzen-y", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 14
---

# Issue #419: Automate adoption of jobs that didn't start via Kueue

## Description

**What would you like to be added**:

Automate the adoption of jobs that didn't start via Kueue, this means creating the Workload object for those jobs. Admins will need an API to specify which CQ those jobs should be counted against.

**Why is this needed**:
 This can help transition existing clusters to use Kueue

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-10-18T20:22:36Z · @ahg-g labels: added `kind/feature`

### 2022-12-06T06:12:31Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/419#issuecomment-1338819266)

You mean adopt running jobs with kueue? Does it worth, job is run-to-complete, we can adopt them next time when they're ready to start again.

- 2023-03-06T06:24:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/419#issuecomment-1455527744)
- 2023-03-06T06:24:48Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2023-04-05T06:49:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/419#issuecomment-1497002557)
- 2023-04-05T06:49:47Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2023-04-05T09:15:15Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/419#issuecomment-1497173078)

/remove-lifecycle rotten

- 2023-04-05T09:15:17Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2023-07-04T09:16:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/419#issuecomment-1619866612)
- 2023-07-04T09:16:35Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2023-07-04T09:59:48Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/419#issuecomment-1619938503)

/remove-lifecycle rotten

### 2023-07-04T10:01:14Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/419#issuecomment-1619940901)

/remove-lifecycle stale

- 2023-07-04T10:01:15Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-01-23T19:53:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/419#issuecomment-1906818623)
- 2024-01-23T19:53:07Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-02-14T20:54:07Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/419#issuecomment-1944574332)

IHAC which is interested in this. Their setup looks like the following:
- One flavor (so this could be a constant in the script arguments)
- Each Pod has a label for which the value can be passed through a map to derive a ClusterQueue name.
- It is possible for the customer to stop sending new jobs through whatever mechanism was running before Kueue. 

Does anyone have other mappings that we would need to account for?

### 2024-02-14T20:54:27Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/419#issuecomment-1944574715)

/remove-lifecycle stale

- 2024-02-14T20:54:30Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-02-15T20:37:38Z · @nstogner commented · [link](https://github.com/kubernetes-sigs/kueue/issues/419#issuecomment-1947302700)

One possible implementation: https://github.com/kubernetes-sigs/kueue/pull/1742 ... thoughts?

- 2024-05-28T21:12:00Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/419#issuecomment-2136116721)
- 2024-05-28T21:12:02Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-06-25T21:02:48Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/419#issuecomment-2189965429)

https://github.com/kubernetes-sigs/kueue/tree/main/cmd/importer

/assign @trasc 

/close

- 2024-06-25T21:02:50Z · @k8s-ci-robot assigned @trasc
- 2024-06-25T21:02:52Z · @k8s-ci-robot closed this (completed)
- 2024-06-25T21:02:53Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/419#issuecomment-2189965563)
